"""Generate an integer certificate trace for a chosen bounded Fang root."""

from argparse import ArgumentParser, ArgumentTypeError
from bisect import bisect_right
from collections import Counter
from functools import cache, lru_cache
from math import gcd, isqrt, prod
from pathlib import Path
from sys import path
import json

path.insert(0, str(Path(__file__).with_name("literal")))
from ChooseLift import central_growth, central_seed, number_and_sigma

BOUND = 10**21
ROOT = (5, 13, ((3, 1, False),))


@cache
def is_prime(n):
    return n >= 3 and n % 2 == 1 and all(n % d for d in range(3, isqrt(n) + 1, 2))


def root_box(prime, support):
    assert is_prime(prime) and support > 0
    return prime + 2, support - 1, ((prime, 1, False),)


def parse_initial_box(value):
    """Read a box key into an odd cutoff, a remaining count and ordered slots."""
    try:
        cutoff, remaining, encoded_slots = value.split(";")
        cutoff, remaining = int(cutoff), int(remaining)
        slots = [tuple(map(int, row.split(","))) for row in encoded_slots.split(":")]
        primes = [q for q, _, _ in slots]
        valid = (
            remaining >= 0 and cutoff >= 3 and cutoff % 2 == 1 and cutoff > primes[-1]
            and primes == sorted(set(primes))
            and all(is_prime(q) and e > 0 and fixed in (0, 1) for q, e, fixed in slots)
        )
    except ValueError:
        valid = False
    if not valid:
        raise ArgumentTypeError(
            "expected cutoff;remaining;prime,exponent,fixed[:...], with ordered odd primes "
            "and fixed flags 0 or 1"
        )
    return cutoff, remaining, tuple((q, e, bool(fixed)) for q, e, fixed in slots)


@cache
def first_allowed_odd(p):
    for _ in range(32):
        if is_prime(p):
            return p
        p += 2
    return p


@cache
def ranked_floor(p, remaining):
    if remaining == 0:
        return ()
    q = first_allowed_odd(p)
    return (q,) + ranked_floor(q + 2, remaining - 1)


@cache
def geometric_sum(q, e):
    return (q**(e + 1) - 1) // (q - 1)


def key(box):
    p, r, slots = box
    return f"{p};{r};" + ":".join(f"{q},{e},{int(fixed)}" for q, e, fixed in slots)


def replace_slot(slots, i, value):
    return slots[:i] + (value,) + slots[i + 1 :]


def minimum(slots):
    return tuple((q, e) for q, e, _ in slots)


def minimum_deletions(coordinates, n, sigma):
    for q, e in coordinates:
        power_sum = geometric_sum(q, e)
        yield n // q, (sigma // power_sum) * (power_sum - q**e)


def choose_wide_slot(p, remaining, slots, slot_num, slot_den):
    if remaining == 1:
        tight = slot_num < 2 * slot_den and (
            (2 * slot_den - 1) // (2 * slot_den - slot_num) - p < 20
        )
        limit = p if tight else 0
    elif remaining == 2 and 100 < p:
        limit = p * p
    else:
        limit = p
    choices = ((q**(e + 1), i) for i, (q, e, fixed) in enumerate(slots) if not fixed)
    eligible = (row for row in choices if limit == 0 or remaining == 0 or row[0] < limit)
    result = min(eligible, default=None)
    return None if result is None else result[1]


@cache
def data_for_base(fs):
    central = central_seed(fs)
    if central is None:
        return None
    low, bits = central
    gaps = [0] + [d for d in range(1, low) if bits >> d & 1] + [low]
    gap = max(b - a for a, b in zip(gaps, gaps[1:]))
    return low, bits, gap


@lru_cache(maxsize=128)
def divisor_list(fs):
    divisors = [1]
    for q, e in fs:
        powers = [q**i for i in range(e + 1)]
        divisors = [d * w for w in powers for d in divisors]
    return sorted(divisors)


def small_weights(ds, limit):
    small = []
    total = 0
    bits = 1
    for d in ds:
        if total + d > limit:
            break
        small.append(d)
        total += d
        bits |= bits << d
    return small, total, bits


def budget_ok(p, r, n, low, gap, modulus, allow_alternate):
    if r == 0:
        return True
    if p <= 2 * r:
        return False
    R, Z, K = n * (p - 2 * r), n * p, (2 * low - 1) * p
    if Z + K > (p + 1) * R:
        return False
    if 2 * r * gap * Z + modulus * K <= modulus * R:
        return True
    return allow_alternate and (
        2 * r * Z + modulus * K <= modulus * R
        and 2 * r * gap * Z + modulus * K <= modulus * (R + Z)
        and 2 * r * gap * n + (gap + 1) * K <= R
    )


def can_append_known_tail(base, tail, low, gap, first_only):
    n, sigma = number_and_sigma(base)
    loss = 2 * low - 1
    for q, e in tail:
        total = sigma - n
        first = q * gap + loss <= total and n + loss <= (q + 1) * total
        second = q + loss <= total and n + loss <= total + q and q * gap + loss <= sigma
        if not (first or (second and not first_only)):
            return False
        n *= q**e
        sigma *= geometric_sum(q, e)
    return True


def palette_certificate(p, r, slots, fs, n, sigma, first_only, structure_only, allow_alternate):
    if len(fs) < 3:
        return None
    modulus = gcd(2 * n, prod(geometric_sum(q, e) for q, e, fixed in slots if fixed))
    if modulus < 2 or not budget_ok(p, r, n, 1, 2, modulus, allow_alternate):
        return None
    if prod(e + 1 for _, e in fs) > 16000:
        return None

    def accepts(base):
        found = data_for_base(base)
        if found is None:
            return False
        low, bits, gap = found
        if low > n or 2 * low > sigma - n:
            return False
        if not budget_ok(p, r, n, low, gap, modulus, allow_alternate):
            return False
        if any(not (bits >> d & 1) for d in range(modulus, low, modulus)):
            return False
        return all(
            fixed or (e > 0 and q * gap + 2 * low <= sigma // geometric_sum(q, e) + 1)
            for q, e, fixed in slots
        )

    if not accepts(fs):
        return None
    base = fs
    for j in range(2, len(fs)):
        prefix = fs[:j]
        if accepts(prefix):
            low, _, gap = data_for_base(prefix)
            if can_append_known_tail(prefix, fs[j:], low, gap, first_only):
                base = prefix
                break
    low, bits, gap = data_for_base(base)
    if structure_only:
        return {"prefixSlots": len(base), "gap": gap, "low": low}
    seed, small_total, check_bits = small_weights(divisor_list(base)[:-1], 1024)
    assert bits == check_bits
    growth = central_growth(base)
    high = small_total - low
    for divisor in growth:
        assert low + divisor <= high + 1
        high += divisor
    m, s = number_and_sigma(base)
    assert high >= (s - m) // 2
    assert seed + growth == sorted(set(seed + growth))
    assert all(0 < d < m and m % d == 0 for d in seed + growth)
    return {
        "prefixSlots": len(base),
        "firstLiftOnly": can_append_known_tail(base, fs[len(base):], low, gap, True),
        "gap": gap,
        "low": low,
        "seedHigh": small_total - low,
        "seed": seed,
        "growth": growth,
    }


def odd_palette_certificate(p, r, slots, fs, n, sigma):
    """Find an open coordinate whose odd completions have a stronger palette."""
    if len(slots) < 3:
        return None
    fixed_product = prod(geometric_sum(q, e) for q, e, fixed in slots if fixed)
    original_modulus = gcd(2 * n, fixed_product)
    candidates = {}
    for i, (q, _, fixed) in enumerate(slots):
        if not fixed:
            modulus = gcd(2 * n, fixed_product * (q + 1))
            if modulus > original_modulus and budget_ok(p, r, n, 1, 2, modulus, True):
                candidates.setdefault(modulus, []).append(i)
    best = None
    for k in range(2, len(fs) + 1):
        prefix = fs[:k]
        count = prod(e + 1 for _, e in prefix)
        if not candidates or count > 16000:
            break
        seed = data_for_base(prefix)
        if seed is None:
            continue
        low, bits, gap = seed
        base, base_sigma = number_and_sigma(prefix)
        if low == 0 or gap == 0 or low > n or 2 * low > min(base_sigma - base, sigma - n):
            continue
        if any(
            not fixed and (e == 0 or q * gap + 2 * low > sigma // geometric_sum(q, e) + 1)
            for q, e, fixed in slots
        ):
            continue
        passing = [
            modulus for modulus in candidates
            if budget_ok(p, r, n, low, gap, modulus, True)
            and all(bits >> d & 1 for d in range(modulus, low, modulus))
        ]
        if not passing or not can_append_known_tail(prefix, fs[k:], low, gap, True):
            continue
        for modulus in passing:
            for i in candidates.pop(modulus):
                # An odd minimum needs only one child. For the same kind of
                # split, prefer the shortest certified prefix.
                choice = (slots[i][1] % 2 == 0, count, -modulus, i, gap, k)
                if best is None or choice < best:
                    best = choice
        if best is not None and not best[0]:
            break
    if best is None:
        return None
    _, count, _, i, gap, k = best
    return i, gap, k, count


def greedy_witness(ds, target):
    if target < 0:
        return None
    seed, total, bits = small_weights(ds, 2048)
    cap = len(ds)
    picked = []
    while target > total or not (bits >> target & 1):
        j = bisect_right(ds, target, hi=cap)
        if j <= len(seed):
            return None
        cap = j - 1
        d = ds[cap]
        picked.append(d)
        target -= d
    for i, d in reversed(list(enumerate(seed))):
        if d <= target:
            prefix_bits = 1
            for u in seed[:i]:
                prefix_bits |= prefix_bits << u
            if prefix_bits >> (target - d) & 1:
                picked.append(d)
                target -= d
    assert target == 0
    return picked


def witness(fs, n, excess):
    for i, (q, _) in enumerate(fs):
        rest = fs[:i] + fs[i + 1 :]
        ds = divisor_list(rest)
        for multiplier in (0, 1, *(p for p, _ in rest)):
            picked = greedy_witness(ds, excess - q * multiplier)
            if picked is not None:
                if multiplier:
                    picked.append(q * multiplier)
                assert len(picked) == len(set(picked)) and sum(picked) == excess
                assert all(0 < d < n and n % d == 0 for d in picked)
                return sorted(picked)
    raise AssertionError((fs, n, excess))


def subset_sum_runs(bits, total):
    """Return the maximal consecutive attained intervals of a small seed."""
    first = 0
    while first <= total:
        if not bits >> first & 1:
            first += 1
            continue
        stop = first + 1
        while stop <= total and bits >> stop & 1:
            stop += 1
        yield first, stop - 1
        first = stop


def bulk_ranges(first, stop, fs, n, sigma):
    proper = divisor_list(fs)[:-1]
    seed, seed_total, bits = small_weights(proper, 1024)
    remainder = proper[len(seed) :]
    ranges = []
    for low, seed_high in subset_sum_runs(bits, seed_total):
        high = seed_high
        # Grow the central run and retain the other runs for small endpoints.
        if low <= seed_total // 2 <= seed_high:
            for weight in remainder:
                if low + weight > high + 1:
                    break
                high += weight
        for multiple in (0, 1, *(q for q, _ in fs if q < n)):
            slope = 2 * n - sigma + multiple
            for shift in (0, n):
                start = max(first, (sigma - shift - high + slope - 1) // slope)
                end = min(stop, (sigma - shift - low) // slope + 1)
                if end - start >= 8:
                    ranges.append((start, end, low, seed_high, multiple, shift, slope))
    return seed, bits, remainder, ranges


def bulk_action(first, n, sigma, context):
    seed, bits, remainder, ranges = context
    candidates = (row for row in ranges if row[0] <= first <= row[1] - 8)
    best = max(
        candidates,
        key=lambda row: (row[1], row[3] + row[5] + row[6] * first),
        default=None,
    )
    if best is None:
        return None
    _, stop, low, seed_high, multiple, shift, slope = best
    target = sigma - shift - slope * first
    growth = []
    high = seed_high
    if high < target:
        available = remainder[:]
        while high < target:
            i = bisect_right(available, high + 1 - low) - 1
            assert i >= 0
            weight = available.pop(i)
            growth.append(weight)
            high += weight
        # The literal checker expects strictly increasing distinct weights.
        growth.sort()
    mask = (1 << (seed_high + 1 - low)) - 1
    assert bits >> low & mask == mask
    assert seed + growth == sorted(set(seed + growth))
    assert all(0 < d < n and n % d == 0 for d in seed + growth)
    high = seed_high
    for weight in growth:
        assert low + weight <= high + 1
        high += weight
    assert sigma <= high + shift + slope * first
    assert low + shift + slope * (stop - 1) <= sigma
    return {
        "stop": stop,
        "seed": seed,
        "growth": growth,
        "low": low,
        "seedHigh": seed_high,
        "multiple": multiple,
        "shift": shift,
    }


def prefix_bulk_ranges(first, stop, fs, n, sigma):
    """Find head ranges covered by lifting a short prefix's central interval."""
    ranges = []
    for k in range(2, min(len(fs), 7)):
        prefix = fs[:k]
        data = data_for_base(prefix)
        if data is None:
            continue
        low, _, gap = data
        base, base_sigma = number_and_sigma(prefix)
        if low == 0 or gap == 0 or 2 * low > base_sigma - base:
            continue
        if not can_append_known_tail(prefix, fs[k:], low, gap, True):
            continue
        high = sigma - n - low
        for multiple in (0, 1, *(q for q, _ in fs if q < n)):
            slope = 2 * n - sigma + multiple
            for shifted in (0, 1):
                shift = shifted * n
                start = max(first, (sigma - shift - high + slope - 1) // slope)
                end = min(stop, (sigma - shift - low) // slope + 1)
                if end - start >= 8:
                    ranges.append((start, end, k, gap, multiple, shifted, low))
    return ranges


def prefix_bulk_action(first, n, sigma, ranges):
    best = max(
        (row for row in ranges if row[0] <= first <= row[1] - 8),
        key=lambda row: (row[1], -row[2]),
        default=None,
    )
    if best is None:
        return None
    _, stop, k, gap, multiple, shifted, low = best
    slope = 2 * n - sigma + multiple
    assert sigma <= sigma - n - low + shifted * n + slope * first
    assert low + shifted * n + slope * (stop - 1) <= sigma
    return {
        "stop": stop, "gap": gap, "prefixSlots": k,
        "multiple": multiple, "shiftFlag": shifted,
    }


def sweep_actions(p, stop, fs, n, sigma, stats, bulk=False, prefix_bulk=False, unbounded=False):
    jump = (0, 0)
    for i, (small, s) in enumerate(minimum_deletions(fs, n, sigma)):
        deficiency = max(0, 2 * small - s)
        end = min(stop, s // deficiency + 1) if deficiency else stop
        if small < n and jump[1] < end:
            jump = i, end
    first = max(p, jump[1])
    actions = []
    prefix_ranges = prefix_bulk_ranges(first, stop, fs, n, sigma) if prefix_bulk else ()
    context = None
    while first < stop:
        if prefix_ranges:
            cert = prefix_bulk_action(first, n, sigma, prefix_ranges)
            if cert is not None:
                actions.append(["prefix interval", cert])
                stats["prefix bulk actions"] += 1
                stats["prefix bulk covered width"] += cert["stop"] - first
                first = cert["stop"]
                continue
        if bulk and stop - first >= 8:
            if context is None:
                context = bulk_ranges(first, stop, fs, n, sigma)
            cert = bulk_action(first, n, sigma, context)
            if cert is not None:
                actions.append(["interval", cert])
                stats["bulk actions"] += 1
                stats["bulk covered width"] += cert["stop"] - first
                stats["bulk seed weights"] += len(cert["seed"])
                stats["bulk growth weights"] += len(cert["growth"])
                first = cert["stop"]
                continue
        if not is_prime(first):
            end = first + 1
            while end < stop and not is_prime(end):
                end += 1
            actions.append(["composite", end])
            first = end
            continue
        new_n, new_sigma = n * first, sigma * (first + 1)
        excess = new_sigma - 2 * new_n
        assert (unbounded or new_n < BOUND) and excess >= 0
        actual = fs + ((first, 1),)
        is_primitive = all(s < 2 * m for m, s in minimum_deletions(actual, new_n, new_sigma))
        picked = witness(actual, new_n, excess) if excess > 0 and is_primitive else []
        if picked:
            stats["sweep witnesses"] += 1
            stats["witness weights"] += len(picked)
            stats["max witness weights"] = max(stats["max witness weights"], len(picked))
        actions.append(["point", picked])
        first += 1
    return actions


def exponent_cap_slot(slot, room):
    q, exponent, fixed = slot
    if not fixed:
        while room >= q:
            room //= q
            exponent += 1
    return q, exponent


def cap_is_deficient(coordinates):
    n, sigma = number_and_sigma(tuple(coordinates))
    return sigma <= 2 * n


def exponent_cap_ok(slots, floor, size):
    room = (BOUND - 1) // size
    full = slots + tuple((p, 1, False) for p in floor)
    return cap_is_deficient(exponent_cap_slot(slot, room) for slot in full)


def joint_exponent_certificate(slots, floor, size):
    room = (BOUND - 1) // size
    full = slots + tuple((p, 1, False) for p in floor)
    candidates = [i for i, (p, _, fixed) in enumerate(full) if not fixed and p <= room]
    if len(candidates) < 2:
        return None
    capped = [exponent_cap_slot(slot, room) for slot in full]
    for i in reversed(candidates):
        p, exponent, _ = full[i]
        _, ceiling = capped[i]
        for threshold in range(1, ceiling - exponent + 1):
            capped_low = capped[:i] + [(p, exponent + threshold - 1)] + capped[i + 1:]
            if not cap_is_deficient(capped_low):
                break
            reduced_room = room // p**threshold
            capped_high = [capped[i] if j == i else exponent_cap_slot(slot, reduced_room)
                           for j, slot in enumerate(full)]
            if cap_is_deficient(capped_high):
                return {"slot": i, "threshold": threshold}
    return None


def last_prime_certificate(p, r, slots, fs, n, sigma):
    deficiency = 2 * n - sigma
    if r != 1 or deficiency < 2 or not all(fixed for _, _, fixed in slots):
        return None
    last = (2 * n - 1) // deficiency
    square_too_large = last < p or BOUND <= n * last**2 or last % 2 == 0
    coefficient = 2 * n - deficiency * last
    for k in range(2, len(fs) + 1):
        prefix = fs[:k]
        if prod(e + 1 for _, e in prefix) > 16000:
            break
        base = data_for_base(prefix)
        if base is None:
            continue
        low, bits, gap = base
        u, s = number_and_sigma(prefix)
        if not low or not gap or 2 * low > s - u:
            continue
        if (2 * gap + 1) * (2 * low + 8 * gap + 8) > sigma - n:
            continue
        if not can_append_known_tail(prefix, fs[k:], low, gap, True):
            continue
        if all(
            bits >> e & 1 or ((sigma - e) % deficiency and (
                square_too_large or sigma + e * (last - 1) < coefficient * last**2
            ))
            for e in range(1, low)
        ):
            return {"gap": gap, "prefixSlots": k}
    return None


def run(output, freeze_mode, first_only, root=ROOT, max_states=0, structure_only=False,
        fast=False, bulk=False, prefix_bulk=False, unbounded=False, parity=False, last_prime=False,
        joint_exponent=False):
    if parity and (not fast or unbounded):
        raise ValueError("Parity replay requires bounded fast mode")
    if last_prime and not parity:
        raise ValueError("Last-prime replay requires parity mode")
    if joint_exponent and not last_prime:
        raise ValueError("Joint-exponent replay requires last-prime mode")
    pending = [root]
    stats = Counter()
    while pending and (not max_states or stats["states"] < max_states):
        box = pending.pop()
        p, r, slots = box
        stats["states"] += 1
        fs = minimum(slots)
        n, sigma = number_and_sigma(fs)
        floor = ranked_floor(p, r)
        tail_product = prod(floor)
        tag = None
        children = []
        data = {}
        num = prod(geometric_sum(q, e) if fixed else q for q, e, fixed in slots)
        den = prod(q**e if fixed else q - 1 for q, e, fixed in slots)
        if not unbounded and BOUND <= n * tail_product:
            tag = "size"
        elif not unbounded and fast and exponent_cap_ok(slots, floor, n * tail_product):
            tag = "exponent cap"
        else:
            forced = [] if unbounded else [
                i for i, (q, _, fixed) in enumerate(slots)
                if not fixed and BOUND <= n * tail_product * q
            ]
            if freeze_mode == "step" and not fast and forced:
                i = forced[0]
                q, e, _ = slots[i]
                tag = "freeze"
                children.append((p, r, replace_slot(slots, i, (q, e, True))))
            else:
                if forced:
                    stats["batch-frozen states"] += 1
                    stats["batch-frozen slots"] += len(forced)
                    forced_set = set(forced)
                    slots = tuple((q, e, fixed or i in forced_set)
                                  for i, (q, e, fixed) in enumerate(slots))
                    num = prod(geometric_sum(q, e) if fixed else q for q, e, fixed in slots)
                    den = prod(q**e if fixed else q - 1 for q, e, fixed in slots)
                if num * tail_product <= 2 * den * prod(q - 1 for q in floor):
                    tag = "saturation"
                elif sigma >= 2 * n:
                    tag = "minimum"
                    if r == 0 and sigma > 2 * n and all(
                        s < 2 * m for m, s in minimum_deletions(fs, n, sigma)
                    ):
                        if not structure_only:
                            data["witness"] = witness(fs, n, sigma - 2 * n)
                        stats["minimum witnesses"] += 1
                else:
                    palette = palette_certificate(p, r, slots, fs, n, sigma, first_only,
                                                  structure_only, fast or unbounded)
                    if palette is not None:
                        tag = "palette"
                        data["palette"] = palette
                        count = palette["prefixSlots"]
                        stats["full palette entries"] += prod(e + 1 for _, e in fs)
                        stats["base palette entries"] += prod(e + 1 for _, e in fs[:count])
                        stats["shorter palette bases"] += count < len(fs)
                    elif last_prime and (last_hint := last_prime_certificate(p, r, slots, fs, n, sigma)):
                        tag = "last prime"
                        data["lastPrime"] = last_hint
                    elif parity and (odd_hint := odd_palette_certificate(p, r, slots, fs, n, sigma)):
                        i, gap, count, entries = odd_hint
                        q, e, _ = slots[i]
                        tag = "parity"
                        data["parity"] = {"slot": i, "gap": gap, "prefixSlots": count}
                        stats["parity base entries"] += entries
                        if e % 2:
                            stats["odd minimum advanced"] += 1
                            children.append((p, r, replace_slot(slots, i, (q, e + 1, False))))
                        else:
                            stats["even minimum split"] += 1
                            children.extend([
                                (p, r, replace_slot(slots, i, (q, e, True))),
                                (p, r, replace_slot(slots, i, (q, e + 2, False))),
                            ])
                    elif joint_exponent and (joint_hint :=
                            joint_exponent_certificate(slots, floor, n * tail_product)):
                        tag = "joint exponent cap"
                        data["jointExponentCap"] = joint_hint
                    else:
                        threshold = 2 * ((sigma // (2 * n - sigma) + 1) // 2) + 1
                        if r and p < threshold:
                            tag = "threshold"
                            if r == 1:
                                tag = "sweep"
                                stop = threshold
                                if not unbounded:
                                    stop = min(stop, 2 * (((BOUND - 1) // n + 1) // 2) + 1)
                                data["stop"] = stop
                                if not structure_only:
                                    data["actions"] = sweep_actions(
                                        p, stop, fs, n, sigma, stats, bulk or prefix_bulk,
                                        prefix_bulk, unbounded
                                    )
                                    stats["sweep actions"] += len(data["actions"])
                                stats["sweep widths"] += max(0, stop - p)
                            children.append((threshold, r, slots))
                        else:
                            i = choose_wide_slot(p, r, slots, num, den)
                            if i is not None:
                                tag = "exponent"
                                q, e, fixed = slots[i]
                                assert not fixed
                                children.extend([
                                    (p, r, replace_slot(slots, i, (q, e, True))),
                                    (p, r, replace_slot(slots, i, (q, e + 1, False))),
                                ])
                            else:
                                assert r > 0, box
                                q = first_allowed_odd(p)
                                if p < q:
                                    tag = "composite jump"
                                    children.append((q, r, slots))
                                else:
                                    tag = "prime"
                                    children.append((p + 2, r, slots))
                                    if is_prime(p):
                                        children.append((p + 2, r - 1, slots + ((p, 1, False),)))
        stats[tag] += 1
        if output is not None:
            data.update(kind=tag, box=key(box), children=[key(child) for child in children])
            if slots != box[2]:
                data["afterFreeze"] = key((p, r, slots))
            print(json.dumps(data, separators=(",", ":")), file=output)
        pending.extend(reversed(children))
    stats["pending"] = len(pending)
    return stats


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--trace", type=Path)
    parser.add_argument("--prime", type=int, default=3)
    parser.add_argument("--support", type=int, default=14)
    parser.add_argument("--initial-box", "--root", type=parse_initial_box,
                        help="override the root with cutoff;remaining;prime,exponent,fixed[:...]")
    parser.add_argument("--max-states", type=int, default=0)
    parser.add_argument("--structure-only", action="store_true",
                        help="count bounded sweep widths without enumerating their primes or witnesses")
    parser.add_argument("--freeze-mode", choices=("step", "batch"), default="step")
    parser.add_argument("--first-only", action="store_true", help="only use the first prime-power lift")
    parser.add_argument("--fast", action="store_true",
                        help="use batch size fixes, finite caps and the alternate fresh-prime budget")
    parser.add_argument("--bulk", action="store_true",
                        help="close last-prime ranges with literal subset-sum interval certificates")
    parser.add_argument("--prefix-bulk", action="store_true",
                        help="try short-prefix intervals before literal intervals and points")
    parser.add_argument("--unbounded", action="store_true",
                        help="omit every size-conditioned rule and use the alternate palette")
    parser.add_argument("--parity", action="store_true",
                        help="exclude odd exponents by a checked palette in bounded fast mode")
    parser.add_argument("--last-prime", action="store_true",
                        help="close fixed-core terminal boxes by checking small excesses")
    parser.add_argument("--joint-exponent", action="store_true",
                        help="split the remaining exponent budget across one open slot")
    args = parser.parse_args()
    if not is_prime(args.prime) or args.support < 1 or args.max_states < 0:
        parser.error("expected an odd prime, positive support, and nonnegative state cap")
    if args.trace is not None and args.structure_only:
        parser.error("--structure-only does not emit a replayable trace")
    if args.parity and (not args.fast or args.unbounded):
        parser.error("--parity requires bounded --fast mode")
    if args.last_prime and not args.parity:
        parser.error("--last-prime requires --parity")
    if args.joint_exponent and not args.last_prime:
        parser.error("--joint-exponent requires --last-prime")
    root = args.initial_box or root_box(args.prime, args.support)
    first_only = args.first_only or args.fast or args.unbounded
    if args.trace is None:
        print(dict(run(None, args.freeze_mode, first_only, root,
                       args.max_states, args.structure_only, args.fast, args.bulk,
                       args.prefix_bulk, args.unbounded, args.parity, args.last_prime,
                       args.joint_exponent)))
    else:
        with args.trace.open("w") as out:
            print(dict(run(out, args.freeze_mode, first_only, root,
                           args.max_states, fast=args.fast, bulk=args.bulk,
                           prefix_bulk=args.prefix_bulk, unbounded=args.unbounded,
                           parity=args.parity, last_prime=args.last_prime,
                           joint_exponent=args.joint_exponent)))
