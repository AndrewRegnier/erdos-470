"""Finite portions of the anchor-retention test. All bounds use exact integers."""
from fractions import Fraction
from itertools import count
from math import isqrt, prod


def primes():
    return (p for p in count(3, 2) if all(p % k for k in range(2, isqrt(p) + 1)))


def subset_bits(weights):
    sums = 1
    for d in weights:
        sums |= sums << d
    return sums


def check(b, limit):
    divisors = [d for d in range(1, b + 1) if b % d == 0]
    sigma = sum(divisors)
    assert 2*b - sigma == 6
    index = max(Fraction(sum(k for k in divisors if d % k == 0), d)
                for d in divisors if d != b)
    assert index == Fraction(192, 105)
    full, proper = subset_bits(divisors), subset_bits(divisors[:-1])
    screened = 0
    tail = []
    for p in primes():
        if b % p == 0:
            continue
        excess = sigma - 6*p
        if excess > 0:
            assert any(proper >> k & 1 and full >> (excess - p*k) & 1
                       for k in range(excess//p + 1))
            screened += 1
            continue
        tail.append(p)
        index *= Fraction(p, p-1)
        if index >= 2:
            break
    assert len(tail) == limit+1
    # A deficient divisor cannot be made abundant by raising its tail exponents
    # when even the saturated bound is below two.
    prior = index * Fraction(tail[-1]-1, tail[-1])
    assert prior < 2
    print(b, 'pseudoperfect single-prime extensions:', screened,
          'first tail primes:', tail[0], 'through', tail[-1],
          'largest guaranteed count:', limit,
          'minimum size to exceed that count:', b*prod(tail))


def first_gap(b, first_failure, limit, first_fresh):
    # If no prime was lifted, maximize the tail at the first allowed failure.
    index = Fraction(192, 105)
    used = []
    for p in primes():
        if p < first_failure:
            continue
        used.append(p)
        previous = index
        index *= Fraction(p, p-1)
        if index >= 2:
            break
    assert len(used) == limit+1 and previous < 2
    # One lift gives m >= b*first_fresh and raises the next failure floor.
    floor = 309*b*first_fresh//315 - 5
    retention_ratio = Fraction(13, 12) if b == 315 else Fraction(12, 11)
    assert Fraction(floor, floor-1)**limit < retention_ratio
    print(b, 'first failure at or above', first_failure, 'retained through', limit,
          'tail primes; first possible last prime', used[-1])


if __name__ == '__main__':
    check(315, 12)
    check(1155, 46)
    first_gap(315, 311, 36, 107)
    first_gap(1155, 1151, 145, 389)
