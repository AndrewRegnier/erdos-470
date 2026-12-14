"""Exact support-four exclusion for 35*u - 32*sigma(u) = 1."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import prod

from flint import fmpz

from anchor105_equation import TARGET, exponent_boxes, index, next_prime_cap, saturated


@lru_cache(None)
def prime(p):
    return bool(fmpz(p).is_prime())


def index_bounds(free, fixed_index):
    low = fixed_index * prod(index(p, power) for p, power in free)
    high = fixed_index * prod(saturated(p) for p, _ in free)
    return low, high


def splitting_prime(free):
    i = min(range(len(free)), key=lambda i: free[i][0] * free[i][1])
    p, power = free[i]
    return p, power, free[:i] + free[i + 1:]


def classify_four():
    stats = Counter()
    solutions = set()

    def complete_support(free, fixed_index, fixed_product):
        stats["full exponent nodes"] += 1
        low, high = index_bounds(free, fixed_index)
        if low >= TARGET:
            return
        minimum = fixed_product * prod(power for _, power in free)
        if high < TARGET and minimum * (35 - 32 * high) > 1:
            return
        if minimum * (35 - 32 * low) == 1:
            solutions.add(minimum)
            # A strict multiple supported on these same primes is above target.
            return
        if free:
            p, power, rest = splitting_prime(free)
            complete_support(rest, fixed_index * index(p, power), fixed_product * power)
            complete_support(rest + ((p, p * power),), fixed_index, fixed_product)

    def last_prime_box(free, fixed_index, fixed_product, third):
        stats["terminal quotient nodes"] += 1
        low, high = index_bounds(free, fixed_index)
        assert high < TARGET
        first = max(third + 2, 35 // (35 - 32 * low))
        last = 35 // (35 - 32 * high)
        if last < first:
            return
        if last - first > 48 and free:
            p, power, rest = splitting_prime(free)
            last_prime_box(rest, fixed_index * index(p, power), fixed_product * power, third)
            last_prime_box(rest + ((p, p * power),), fixed_index, fixed_product, third)
            return
        for q in range(first | 1, last + 1, 2):
            if prime(q):
                stats["terminal prime rows"] += 1
                complete_support(free + ((q, q),), fixed_index, fixed_product)

    first_bound = next_prime_cap(Fraction(1), 1, 4)
    assert first_bound == 45
    for p in range(11, first_bound + 1, 2):
        if not prime(p):
            continue
        first_index = index(p, p) if p == 11 else saturated(p)
        free, fixed_index, fixed_product = ((), first_index, p) if p == 11 else ((p,), Fraction(1), 1)
        second_bound = next_prime_cap(first_index, p, 3)
        for q in range(p + 2, second_bound + 1, 2):
            if not prime(q):
                continue
            prefix_upper = max((upper for _, _, _, upper in
                                exponent_boxes(free + (q,), fixed_index, fixed_product)), default=None)
            if prefix_upper is None:
                continue
            third_bound = next_prime_cap(prefix_upper, p * q, 2)
            for r in range(q + 2, third_bound + 1, 2):
                if not prime(r):
                    continue
                stats["triple supports"] += 1
                for remaining, idx, value, _ in exponent_boxes(free + (q, r), fixed_index, fixed_product):
                    stats["deficient prefix rows"] += 1
                    last_prime_box(tuple((base, base) for base in remaining), idx, value, r)
    assert not solutions
    print("four-prime solutions", sorted(solutions), dict(stats))


def check_squarefree_descendant():
    a = 35 * 7767947
    value = a * a - a + 1
    factors = (283, 52807, 4946188501)
    assert prod(factors) == value and all(prime(p) for p in factors)
    divisors = [1]
    for p in factors:
        divisors.extend([d * p for d in divisors])
    pairs = [(a - 1 + d, a - 1 + value // d) for d in divisors if d * d <= value]
    assert len(pairs) == 4 and all(not (prime(p) and prime(q)) for p, q in pairs)
    print("squarefree two-prime descendant pairs excluded", len(pairs))


if __name__ == "__main__":
    classify_four()
    check_squarefree_descendant()
