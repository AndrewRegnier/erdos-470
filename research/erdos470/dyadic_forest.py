"""Exact finite checks used in dyadic_forest.md."""
from fractions import Fraction
from math import isqrt, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def path_bound(q, forbidden, depth):
    if depth == 0:
        return Fraction(q + 1, q - 1)

    # Check multipliers 2 through 8. Every remaining successor is >= 10q-1.
    remainder = 10 * q - 1
    best = Fraction(remainder + 1, remainder - 1)
    for multiplier in (2, 4, 6, 8):
        successor = multiplier * q - 1
        if successor != forbidden and prime(successor):
            best = max(best, path_bound(successor, forbidden, depth - 1))
    return Fraction(q + 1, q) * best


def check_base(p):
    factors = (3, 5, 7, p)
    n = prod(factors)
    divisors = [1]
    for factor in factors:
        divisors += [factor * d for d in divisors]
    divisors.remove(n)
    bits = 1
    total = 0
    for d in sorted(divisors):
        assert d <= total + 2
        bits |= bits << d
        total += d
    assert all(bits >> x & 1 for x in (6, 12))
    assert all(bits >> x & 1 for x in range(18, total - 17))
    print(n, total)


def main():
    for forbidden in (3, 5, 7):
        index = Fraction(3072, 3071) * prod(
            path_bound(q, forbidden, 3) for q in (3, 7, 31, 127)
            if q != forbidden
        )
        assert index < 2
        print(forbidden, index)

    possible = []
    for p in range(9, 78, 2):
        if prime(p):
            odd = p + 1
            while odd % 2 == 0:
                odd //= 2
            if 35 % odd == 0:
                possible.append(p)
    assert possible == [13, 19, 31]
    for p in possible:
        check_base(p)


if __name__ == "__main__":
    main()
