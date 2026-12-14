"""Exclude primitive abundant n divisible by 45 with at most three exceptions."""

from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod

from prime_power_smooth_excess_two import mersennes, prime, sigma_power, subsets


def mersenne_tail(cutoff):
    return Fraction(2**cutoff, 2**cutoff - 1)


def mersenne_bound(excluded):
    return mersenne_tail(13) * prod(
        Fraction(q + 1, q) for _, q in mersennes(13) if q not in excluded
    )


def has_excess_subset(n, excess, factors):
    if excess == 0:
        return "perfect"
    limit = min(excess, n - 1)
    divisors = [1]
    for q, exponent in factors:
        powers = [q**i for i in range(exponent + 1)]
        divisors = [d * power for d in divisors for power in powers if d * power <= limit]
    divisors.sort()

    if excess < 50_000_000:
        mask = (1 << (excess + 1)) - 1
        sums = 1
        for d in divisors:
            sums = (sums | (sums << d)) & mask
        return "subset bitset" if sums >> excess & 1 else None

    split = bisect_right(divisors, 10_000)
    seed = divisors[:split]
    sums = 1
    for d in seed:
        sums |= sums << d
    total = sum(seed)
    middle = total // 2
    for point in range(middle, max(middle - 6, -1), -1):
        if sums >> point & 1:
            break
    else:
        return None

    low = high = point
    while low > 0 and sums >> (low - 1) & 1:
        low -= 1
    while high < total and sums >> (high + 1) & 1:
        high += 1
    for d in divisors[split:]:
        if d > high - low + 1:
            break
        high += d
    return "subset interval" if low <= excess <= high else None


def exponent_boxes(first, last):
    return [(a, True) for a in range(first, last + 1)] + [(last + 1, False)]


def verify_sector(has_seven):
    if has_seven:
        fixed = [(3, 2), (5, 1), (7, 1)]
        excluded = {3, 5, 7, 31}
        base_bound, cutoff, exponent_cutoff = 677, 19, 4
        core_bound = Fraction(624, 315) * mersenne_bound(excluded)
    else:
        fixed = []
        excluded = {3, 5, 7}
        base_bound, cutoff, exponent_cutoff = 41, 31, 8
        core_bound = Fraction(3, 2) * Fraction(5, 4) * mersenne_bound(excluded)
    assert core_bound * Fraction(base_bound, base_bound - 1) < 2

    pool = [q for _, q in mersennes(cutoff) if q not in excluded]
    fixed_index = prod(Fraction(sigma_power(q, a), q**a) for q, a in fixed)
    counts = Counter()
    exact = {}
    for p in range(11, base_bound, 2):
        if p in excluded or not prime(p):
            continue
        bases = (p,) if has_seven else (3, 5, p)
        choices = [exponent_boxes(2 if q == 3 else 1, exponent_cutoff) for q in bases]
        available = [q for q in pool if q != p]
        for exponents in product(*choices):
            variable = [(q, a) for q, (a, _) in zip(bases, exponents)]
            lower = fixed_index * prod(Fraction(sigma_power(q, a), q**a) for q, a in variable)
            upper = fixed_index * mersenne_tail(cutoff) * prod(
                Fraction(sigma_power(q, a), q**a) if is_fixed else Fraction(q, q - 1)
                for q, (a, is_fixed) in zip(bases, exponents)
            )
            for chosen in subsets(available):
                index = prod(Fraction(q + 1, q) for q in chosen)
                if upper * index <= 2:
                    counts["index at most two"] += 1
                    continue
                assert lower * index >= 2, (has_seven, p, exponents, chosen)
                factors = fixed + variable + [(q, 1) for q in chosen]
                minimum = prod(q**a for q, a in factors)
                divisor_sum = prod(sigma_power(q, a) for q, a in factors)
                if any(
                    divisor_sum // sigma_power(q, a) * sigma_power(q, a - 1) >= 2 * (minimum // q)
                    for q, a in factors
                ):
                    counts["nondeficient proper divisor"] += 1
                    continue
                counts["nondeficient exact minimum boxes"] += 1
                exact[minimum] = (divisor_sum - 2 * minimum, factors)

    for n, (excess, factors) in exact.items():
        method = has_excess_subset(n, excess, factors)
        assert method is not None, (n, excess, factors)
        counts[method] += 1
    print(f"7 divides n: {has_seven}")
    for label, count in sorted(counts.items()):
        print(f"  {label}: {count:,}")


def verify_small_certificates():
    certificates = [
        (945, [(3, 3), (5, 1), (7, 1)], (27, 3)),
        (1575, [(3, 2), (5, 2), (7, 1)], (63, 7, 3, 1)),
        (2205, [(3, 2), (5, 1), (7, 2)], (35, 1)),
        (9765, [(3, 2), (5, 1), (7, 1), (31, 1)], (1, 3, 5, 7, 9, 15, 21, 31, 35, 63, 93, 155)),
    ]
    for n, factors, chosen in certificates:
        assert n == prod(q**a for q, a in factors)
        assert all(0 < d < n and n % d == 0 for d in chosen)
        assert len(chosen) == len(set(chosen))
        assert sum(chosen) == prod(sigma_power(q, a) for q, a in factors) - 2 * n


if __name__ == "__main__":
    verify_small_certificates()
    verify_sector(False)
    verify_sector(True)
