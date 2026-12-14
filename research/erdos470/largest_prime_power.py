"""Extend the eight-prime squarefree check to any exponent on the largest prime."""
from bisect import bisect_right
from collections import Counter
from math import gcd

from squarefree import FANG_BOUND, interval_certificate, odd_prime


def check_individual(m, sigma, primes, p, stats):
    if not odd_prime(p):
        return
    prefix = m * p
    z = sigma * (p + 1)
    d = 2 * prefix - z
    q, remainder = divmod(z, d)
    q += 1
    if remainder == 0 or q <= p:
        return
    # An actual prime q must satisfy these identities. Checking composite q
    # as formal weights too costs little and avoids a large primality test.
    g = 2 * prefix - d * q
    assert 0 < g < d
    power = q
    while g * power < z:
        power *= q
    n = prefix * power
    if n <= FANG_BOUND:
        return
    excess, remainder = divmod(g * power - z, q - 1)
    assert remainder == 0
    base = [1]
    for prime in primes + (p,):
        base += [prime * v for v in base]
    divisors = base[:]
    weight = 1
    while weight < power:
        weight *= q
        divisors.extend(weight * v for v in base)
    proper = sorted(divisors)[:-1]
    assert sum(proper) == n + excess

    def represents(count, value):
        if value == 0:
            return True
        i = bisect_right(proper, value, 0, count) - 1
        return i >= 0 and (represents(i, value - proper[i]) or represents(i, value))

    assert represents(len(proper), excess), (primes, p, q, power)
    stats["explicit"] += 1


def check_tail(m, sigma, primes, stats):
    d = 2 * m - sigma
    left = max(primes[-1] + 2 if primes else 3, sigma // d + 1)
    right = 2 * sigma // d
    if left > right:
        return
    q_bound = sigma * (left + 1) // (d * left - sigma) + 1
    if m * right * sigma * (right + 1) * q_bound <= FANG_BOUND:
        return

    cert = interval_certificate(primes)
    s = sigma - m

    def covers(a, b):
        if cert is None or gcd(2 * m, sigma) % 6:
            return False
        lower, bound = cert
        width = s - 2 * lower + 1
        ordinary = bound * b <= width and m <= width + a * s
        improved = b <= width and m <= width + a and bound * b <= width + m
        if not (ordinary or improved):
            return False
        min_deficiency = d * a - sigma
        min_sum = s * a + sigma
        z = sigma * (a + 1)
        return (bound * (z + min_deficiency) <= min_deficiency * (min_sum - 2 * lower + 1)
                and all(m * p <= 3 * (s * p + sigma) - 2 * lower + 1 for p in (a, b)))

    pending = [(left, right)]
    while pending:
        a, b = pending.pop()
        if covers(a, b):
            stats["spans"] += 1
        elif b - a < 100:
            for p in range(a | 1, b + 1, 2):
                check_individual(m, sigma, primes, p, stats)
        else:
            mid = (a + b) // 2
            pending.extend([(a, mid), (mid + 1, b)])


def visit(m, sigma, primes, remaining, stats):
    if remaining == 2:
        stats["prefixes"] += 1
        check_tail(m, sigma, primes, stats)
        return
    p = primes[-1] + 2 if primes else 3
    while sigma * (p + 1)**(remaining - 1) * p > 2 * m * p**(remaining - 1) * (p - 1):
        if (2 * m - sigma) * p > sigma and odd_prime(p):
            visit(m * p, sigma * (p + 1), primes + (p,), remaining - 1, stats)
        p += 2


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    counts = Counter()
    for k in range(2, 9):
        visit(1, 1, (), k, counts)
    print(dict(counts))
