"""Bounded-support search for an odd weird number with six distinct primes.

Fang covers candidates up to 10**21. The 315 and 1155 sectors have separate
interval arguments and finite checks in anchors.py. Run with 5, 7, or 11 to
select a second-prime sector (11 includes all larger second primes).
"""

from functools import lru_cache
from math import prod, isqrt, gcd
import sys
from collections import Counter
from heapq import merge

B = 10**21  # Fang's published exhaustive search
stats = Counter()


@lru_cache(maxsize=100000)
def is_prime(n):
    if n < 3 or not (n & 1):
        return n == 2
    d = n - 1
    shifts = 0
    while not (d & 1):
        d //= 2
        shifts += 1
    # These seven Miller–Rabin bases suffice for all integers below 2**64.
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(shifts - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    if n < 2**64:
        return True
    return all(n % i for i in range(3, isqrt(n) + 1, 2))


@lru_cache(100000)
def next_prime(p):
    p += 2
    while not is_prime(p):
        p += 2
    return p


@lru_cache(maxsize=16000)
def core_ranges(f):
    # Return a certified central interval and some certified small sums, for
    # the proper divisors of this prefix. Ignore the exponent-open flags.
    ds = [1]
    for q, w in f:
        old = ds[:]
        while w > 1:
            ds.extend(v * w for v in old)
            w //= q
    ds.sort()
    s = 0
    bits = 1
    j = 0
    while j < len(ds) - 1 and s + ds[j] <= 1024:
        bits |= bits << ds[j]
        s += ds[j]
        j += 1
    cap = s
    c = (((1 << (s // 2 + 1)) - 1) & ~bits).bit_length()
    for v in ds[j:-1]:
        if v > s - 2 * c + 1:
            break
        s += v
    return c, s - c, cap, bits


@lru_cache(maxsize=30000)
def quick_ranges(f):
    n = 1
    sig = 1
    for p, w in f:
        n *= w
        sig *= (w * p - 1) // (p - 1)
    T = sig - n
    if T < 1024 or len(f) <= 2:
        return core_ranges(f)
    for i in range(len(f) - 1, -1, -1):
        p, w = f[i]
        if w <= p * p:
            continue
        base = f[:i] + f[i + 1 :]
        u = n // w
        su = sig // ((w * p - 1) // (p - 1))
        gu = layered_gap(base)
        for low in (p, p * p):
            mid = f[:i] + ((p, low),) + f[i + 1 :]
            mc, mh, mcap, mbits = quick_ranges(mid)
            st = su * ((low * p - 1) // (p - 1))
            nt = u * low
            tt = st - nt
            k = 2 * mc - 1
            v = low * p
            if mh != tt - mc or mh < mc or mc > mcap:
                continue
            if v * gu <= tt - k and nt <= tt + v * (su - u) - k:
                return mc, T - mc, mcap, mbits
            if u > 1 and v <= tt - k and nt <= tt + v - k and v * gu <= st - k:
                return mc, T - mc, mcap, mbits
    # Removing a high prime power often leaves a divisor list with the same
    # small primes; restore it symbolically from a subset-sum gap bound.
    for j in sorted(range(len(f)), key=lambda j: f[j][1], reverse=True):
        p, w = f[j]
        base = f[:j] + f[j + 1 :]
        m = n // w
        sm = sig // ((w * p - 1) // (p - 1))
        tm = sm - m
        if tm < 10:
            continue
        c, cr, cap, bits = quick_ranges(base)
        if cr != tm - c or c > cap or c > cr:
            continue
        gap = 1
        last = 0
        for k in range(1, c):
            if bits >> k & 1:
                gap = max(gap, k - last)
                last = k
        gap = max(gap, c - last)
        k = 2 * c - 1
        delta = 2 * m - sm
        if p * gap <= tm - k and delta + k <= p * tm:
            return c, T - c, cap, bits  # old total may become an available divisor
        if p <= tm - k and p >= delta + k and p * gap <= sm - k:
            return c, T - c, cap, bits
    return core_ranges(f)


@lru_cache(maxsize=40000)
def layered_gap(f):
    if not f:
        return 0
    best = None
    for i, (p, w) in enumerate(f):
        base = f[:i] + f[i + 1 :]
        v = prod(x for _, x in base)
        sv = prod((q * x - 1) // (q - 1) for q, x in base)
        gv = layered_gap(base)
        gf = max(gv, 2 * v - sv)
        pen = w // p
        # Process layers D(v),pD(v),...,p^a D*(v). The output gap in
        # each layer is an affine function of p^j, maximized at an endpoint.
        g = max(
            gf,
            pen * gf - sv * ((pen - 1) // (p - 1)),
            w * gv - sv * ((w - 1) // (p - 1)),
        )
        if best is None or g < best:
            best = g
    return best


@lru_cache(maxsize=40000)
def quick_gap(f):
    """Upper bound on the maximum difference between consecutive subset sums."""
    n = 1
    s = 1
    for p, w in f:
        n *= w
        s *= (w * p - 1) // (p - 1)
    c, hi, cap, bits = quick_ranges(f)
    if hi == s - n - c and c <= hi and c <= cap:
        g = 1
        last = 0
        for k in range(1, c):
            if (bits >> k) & 1:
                g = max(g, k - last)
                last = k
        return max(g, c - last)
    return layered_gap(f)


def palette(p, r, f, n, s, conditional_divisor=1):
    """Certify every extension of an exponent box by interval lifting."""
    if len(f) < 3:
        return False
    mod = gcd(2 * n, prod(g for q, g, w, op in f if not op))
    if conditional_divisor != 1:
        mod *= conditional_divisor // gcd(conditional_divisor, mod)
    if mod < 2 or (r and (p <= 2 * r or mod <= 2 * r)):
        return False
    if r == 0 and all(not op for q, g, w, op in f):
        return False
    full = tuple((q, w) for q, g, w, op in f)
    c, hi, cap, bits = quick_ranges(full)
    if (
        hi != s - n - c
        or hi < c
        or c > cap
        or any(not ((bits >> h) & 1) for h in range(mod, c, mod))
    ):
        return False
    k = 2 * c - 1
    if r:
        # R/Z is a lower bound for S(u)/u whenever a completion is abundant;
        # K/Z bounds the finite interval loss (2c-1)/u.
        z = n * p
        R = n * (p - 2 * r)
        K = k * p
        if 2 * r * z > mod * (R - K) or (p + 1) * R - K < z:
            return False
        prior = 0
        gap = 1
        for j in range(1, c + 1):
            if bits >> j & 1:
                gap = max(gap, j - prior)
                prior = j
        gap = max(gap, c - prior)
        if 2 * r * gap * z > mod * (z + R - K) or R - K < gap * (z - R + K):
            return False
    # Test persistence for previously introduced open exponents. Subsequent
    # new primes may be handled after these exponents are fixed conceptually.
    Pmin = min((q for q, g, w, op in f if op), default=3)
    for i, (q, g, w, op) in enumerate(f):
        if not op:
            continue
        u = n // w
        su = s // g
        v = w * q
        others = full[:i] + full[i + 1 :]
        if v * layered_gap(others) > s - n - k and v * quick_gap(others) > s - n - k:
            return False
        if v * (2 * u - su) > Pmin * (s - n - k):
            return False
        if n > s - n + v * (su - u) - k:
            return False
    return True


def fast_leaf(f, n, s):
    e = s - 2 * n
    full = tuple((q, w) for q, g, w, op in f)
    indices = range(len(f) - 1, -1, -1)
    for i in indices:
        q, g, w, _ = f[i]
        m = n // w
        sm = s // g
        if e > sm:
            continue
        cl, cr, cap, bits = quick_ranges(full[:i] + full[i + 1 :])

        def can(t):
            if t < 0 or t > sm:
                return False
            t = min(t, sm - t)
            if t >= m:
                t -= m
            return cl <= t <= cr or (t <= cap and (bits >> t) & 1)

        if can(e) or can(e - q):
            return True
        for p, pw in full:
            if p != q and can(e - p * q):
                return True
    return False


def test(f, n, s):
    """Check a candidate above the published bound after testing minimality."""
    if n <= B:
        return
    if any(s // g * (g - w) >= 2 * (n // p) for p, g, w, op in f):
        return
    stats["large"] += 1
    if fast_leaf(f, n, s):
        stats["fast"] += 1
        return
    ds = [1]
    for p, g, v, op in f:
        ds0 = ds[:]
        while v > 1:
            ds.extend(x * v for x in ds0)
            v //= p
    from bisect import bisect_right

    ds = sorted(i for i in ds if i < n)

    def solve(i, t):
        while t and i:
            i = bisect_right(ds, t, 0, i)
            if not i:
                return False
            i -= 1
            if solve(i, t - ds[i]):
                return True
        return t == 0

    if not solve(len(ds), s - 2 * n):
        print("WITNESS", n, f, flush=True)
        raise RuntimeError("Found an abundant candidate without a subset witness")


def sum_intervals(f):
    full = tuple((q, w) for q, g, w, op in f)
    c, hi, cap, bits = quick_ranges(full)
    T = prod(g for q, g, w, op in f) - prod(w for q, g, w, op in f)
    if hi == T - c and hi >= c:
        return [(0, 0), (1, 1), (c, hi), (T - 1, T - 1), (T, T)]
    ds = [1]
    for q, g, w, op in f:
        ds0 = ds[:]
        while w > 1:
            ds.extend(t * w for t in ds0)
            w //= q
    ds.sort()
    # The early divisors often establish an interval covering most sums.
    cap = 2048
    s = 0
    bits = 1
    j = 0
    while j < len(ds) - 1 and s + ds[j] <= cap:
        bits |= bits << ds[j]
        s += ds[j]
        j += 1
    half = s // 2
    holes = ((1 << (half + 1)) - 1) & ~bits
    c = holes.bit_length()
    ctr = (c, s - c) if c <= s - c else None
    if ctr:
        t = s
        for d in ds[j:-1]:
            if d > t - 2 * c + 1:
                break
            t += d
        else:
            return [(0, 0), (1, 1), (c, t - c), (t - 1, t - 1), (t, t)]
    # The full list of disjoint integer intervals is exact.
    intervals = [(0, 0)]
    for d in ds[:-1]:
        out = []
        for lo, hi in merge(intervals, ((a + d, b + d) for a, b in intervals)):
            if out and lo <= out[-1][1] + 1:
                if hi > out[-1][1]:
                    out[-1] = (out[-1][0], hi)
            else:
                out.append((lo, hi))
        intervals = out
        if len(intervals) > 10000:
            return [(0, 0), (1, 1)]
    return intervals


def cover(f, n, s, lo, hi):
    """Certify a consecutive range of final prime candidates, all of exponent one."""
    lo = max(lo, B // n + 1)
    if lo > hi:
        return
    for q, g, w, op in f:
        z = n // q
        t = s // g * (g - w)
        lo = max(lo, t // (2 * z - t) + 1)
    if lo > hi:
        return
    if hi - lo < 32:
        gaps = [(lo, hi)]
    else:
        intervals = sum_intervals(f)
        ss = sorted(
            [(a, b) for a, b in intervals] + [(a + n, b + n) for a, b in intervals]
        )
        gaps = [(lo, hi)]
        hs = [0, 1] + [q for q, *_ in f]
        for h in hs:
            dh = 2 * n - s + h
            covered = sorted(((a + dh - 1) // dh, b // dh) for a, b in ss)
            rest = []
            for x, y in gaps:
                for a, b in covered:
                    if b < x:
                        continue
                    if a > y:
                        break
                    if a > x:
                        rest.append((x, a - 1))
                    x = max(x, b + 1)
                    if x > y:
                        break
                if x <= y:
                    rest.append((x, y))
            gaps = rest
            if not gaps:
                stats["bulk"] += 1
                return
    for x, y in gaps:
        q = max(3, x | 1)
        if not is_prime(q):
            q = next_prime(q)
        while q <= y:
            stats["direct"] += 1
            test(f + ((q, q + 1, q, False),), n * q, s * (q + 1))
            q = next_prime(q)


def parity_refinement(p, r, f, n, s, all_moduli):
    moduli = []
    if f and f[0][0] == 3 and any(op is True and q % 3 == 2 for q, _, _, op in f):
        moduli.append(6)
    if all_moduli:
        moduli.extend(sorted(
            {gcd(2 * n, q + 1) for q, _, _, op in f if op is True} - {1, 2, 6},
            reverse=True,
        ))
    for mod in moduli:
        if not palette(p, r, f, n, s, conditional_divisor=mod):
            continue
        # An odd exponent gives a geometric sum divisible by q + 1.
        refined = []
        for q, g, w, op in f:
            if op is True and (q + 1) % mod == 0:
                if w % mod != 1:
                    w *= q
                    g += w
                op = 2
            refined.append((q, g, w, op))
        return tuple(refined)
    return None


def tree(
    p, r, f, *, pending=None, checkpoint=None, checkpoint_every=100000,
    max_nodes=None, two_prime_scan=None, skip_anchors=True, all_parity_moduli=False,
):
    """Process boxes (p, r, f), returning any unvisited stack frames.

    Each (q, g, w, open) in f records q^e = w, its divisor sum g, and
    whether e may grow. Checkpoint callbacks run between whole boxes.
    """
    stack = [(p, r, f)] if pending is None else list(pending)
    stop = None if max_nodes is None else stats["nodes"] + max_nodes
    while stack:
        if stop is not None and stats["nodes"] >= stop:
            break
        if checkpoint is not None and stats["nodes"] and stats["nodes"] % checkpoint_every == 0:
            checkpoint(stack)
        p, r, f = stack.pop()
        stats["nodes"] += 1
        s = n = u = v = 1
        h = None
        for i, (q, g, w, op) in enumerate(f):
            s *= g
            n *= w
            if op:
                u *= q
                v *= q - 1
                if h is None or q * w < h[0]:
                    h = (q * w, i)
            else:
                u *= g
                v *= w
        # The two excluded anchors are checked by anchors.py.
        if skip_anchors and (n % 315 == 0 or n % 1155 == 0):
            stats["anchor"] += 1
            continue
        if s >= 2 * n:
            if r == 0 and s > 2 * n:
                test(f, n, s)
            continue
        if palette(p, r, f, n, s):
            stats["palette"] += 1
            continue
        refined = parity_refinement(p, r, f, n, s, all_parity_moduli)
        if refined is not None:
            stack.append((p, r, refined))
            stats["parity"] += 1
            continue
        if r == 1:
            d = 2 * n - s
            hi = (s - 1) // d
            if hi >= p:
                cover(f, n, s, p, hi)
                p = max(3, (hi + 1) | 1)
                if not is_prime(p):
                    p = next_prime(p)
            if h is None:
                q = (s + d - 1) // d
                if q >= p and is_prime(q):
                    g = q + 1
                    w = q
                    while s * g < 2 * n * w:
                        w *= q
                        g += w
                    if s * g > 2 * n * w:
                        test(f + ((q, g, w, False),), n * w, s * g)
                continue
        if r >= 2:
            threshold = s // (2 * n - s)
            if p <= threshold:
                p = (threshold + 1) | 1
                if not is_prime(p):
                    p = next_prime(p)
        # With one missing prime, finish resolving the existing prime powers
        # until the admissible prime interval is short enough to split directly.
        tight_last = False
        if r == 1 and h is not None and u < 2 * v:
            largest = (2 * v - 1) // (2 * v - u)
            tight_last = largest - p < 20
        t = p
        for j in range(r):
            u *= t
            v *= t - 1
            if j + 1 < r:
                t = next_prime(t)
        if u <= 2 * v:
            continue
        if two_prime_scan is not None and r == 2 and h is None:
            two_prime_scan(n, s, [(q, w) for q, _, w, _ in f], stats, p)
            stats["two-prime exact tails"] += 1
            continue
        if r == 2 and h is not None and n > 10**10 and p > 250:
            # Large finite prime ranges are often eliminated after fixing
            # other exponents, which increases the invariant gcd.
            if h[0] < p * p:
                h = (0, h[1])
        if h is not None and (r == 0 or (r == 1 and not tight_last) or h[0] < p):
            i = h[1]
            q, g, w, op = f[i]
            next_w = w * q
            next_g = g + next_w
            if op == 2:
                next_w *= q
                next_g += next_w
            stack.append((p, r, f[:i] + ((q, next_g, next_w, op),) + f[i + 1 :]))
            stack.append((p, r, f[:i] + ((q, g, w, False),) + f[i + 1 :]))
        else:
            pp = next_prime(p)
            stack.append((pp, r, f))
            stack.append((pp, r - 1, f + ((p, p + 1, p, True),)))
    return stack


if __name__ == "__main__":
    args = sys.argv[1:] or ["5", "7", "11"]
    for arg in args:
        second = int(arg)
        stats.clear()
        if second == 11:
            # This sector includes every second prime of at least 11.
            tree(11, 5, ((3, 4, 3, True),))
        elif second in (5, 7):
            tree(
                next_prime(second),
                4,
                ((3, 4, 3, True), (second, second + 1, second, True)),
            )
        else:
            raise ValueError("Select sector 5, 7, or 11.")
        print("Sector", second, dict(stats), flush=True)
