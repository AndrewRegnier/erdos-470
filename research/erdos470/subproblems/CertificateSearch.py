"""Construct finite case splits for primitive abundance with at most five primes."""

import argparse
import gzip
import json
from bisect import bisect_left, bisect_right
from collections import Counter
from functools import lru_cache
from math import isqrt, prod


@lru_cache(maxsize=100_000)
def prime(p):
    return p >= 3 and p % 2 == 1 and all(p % d for d in range(3, isqrt(p) + 1, 2))


@lru_cache(maxsize=100_000)
def next_prime(p):
    p += 2
    while not prime(p):
        p += 2
    return p


def count_primes(lo, hi):
    """Count primes in a finite odd range using a segmented sieve."""
    start = max(3, lo | 1)
    if start > hi:
        return 0
    length = (hi - start) // 2 + 1
    candidates = bytearray(b"\x01") * length
    for p in range(3, isqrt(hi) + 1, 2):
        if prime(p):
            cross = max(p * p, ((start + p - 1) // p) * p)
            if cross % 2 == 0:
                cross += p
            i = (cross - start) // 2
            if i < length:
                candidates[i::p] = bytes((length - 1 - i) // p + 1)
    return candidates.count(1)


def divisors(f):
    values = [1]
    for p, w, _, _ in f:
        previous = values[:]
        while w > 1:
            values.extend(d * w for d in previous)
            w //= p
    return sorted(values)


def exhaustive_subset(ds, target):
    """Return distinct elements of the sorted list ds that sum to target."""
    if target == 0:
        return ()
    i = bisect_right(ds, target)
    while i:
        i -= 1
        if ds[i] == target:
            return (target,)
        if i == 0:
            break
        if sum(ds[:i + 1]) < target:
            break
        rest = exhaustive_subset(ds[:i], target - ds[i])
        if rest is not None:
            return (*rest, ds[i])
    return None


@lru_cache(maxsize=10_000)
def interval_data(ds):
    """Find a subset-sum interval using a short bitset and adjoining divisors."""
    total = 0
    bits = [1]
    for d in ds:
        if total + d > 1024:
            break
        total += d
        bits.append(bits[-1] | bits[-1] << d)
    sums = bits[-1]
    lo = (((1 << (total // 2 + 1)) - 1) & ~sums).bit_length()
    hi = total - lo
    steps = []
    if lo <= hi:
        for d in ds[len(bits) - 1:]:
            if d > hi - lo + 1:
                break
            steps.append((hi, d))
            hi += d
    return lo, hi, bits, steps


def interval_subset(ds, target):
    lo, hi, bits, steps = interval_data(ds)
    selected = []
    if lo <= target <= hi:
        for old_hi, d in reversed(steps):
            if target > old_hi:
                selected.append(d)
                target -= d
    elif target < 0 or target >= bits[-1].bit_length() or not bits[-1] >> target & 1:
        return None
    for d, previous in reversed(list(zip(ds, bits[:-1]))):
        if not previous >> target & 1:
            selected.append(d)
            target -= d
    assert target == 0
    return tuple(selected)


def leaf_subset(f, excess):
    for i in range(len(f) - 1, -1, -1):
        q = f[i][0]
        ds = tuple(divisors(f[:i] + f[i + 1:]))
        for h in (0, 1, *(p for p, *_ in f if p != q)):
            target = excess - h * q
            selection = interval_subset(ds, target)
            if selection is not None:
                if h:
                    return (*selection, h * q), (i, h, ds, selection)
                return selection, (i, h, ds, selection)
    ds = tuple(divisors(f)[:-1])
    selection = interval_subset(ds, excess)
    if selection is None:
        selection = exhaustive_subset(ds, excess)
    return selection, (None, 0, ds, selection)


def remove_interval(gaps, lo, hi):
    for a, b in gaps:
        if a < lo:
            yield a, min(b, lo - 1)
        if b > hi:
            yield max(a, hi + 1), b


def leaf(f, n, s, stats, emit, packed, count_only):
    for p, w, g, _ in f:
        if s // g * (g - w) >= 2 * (n // p):
            stats["nonprimitive"] += 1
            emit("nonprimitive", n, p)
            return
    excess = s - 2 * n
    stats["leaves"] += 1
    if count_only:
        return
    witness, (i, h, ds, selection) = leaf_subset(f, excess)
    if witness is None:
        raise ValueError(("no witness", f, n, s))
    assert len(set(witness)) == len(witness) and sum(witness) == excess
    assert all(0 < d < n and n % d == 0 for d in witness)
    if packed:
        mask = sum(1 << bisect_left(ds, d) for d in selection)
        emit("witnessBits", n, s, i, h, hex(mask))
    else:
        emit("witness", n, s, witness)


def primitive_lower(f, n, s, lo):
    for p, w, g, _ in f:
        z = n // p
        t = s // g * (g - w)
        lo = max(lo, t // (2 * z - t) + 1)
    return lo


def count_squarefree_splits(f, n, s, lo, hi, stats):
    """Count ordinary consecutive-odd splits whose present branch ends immediately."""
    candidates = (hi - lo) // 2 + 1
    tested = count_primes(lo, hi)
    primitive = count_primes(primitive_lower(f, n, s, lo), hi)
    stats["nodes"] += candidates - 1 + tested
    stats["leaves"] += primitive
    stats["nonprimitive"] += tested - primitive
    stats["composite"] += candidates - tested
    return lo + 2 * candidates


def cover(f, n, s, lo, hi, stats, emit, bulk, packed, count_only):
    emit("squarefree", lo, hi)
    if lo > hi:
        return
    lo = primitive_lower(f, n, s, lo)
    emit("squarefreeLower", lo)
    if lo > hi:
        return
    gaps = [(lo, hi)]
    if bulk and hi - lo > 10:
        a, b, bits, _ = interval_data(tuple(divisors(f)[:-1]))
        short = bits[-1]
        dp = []
        j = 0
        while j < short.bit_length():
            if not short >> j & 1:
                j += 1
                continue
            start = j
            while short >> j & 1:
                j += 1
            dp.append((start, j - 1))
        central = [(a, b)] if a <= b else []
        t = s - n
        mirror = [(t - end, t - start) for start, end in dp]
        core_intervals = sorted(central + dp + mirror, key=lambda pair: pair[0] - pair[1])
        delta = 2 * n - s
        for h in (0, 1, *(p for p, *_ in f if p < n)):
            slope = delta + h
            for l, u in core_intervals:
                for shift in (0, n):
                    start = (s - u - shift + slope - 1) // slope
                    end = (s - l - shift) // slope
                    if start <= end:
                        rest = list(remove_interval(gaps, start, end))
                        if rest != gaps:
                            emit("range", h, l, u, shift, start, end)
                            stats["ranges"] += 1
                            gaps = rest
                    if not gaps:
                        break
                if not gaps:
                    break
            if not gaps:
                break
    for a, b in gaps:
        if count_only:
            count = count_primes(a, b)
            stats["direct"] += count
            stats["leaves"] += count
            continue
        q = max(3, a | 1)
        if not prime(q):
            q = next_prime(q)
        while q <= b:
            stats["direct"] += 1
            emit("squarefreePrime", q)
            leaf(f + ((q, q, q + 1, False),), n * q, s * (q + 1), stats, emit, packed, count_only)
            q = next_prime(q)


def discard(*_):
    pass


def search(
    k, limit=None, emit=discard, *, odd_steps=False, bulk=True, squarefree=True,
    packed=False, count_only=False, three_once=False, lower=True,
):
    stats = Counter()
    emit("support", k, odd_steps, bulk, squarefree, three_once, lower)
    stack = [(5, k - 1, ((3, 3, 4, not three_once),))]
    while stack:
        if limit and stats["nodes"] >= limit:
            emit("incomplete", stats["nodes"])
            return stats, stack
        p, r, f = stack.pop()
        stats["nodes"] += 1
        emit("node", p, r, f)
        n = prod(w for _, w, _, _ in f)
        s = prod(g for _, _, g, _ in f)
        if s >= 2 * n:
            emit("minimumNondeficient", n, s)
            if s > 2 * n and r == 0:
                leaf(f, n, s, stats, emit, packed, count_only)
            continue
        a = prod(q if free else g for q, _, g, free in f)
        b = prod(q - 1 if free else w for q, w, _, free in f)
        free = min(((q * w, i) for i, (q, w, _, free) in enumerate(f) if free), default=None)
        delta = 2 * n - s
        threshold = s // delta
        if r == 1 and squarefree:
            cover(f, n, s, p, (s - 1) // delta, stats, emit, bulk, packed, count_only)
            if free is None:
                q = (s + delta - 1) // delta
                emit("fixedLast", q)
                if q >= p and s < q * delta < 2 * n and prime(q):
                    w, g = q, q + 1
                    while s * g < 2 * n * w:
                        w *= q
                        g += w
                    emit("fixedLastPower", w, g)
                    if s * g > 2 * n * w:
                        leaf(f + ((q, w, g, False),), n * w, s * g, stats, emit, packed, count_only)
                stats["fixed_last"] += 1
                continue
        if lower and (r >= 2 or (r == 1 and squarefree)) and p <= threshold:
            p = (threshold + 1) | 1
            if not odd_steps and not prime(p):
                p = next_prime(p)
            emit("lower", p)
        if count_only and limit is None and r == 1 and odd_steps and not squarefree:
            hi = (s - 1) // delta
            if free is not None:
                hi = min(hi, free[0])
            if p <= hi:
                stack.append((count_squarefree_splits(f, n, s, p, hi, stats), r, f))
                continue
        u, v, t = a, b, p
        for j in range(r):
            u *= t
            v *= t - 1
            if j + 1 < r:
                t = t + 2 if odd_steps else next_prime(t)
        if u <= 2 * v:
            emit("saturated", u, v)
            stats["saturated"] += 1
            continue
        if r == 0 and free is None:
            raise AssertionError((p, r, f))
        tight = r == 1 and a < 2 * b and (2 * b - 1) // (2 * b - a) - p < 20
        grow_bound = p * p if r == 2 and p > 100 else p
        if free is not None and (r == 0 or (r == 1 and squarefree and not tight) or free[0] < grow_bound):
            next_w, i = free
            q, w, g, _ = f[i]
            emit("exponent", i)
            stack.append((p, r, f[:i] + ((q, next_w, g + next_w, True),) + f[i + 1:]))
            stack.append((p, r, f[:i] + ((q, w, g, False),) + f[i + 1:]))
        else:
            pp = p + 2 if odd_steps else next_prime(p)
            stack.append((pp, r, f))
            if prime(p):
                emit("prime", p, pp)
                stack.append((pp, r - 1, f + ((p, p, p + 1, True),)))
            else:
                emit("composite", p, pp)
                stats["composite"] += 1
    emit("done", dict(stats))
    return stats, stack


def run(args, trace=None):
    def emit(*event):
        print(json.dumps(event, separators=(",", ":")), file=trace)

    for k in args.support:
        stats, stack = search(
            k,
            args.limit,
            discard if trace is None else emit,
            odd_steps=args.odd_steps,
            bulk=not args.direct,
            squarefree=not args.no_squarefree,
            packed=trace is not None and not args.explicit_witnesses,
            count_only=args.count_only,
            three_once=args.three_once,
            lower=not args.no_lower,
        )
        print(k, dict(stats), flush=True)
        if stack:
            raise SystemExit(f"Support {k} left {len(stack)} unvisited states")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--support", nargs="+", type=int, choices=range(1, 6), default=range(1, 6))
    parser.add_argument("--limit", type=int, help="Maximum states to visit per support size")
    parser.add_argument("--direct", action="store_true", help="Check each squarefree prime individually")
    parser.add_argument("--odd-steps", action="store_true", help="Advance by two and split only on primes")
    parser.add_argument("--no-squarefree", action="store_true", help="Find the final prime using ordinary splits")
    parser.add_argument("--explicit-witnesses", action="store_true", help="List divisors instead of packing witness bits")
    parser.add_argument("--three-once", action="store_true", help="Fix the exponent of three to one")
    parser.add_argument("--no-lower", action="store_true", help="Skip prime threshold jumps")
    parser.add_argument("--count-only", action="store_true", help="Count states without certifying excess witnesses")
    parser.add_argument("--trace", help="Write a gzip-compressed JSON Lines case-split trace")
    args = parser.parse_args()
    if args.no_lower and not args.no_squarefree:
        parser.error("--no-lower requires --no-squarefree")
    if args.trace and args.count_only:
        parser.error("--trace requires explicit or packed excess witnesses")
    if args.trace:
        with gzip.open(args.trace, "wt", encoding="utf-8", compresslevel=3) as trace:
            run(args, trace)
    else:
        run(args)
