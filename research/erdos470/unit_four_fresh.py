"""Exhaust the squarefree unit multiples 11*p*q*r*t over four fresh primes."""

from bisect import bisect_right
from collections import Counter
from math import gcd, isqrt, prod

from flint import fmpz


SEED = 11
P_MIN = 389
P_MAX = 4 * 35 * SEED
Q_MAX = 3 * 35 * SEED * P_MIN // (P_MIN - 384)

REJECTIONS = {
    (271878145, 73917725728641025): (271878145, 5),
    (271878427, 261193648050451): (271878427, 5077),
    (271930951, 1400043223927): (1400043223927, 727),
    (286822525, 5218066645): (286822525, 5),
}


def small_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def factored_divisors(n):
    factors = [(int(p), a) for p, a in fmpz(n).factor()]
    assert all(a >= 1 and fmpz(p).is_prime() for p, a in factors)
    assert prod(p ** a for p, a in factors) == n
    divisors = [1]
    for p, a in factors:
        divisors = [d * p ** i for d in divisors for i in range(a + 1)]
    return divisors


def formal_width_tests(primes):
    # Only a prime row could use the coverage theorem. These numerical
    # comparisons also show that width pruning is unnecessary in the search.
    m, sigma = 105, 192
    widths = []
    for i, p in enumerate(primes):
        widths.append(30 if i == 0 else sigma - m - 35)
        m *= p
        sigma *= p + 1
    return widths


def verify():
    assert Q_MAX == 89859 and P_MAX == 1540
    assert not any(map(small_prime, (385, 386, 387, 388)))
    primes = [p for p in range(P_MIN, Q_MAX + 1, 2) if small_prime(p)]
    counts = Counter()
    rows = []
    solutions = []
    for p in primes[:bisect_right(primes, P_MAX)]:
        v = SEED * p
        C_v = 384 * (p + 1)
        D_v = 35 * v - C_v
        assert D_v == p - 384 > 0
        first = bisect_right(primes, max(p, C_v // D_v))
        last = bisect_right(primes, 3 * 35 * v // D_v)
        for q in primes[first:last]:
            counts['positive prefixes'] += 1
            C = C_v * (q + 1)
            D = D_v * q - C_v
            assert D > 0
            if gcd(C, D) != 1:
                continue
            counts['norms factored'] += 1
            norm = C * C + D * (C + 1)
            for f in factored_divisors(norm):
                if f * f >= norm:
                    continue
                r, remainder = divmod(C + f, D)
                if remainder or r <= q:
                    continue
                t, remainder = divmod(C + norm // f, D)
                if remainder:
                    continue
                assert r < t
                row = (SEED, p, q, r, t)
                u = prod(row)
                formal_sigma = prod(p + 1 for p in row)
                assert 35 * u - 32 * formal_sigma == 1
                prime_flags = tuple(bool(fmpz(x).is_prime()) for x in (r, t))
                if all(prime_flags):
                    solutions.append(u)
                rows.append((row, u, prime_flags))

    assert counts == {'positive prefixes': 40588, 'norms factored': 11716}
    assert len(rows) == 4 and not solutions
    assert {(r, t) for (_, p, q, r, t), _, _ in rows if (p, q) == (547, 1291)} == REJECTIONS.keys()
    for row, u, prime_flags in sorted(rows):
        r, t = row[-2:]
        composite, factor = REJECTIONS[(r, t)]
        assert 1 < factor < composite and composite % factor == 0
        widths = formal_width_tests(row)
        assert all(p <= width for p, width in zip(row, widths))
        print(row, 'formal u', u, 'tail primes', prime_flags, 'composite', composite,
              'divisor', factor, 'width bounds', widths)
    print(dict(counts), 'integer rows', len(rows), 'unit solutions', solutions)


if __name__ == '__main__':
    verify()
