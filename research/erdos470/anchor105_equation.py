"""Solve 35u - 32*sigma(u) = 1 for odd u coprime to 105, through three primes."""

from collections import Counter
from fractions import Fraction
from functools import cache
from math import isqrt, prod


TARGET = Fraction(35, 32)


@cache
def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def index(p, power):
    """Abundancy at the exact prime power `power`."""
    return Fraction(p * power - 1, (p - 1) * power)


def saturated(p):
    return Fraction(p, p - 1)


def next_prime_cap(prefix_index, prefix_product, free_count):
    """Last integer allowed by an index bound on all remaining primes."""
    assert prefix_index < TARGET and free_count >= 1

    def permits(r):
        return (prefix_index * saturated(r)**free_count
                + Fraction(1, 32 * prefix_product * r**free_count) >= TARGET)

    low, high = 1, 2
    while permits(high):
        low, high = high, 2 * high
    while low + 1 < high:
        mid = (low + high) // 2
        if permits(mid):
            low = mid
        else:
            high = mid
    return low


def exponent_boxes(free, fixed_index, fixed_product, stats=None):
    """Cover every index below 35/32 by boxes with a saturated bound below it."""
    if stats is not None:
        stats["exponent nodes"] += 1
    minimum = fixed_index * prod(index(p, p) for p in free)
    if minimum >= TARGET:
        return
    upper = fixed_index * prod(saturated(p) for p in free)
    assert upper != TARGET
    if upper < TARGET:
        yield free, fixed_index, fixed_product, upper
        return

    threshold = 2
    while fixed_index * prod(index(p, p**threshold) for p in free) < TARGET:
        threshold += 1
    if stats is not None:
        stats["max split threshold"] = max(stats["max split threshold"], threshold)
    for j, p in enumerate(free):
        others = free[:j] + free[j + 1:]
        power = p
        for _ in range(1, threshold):
            yield from exponent_boxes(others, fixed_index * index(p, power), fixed_product * power, stats)
            power *= p


def bounded_powers(free, fixed_index, fixed_product, bound):
    if not free:
        if fixed_product <= bound:
            yield fixed_product, fixed_index
        return
    p, *rest = free
    tail_minimum = prod(rest)
    power = p
    while fixed_product * power * tail_minimum <= bound:
        yield from bounded_powers(rest, fixed_index * index(p, power), fixed_product * power, bound)
        power *= p


def candidate_supports(count):
    for p in range(11, next_prime_cap(Fraction(1), 1, count) + 1, 2):
        if not prime(p):
            continue
        # Exponent two at 11 already exceeds the target index.
        if p == 11:
            fixed_index, fixed_product, free = index(p, p), p, ()
            lead_upper = fixed_index
        else:
            fixed_index, fixed_product, free = Fraction(1), 1, (p,)
            lead_upper = saturated(p)
        if count == 1:
            yield free, fixed_index, fixed_product
            continue
        q_cap = next_prime_cap(lead_upper, p, count - 1)
        for q in range(p + 2, q_cap + 1, 2):
            if not prime(q):
                continue
            prefix = free + (q,)
            if count == 2:
                yield prefix, fixed_index, fixed_product
                continue
            prefix_upper = max((upper for _, _, _, upper in
                                exponent_boxes(prefix, fixed_index, fixed_product)), default=None)
            if prefix_upper is None:
                continue
            r_cap = next_prime_cap(prefix_upper, p * q, 1)
            for r in range(q + 2, r_cap + 1, 2):
                if prime(r):
                    yield prefix + (r,), fixed_index, fixed_product


def classify(count):
    assert 1 <= count <= 3
    stats = Counter()
    solutions = set()
    for free, fixed_index, fixed_product in candidate_supports(count):
        stats["supports"] += 1
        for primes, index_fixed, product_fixed, upper in exponent_boxes(free, fixed_index, fixed_product, stats):
            bound = 1 / (35 - 32 * upper)
            for u, exact_index in bounded_powers(primes, index_fixed, product_fixed, bound):
                stats["finite exponent points"] += 1
                sigma = exact_index * u
                assert sigma.denominator == 1
                if 35 * u - 32 * sigma == 1:
                    solutions.add(u)
    return solutions, stats


if __name__ == "__main__":
    for count, expected in enumerate(({11}, set(), {7767947}), 1):
        solutions, stats = classify(count)
        assert solutions == expected
        print(count, sorted(solutions), dict(stats))
