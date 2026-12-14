"""Select a certified interval at a lower exponent for a sweep action."""

from bisect import bisect_right
from functools import lru_cache
from math import prod


@lru_cache(maxsize=50000)
def number_and_sigma(fs):
    return (prod(p**e for p, e in fs),
            prod((p**(e + 1) - 1) // (p - 1) for p, e in fs))


@lru_cache(maxsize=50000)
def gap_bound(fs):
    if not fs:
        return 0
    (p, e), *tail = fs
    rest = tuple(tail)
    gap = gap_bound(rest)
    if not e:
        return gap
    u, sigma = number_and_sigma(rest)
    full_gap = max(gap, 2 * u - sigma)
    penultimate = p**(e - 1)
    final = penultimate * p
    return max(full_gap,
               penultimate * full_gap - sigma * ((penultimate - 1) // (p - 1)),
               final * gap - sigma * ((final - 1) // (p - 1)))


@lru_cache(maxsize=50000)
def central_seed(fs):
    ds = [1]
    for p, e in fs:
        ds = [d * p**j for j in range(e + 1) for d in ds]
    ds.sort()
    ds.pop()
    total = sum(ds)
    size = 0
    budget = 0
    bits = 1
    for d in ds:
        if budget + d > 1024:
            break
        bits |= bits << d
        budget += d
        size += 1
    low = (((1 << (budget // 2 + 1)) - 1) & ~bits).bit_length()
    high = budget - low
    if low == 0 or high < low:
        return None
    for d in ds[size:]:
        if total // 2 <= high:
            break
        if low + d > high + 1:
            return None
        high += d
    return (low, bits) if total // 2 <= high else None


def central_low(fs):
    result = central_seed(fs)
    return None if result is None else result[0]


@lru_cache(maxsize=50000)
def central_growth(fs):
    """Explicit sparse weights reaching the midpoint after the usual seed."""
    ds = [1]
    for p, e in fs:
        ds = [d * p**j for j in range(e + 1) for d in ds]
    ds.sort()
    ds.pop()
    target = sum(ds) // 2
    seed = central_seed(fs)
    if seed is None:
        raise ValueError(f"No central certificate for {fs}")
    low, _ = seed
    budget = 0
    count = 0
    for d in ds:
        if budget + d > 1024:
            break
        budget += d
        count += 1
    ds = ds[count:]
    high = budget - low
    growth = []
    while high < target:
        index = bisect_right(ds, high + 1 - low) - 1
        if index < 0:
            raise ValueError(f"No continuation for {fs}")
        d = ds.pop(index)
        high += d
        growth.append(d)
    return sorted(growth)


@lru_cache(maxsize=30000)
def candidate_lifts(fs):
    choices = []
    for slot, (p, e) in enumerate(fs):
        rest = fs[:slot] + fs[slot + 1:]
        u, sigma = number_and_sigma(rest)
        gap = gap_bound(rest)
        for a in range(min(e, 8)):
            base = ((p, a),) + rest
            m, s = number_and_sigma(base)
            next_power = p**(a + 1)
            low = central_low(base)
            if low is None:
                continue
            if next_power * gap + 2 * low > s - m + 1:
                continue
            if m + 2 * low > s - m + next_power * (sigma - u) + 1:
                continue
            divisor_count = prod(exponent + 1 for _, exponent in base)
            choices.append((divisor_count, low, slot, a))
    return sorted(choices)


def choose_lift(slots, first, stop, multiple, shift):
    fs = tuple((p, e) for p, e, _ in slots)
    n, sigma = number_and_sigma(fs)
    slope = 2 * n - sigma + multiple
    lower = sigma - shift - slope * (stop - 1)
    upper = sigma - shift - slope * first
    for _, low, slot, exponent in candidate_lifts(fs):
        if low <= lower and upper <= sigma - n - low:
            return slot * 8 + exponent
    return None


def choose_point_lift(slots, preferred_slot, preferred_shift):
    fs = tuple((p, e) for p, e, _ in slots)
    n, sigma = number_and_sigma(fs)
    best = None
    for i, (p, _) in enumerate(fs):
        rest = fs[:i] + fs[i + 1:]
        m, s = number_and_sigma(rest)
        shifts = [0, 1, *(q for q, _ in rest)]
        order = sorted(range(len(shifts)), key=lambda j: (i != preferred_slot or j != preferred_shift, j))
        for count, low, slot, a in candidate_lifts(rest):
            if best is not None and count >= best[0]:
                break
            for j in order:
                excess = sigma - 2 * n - p * shifts[j]
                for add_core in (0, 1):
                    target = excess - add_core * m
                    if low <= target <= s - m - low:
                        best = count, i * 8 + j, slot * 16 + a * 2 + add_core
                        break
                if best is not None and best[0] == count:
                    break
    return None if best is None else best[1:]
