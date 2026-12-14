"""Exclude missing actual excess 2*m+12*j for j=1,2,3 in the late four-tail sector."""

from itertools import combinations, product
from fractions import Fraction
from math import ceil, floor, gcd, isqrt, prod

from flint import fmpq_poly as Poly

from anchor105_four_excess import CUTOFF, X, positive


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def check_three_centers(offsets, exponents):
    low_num, low_den = X - 3, X
    high_num, high_den = X - 3, X
    for offset, exponent in zip(offsets, exponents):
        prime = X + offset
        geometric = sum((prime**j for j in range(exponent + 1)), Poly())
        low_num *= geometric
        low_den *= prime**exponent
        if exponent == 5:
            high_num *= prime
            high_den *= prime - 1
        else:
            high_num *= geometric
            high_den *= prime**exponent

    low_def = low_den - low_num
    high_def = high_den - high_num
    positive(low_def)
    positive(high_def)
    positive(2000 * low_num - X**2 * low_def)
    positive(X**2 * high_def - high_num)
    positive(low_den * high_def - 16 * X**2 * high_den)

    quotient, _ = divmod(low_num, low_def)
    denominator = quotient.denom()
    lower = 4 * X * (low_num - quotient * low_def) - low_def
    upper = high_num - quotient * high_def
    if lower(CUTOFF) > 0:
        positive(lower)
        positive(high_def - denominator * upper)
    else:
        positive(4 * X * low_def + denominator * lower)
        positive(-upper)


def check_small_core():
    m = 1155
    triples = quadruples = 0
    for j in range(1, (m - 121) // 12 + 1):
        excess = 2 * m + 12 * j
        half_excess = excess // 2
        centers = sorted(m + 12 * j - h for h in (-8, -4, -2, 2) if prime(m + 12 * j - h))
        if len(centers) == 4:
            quadruples += 1
            low_excess = (2 * m - 6) * prod(p + 1 for p in centers) - 2 * m * prod(centers)
            saturated_index = Fraction(2 * m - 6, m) * prod(Fraction(p, p - 1) for p in centers)
            assert low_excess > excess or saturated_index <= 2
        for ps in combinations(centers, 3):
            triples += 1
            for exponents in product(range(1, 6), repeat=3):
                powers = [p**a for p, a in zip(ps, exponents)]
                exact = [Fraction(p * power - 1, (p - 1) * power) for p, power in zip(ps, powers)]
                low_ratio = Fraction(m - 3, m) * prod(exact)
                high_ratio = Fraction(m - 3, m) * prod(
                    Fraction(p, p - 1) if a == 5 else ratio
                    for p, a, ratio in zip(ps, exponents, exact)
                )
                assert 0 < low_ratio <= high_ratio < 1
                low = low_ratio / (1 - low_ratio)
                high = high_ratio / (1 - high_ratio)
                min_product = m * prod(powers)
                min_deficiency = min_product * (1 - high_ratio)
                assert min_product * low_ratio > half_excess
                linear_error = half_excess / min_deficiency
                power_error = high / low**2 + half_excess / (min_deficiency * low)
                for shift, error in ((0, linear_error), (1, power_error)):
                    assert all(not prime(q + shift) for q in range(
                        max(excess + 1 - shift, ceil(low - error)), floor(high) + 1))
    assert (triples, quadruples) == (23, 2)
    print("1155 positive affine range", triples, "triples and", quadruples, "quadruples")


def run():
    assert CUTOFF == 10**8
    # At most four center primes, each at most m+56. If all four are
    # present the squarefree index alone gives a larger actual excess.
    index_numerator = (2 * X - 6) * (X + 57)**4 - 2 * X * (X + 56)**4
    comparison = (X - 40)**4 * index_numerator - (2 * X + 36) * (X + 56)**4
    shifted = comparison(X + 1155)
    assert shifted[0] > 0 and all(coefficient >= 0 for coefficient in shifted)

    for j in (1, 2, 3):
        # Below the cutoff the independent deficiency-six sieve has only
        # the core 1155, whose actual core fringe omits only the digit 2.
        small_centers = [1155 + 12 * j - h for h in (-8, -4, -2, 2)]
        assert sum(prime(p) for p in small_centers) <= 2
        offsets = sorted(12 * j - h for h in (-20, -8, -4, -2, 2, 14)
                         if gcd(12 * j - h, 105) == 1)
        boxes = 0
        for triple in combinations(offsets, 3):
            for exponents in product(range(1, 6), repeat=3):
                check_three_centers(triple, exponents)
                boxes += 1
        print(12 * j, offsets, boxes)
    check_small_core()


if __name__ == "__main__":
    run()
