"""Check odd squarefree prefixes with at most two odd numerator factors."""
from bisect import bisect_right
from collections import Counter
from functools import cache, lru_cache
from math import gcd, prod

from flint import fmpz

from one_odd_factor import odd_part
from omega_eight import certificate, covers_low, divisors


NUMERATOR_BITS = 113  # Established by two_odd_factors_prepass.py.


@lru_cache(maxsize=200_000)
def prime(n):
    return bool(fmpz(n).is_prime())


@cache
def mersenne_count(bits):
    """Count Mersenne prime exponents through bits + 1 by Lucas–Lehmer."""
    count = 1  # 2**2 - 1.
    for exponent in range(3, bits + 2, 2):
        if not prime(exponent):
            continue
        modulus = (1 << exponent) - 1
        residue = 4
        for _ in range(exponent - 2):
            residue = (residue * residue - 2) % modulus
        count += residue == 0
    return count


def no_new_odd_factor(roots, previous, cap):
    products = [1]
    for root in roots:
        products += [root * d for d in products if 2 * root * d - 1 <= cap]
    for product in products:
        even = 2 * product
        shift = max(0, (previous + 1).bit_length() - even.bit_length())
        even <<= shift
        while even - 1 <= cap:
            p = even - 1
            if p > previous and prime(p):
                yield p
            even *= 2


def new_factor_count(n, remaining):
    if n == 1:
        return 0
    if prime(n):
        return 1
    if remaining == 1:
        return 2
    factors = fmpz(n).factor()
    assert prod(p**a for p, a in factors) == n
    assert all(prime(p) for p, _ in factors)
    return sum(a for _, a in factors)


def represents(proper, target):
    proper = proper[:bisect_right(proper, target)]
    totals = [0]
    for d in proper:
        totals.append(totals[-1] + d)

    @cache
    def search(i, x):
        if x == 0:
            return True
        i = bisect_right(proper, x, hi=i)
        if x > totals[i]:
            return False
        return search(i - 1, x - proper[i - 1]) or search(i - 1, x)

    return search(len(proper), target)


def search(bits):
    stats = Counter()

    def visit(primes, m, sigma, used):
        stats['prefixes'] += 1
        if stats['prefixes'] % 10_000 == 0:
            print('Progress', dict(stats), flush=True)
        g = gcd(m, sigma)
        k = m // g
        h = odd_part(sigma // g)
        assert h.bit_length() <= bits, (primes, h)
        deficiency = 2 * m - sigma
        if deficiency <= 0:
            proper = divisors(primes)[:-1]
            assert sum(proper) == sigma - m
            assert represents(proper, -deficiency), (primes, -deficiency)
            stats['nondeficient'] += 1
            return

        roots = [p for p in primes if k % p == 0]
        previous = primes[-1] if primes else 2
        remaining = 2 - used
        numerator = (12 * len(roots) + 16 + 12 * remaining) * m
        cap = (numerator - 1) // (3 * deficiency) - 1
        stats['largest cap'] = max(stats['largest cap'], cap)
        if cap <= previous:
            stats['no next prime'] += 1
            return

        if len(primes) >= 4 and g >= 7:
            cert = certificate(divisors(primes)[:-1], 10_000)
            if cert:
                L, B, _ = cert
                S = sigma - m
                W = S - 2 * L + 1
                exponent_bits = bits if remaining else h.bit_length()
                omega_g = len(primes) - len(roots)
                factor = 2 * omega_g + 2 * mersenne_count(exponent_bits) + 7
                if W * g >= B * factor * m and m <= W + 3 * S and covers_low(m, sigma, cert):
                    stats['intervals'] += 1
                    return

        if remaining:
            stats['largest open range'] = max(stats['largest open range'], cap)
            for p in range(max(3, previous + 1) | 1, cap + 1, 2):
                if prime(p):
                    odd = odd_part(p + 1)
                    new = new_factor_count(odd // gcd(odd, k), remaining)
                    if new <= remaining:
                        visit(primes + (p,), m * p, sigma * (p + 1), used + new)
        else:
            for p in no_new_odd_factor(roots, previous, cap):
                visit(primes + (p,), m * p, sigma * (p + 1), used)

    visit((), 1, 1, 0)
    return stats


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    print('Numerator bits', NUMERATOR_BITS)
    print(dict(search(NUMERATOR_BITS)))
