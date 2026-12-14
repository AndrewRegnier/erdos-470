"""Check every surviving successor lcm from lucas_excess_two_sieve.cpp."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
import sys


def factor(n):
    factors = []
    for p in range(2, isqrt(n) + 1):
        if p * p > n:
            break
        exponent = 0
        while n % p == 0:
            exponent += 1
            n //= p
        if exponent:
            factors.append((p, exponent))
    if n > 1:
        factors.append((n, 1))
    return factors


def prime(n):
    return n >= 3 and n % 2 == 1 and all(n % d for d in range(3, isqrt(n) + 1, 2))


def prime_pool(modulus, factors):
    divisors = [1]
    for p, exponent in factors:
        divisors = [d * p**j for d in divisors for j in range(exponent + 1)]
    return tuple(sorted(d - 1 for d in divisors if gcd(d - 1, modulus) == 1 and prime(d - 1)))


def half_sigma_exponents(pool, bases):
    exponents = [0] * len(bases)
    for p in pool:
        successor = p + 1
        for i, q in enumerate(bases):
            while successor % q == 0:
                successor //= q
                exponents[i] += 1
        assert successor == 1
    assert bases[0] == 2 and exponents[0] >= 1
    exponents[0] -= 1
    return exponents


def test(modulus):
    factors = factor(modulus)
    pool = prime_pool(modulus, factors)
    full_number = prod(pool)
    full_sigma = prod(p + 1 for p in pool)
    if full_sigma <= 2 * full_number:
        return None

    mandatory = tuple(
        p for p in pool if full_sigma // (p + 1) <= 2 * (full_number // p)
    )
    congruence_modulus = prod(mandatory)
    bases = tuple(q for q, _ in factors)
    lower = half_sigma_exponents(mandatory, bases)
    upper = half_sigma_exponents(pool, bases)
    initial = prod(q**a for q, a in zip(bases, lower))
    lengths = tuple(hi - lo + 1 for lo, hi in zip(lower, upper))
    indices = range(len(bases))
    total = prod(lengths)

    def split_size(mask):
        left = prod(lengths[i] for i in indices if mask >> i & 1)
        return max(left, total // left), left

    mask = min(range(1 << len(bases)), key=split_size)
    left = tuple(i for i in indices if mask >> i & 1)
    right = tuple(i for i in indices if not (mask >> i & 1))
    powers = tuple(tuple(q**a for a in range(length)) for q, length in zip(bases, lengths))
    inverse_powers = tuple(
        tuple(pow(pow(q, -1, congruence_modulus), a, congruence_modulus) for a in range(length))
        for q, length in zip(bases, lengths)
    )

    lookup = defaultdict(list)
    for row in product(*(powers[i] for i in left)):
        value = prod(row)
        lookup[value % congruence_modulus].append(value)

    target = pow(initial, -1, congruence_modulus)
    matches = 0
    for row in product(*(range(lengths[i]) for i in right)):
        key = target * prod(inverse_powers[i][a] for i, a in zip(right, row)) % congruence_modulus
        if key not in lookup:
            continue
        value = prod(powers[i][a] for i, a in zip(right, row))
        for other in lookup[key]:
            matches += 1
            n = initial * value * other - 1
            remaining, sigma = n, 1
            for p in pool:
                if remaining % p == 0:
                    remaining //= p
                    sigma *= p + 1
            assert remaining != 1 or sigma != 2 * n + 2, (modulus, n)
    return matches


def check(path):
    # The sieve compares its upper bound with a certified lower bound on log(2).
    lower = 2 * sum(Fraction(1, 3 ** (2 * j + 1) * (2 * j + 1)) for j in range(12))
    assert lower > Fraction(693147180, 1000000000)
    counts = Counter()
    moduli = tuple(int(line) for line in Path(path).read_text().splitlines())
    assert len(moduli) == len(set(moduli)) == 634
    assert all(2 <= n <= 10**9 and n % 2 == 0 for n in moduli)
    for modulus in moduli:
        matches = test(modulus)
        if matches is None:
            counts['deficient pools'] += 1
        else:
            counts['exact searches'] += 1
            counts['congruence matches'] += matches
    assert counts['deficient pools'] == 33
    assert counts['exact searches'] == 601
    print(dict(counts))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    check(sys.argv[1])
