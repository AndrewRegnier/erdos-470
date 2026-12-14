"""Consume a matching mode's rows from bounded_cofactors.cpp on stdin."""
from collections import Counter
from math import prod
import sys

from flint import fmpz

from six_distinct import palette
from two_prime_primitive import (
    FANG_BOUND, bounded_divisors, geometric_sum, prime, represented, scan,
)


def check_two(mode, row, stats):
    y, s, last = row
    exponent = 2 if mode == 'square' else 1
    m = y ** exponent
    factors = [(int(p), int(p) ** (a * exponent)) for p, a in fmpz(y).factor()]
    box = tuple((p, geometric_sum(p, power), power, False) for p, power in factors)
    assert prod(term for _, term, _, _ in box) == s
    lower = max(last + 2, s // (2 * m - s) + 1)
    if palette(lower, 2, box, m, s):
        stats['certified boxes'] += 1
    elif len(factors) < 5:
        stats['covered by six-prime result'] += 1
    else:
        scan(m, s, factors, stats, lower)


def check_powers(row, stats):
    y, A, B, last = row
    factors = [(int(p), int(p) ** a) for p, a in fmpz(y).factor()]
    assert A == prod(p for p, _ in factors) and B == prod(p - 1 for p, _ in factors)
    assert A != 2 * B
    limit = (2 * B - 1) // (2 * B - A) if A < 2 * B else None
    if limit is not None and limit <= last:
        return
    k = 2
    powers = [v * v for _, v in factors]
    while True:
        base = y ** k
        s = prod(geometric_sum(p, P) for (p, _), P in zip(factors, powers))
        deficiency = 2 * base - s
        if deficiency <= 0:
            break
        q = s // deficiency + 1
        stable = limit is not None and s > (limit - 1) * deficiency
        if q <= last or not prime(q):
            if stable:
                break
        elif s % deficiency:
            h = 2 * base - deficiency * q
            Q, b = q * q, 2
            while h * Q < s:
                Q, b = Q * q, b + 1
            n = base * Q
            full_sum = s * geometric_sum(q, Q)
            all_factors = [(p, P) for (p, _), P in zip(factors, powers)] + [(q, Q)]
            if full_sum > 2 * n and b % k == 0 and all(
                full_sum // geometric_sum(p, P) * geometric_sum(p, P // p) < 2 * (n // p)
                for p, P in all_factors
            ):
                stats['primitive', k] += 1
                if n > FANG_BOUND:
                    stats['large', k] += 1
                    e = full_sum - 2 * n
                    weights = bounded_divisors(all_factors, min(e, n - 1))
                    if not represented(weights, e):
                        raise AssertionError(('witness', n, y, k, q, b, e))
            if stable and h * q ** k >= s:
                break
        k += 1
        powers = [P * v for P, (_, v) in zip(powers, factors)]


if __name__ == '__main__':
    mode = sys.argv[1]
    assert mode in ('ordinary', 'square', 'powers')
    stats = Counter()
    for line in sys.stdin:
        row = tuple(map(int, line.split()))
        stats['input rows'] += 1
        if mode == 'powers':
            check_powers(row, stats)
        else:
            check_two(mode, row, stats)
    print(stats)
