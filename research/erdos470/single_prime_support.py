"""Check prime-power odd parts for sigma(n) = 2(n+1). Requires python-flint."""
from fractions import Fraction
from functools import lru_cache
from math import prod

from flint import fmpz


@lru_cache(maxsize=200_000)
def prime(n):
    return bool(fmpz(n).is_prime())


def odd_exponents_bound(q, cutoff=5000):
    successors = set()
    for i in range(1, cutoff.bit_length()):
        v = 2 ** i
        while v <= cutoff:
            successors.add(v)
            v *= q
    primes = [v - 1 for v in successors if v > 2 and v != q + 1 and prime(v - 1)]
    tail = Fraction(q, q - 1) - sum(Fraction(1, v) for v in successors)
    index = prod(Fraction(p + 1, p) for p in primes) / (1 - tail)
    for p in primes:
        if (p + 1) & p:
            continue
        odd_part = (p * p + 1) // 2
        while odd_part % q == 0:
            odd_part //= q
        if odd_part == 1:
            index *= Fraction(p * p + 1, p * p)
    return index / (1 - Fraction(4, (cutoff - 1) ** 2))


def fixed_prime_bound(q):
    lengths = [int(l) for l, _ in fmpz(q - 1).factor() if l != 2]
    cutoff = max(500, 80 * sum(lengths))
    index = odd_exponents_bound(q)
    for p in range(3, cutoff, 2):
        if p == q or not prime(p):
            continue
        for length in lengths:
            if p % q == 1 or pow(p, length, q) != 1:
                continue
            q_power = q
            while pow(p, length, q_power * q) == 1:
                q_power *= q
            if q_power.bit_length() < length - 1:
                continue
            if q_power * (p - 1) == p ** length - 1:
                index *= Fraction(q_power, p ** (length - 1))
                if p + 1 <= 5000 and (p + 1) & p == 0:
                    index /= Fraction(p + 1, p)
    return index / (1 - Fraction(2 * sum(lengths), cutoff))


def primitive_base(value):
    """Remove perfect powers so that two powers of a prime share a key."""
    while value.is_perfect_power():
        for exponent in range(2, value.bit_length() + 1):
            if prime(exponent):
                root = value.root(exponent)
                if root ** exponent == value:
                    value = root
                    break
        else:
            raise AssertionError('perfect power with no prime exponent')
    return int(value)


def smooth_predecessor_bound():
    lengths = [l for l in range(3, 98, 2) if prime(l)]
    cutoff = 512 * sum(lengths)
    primes = [p for p in range(3, cutoff, 2) if prime(p)]
    seen = {}
    for length in lengths:
        for p in primes:
            value = (fmpz(p) ** length - 1) // (p - 1)
            base = primitive_base(value)
            if base > 1000:
                # A hash collision would make the test stricter.
                key = hash(base)
                assert seen.setdefault(key, p) == p
    mersenne = Fraction(8192, 8191) * prod(Fraction(p + 1, p) for p in (3, 7, 31, 127, 8191))
    cubic = 1 / (1 - Fraction(32, 31) ** 2 * Fraction(4, 3 * 4 ** 5))
    return mersenne * Fraction(999, 998) * cubic * Fraction(5, 4) * Fraction(256, 255)


if __name__ == '__main__':
    worst = (Fraction(0), 0)
    for q in range(3, 10_000, 2):
        if prime(q):
            bound = fixed_prime_bound(q)
            assert bound < 2, q
            worst = max(worst, (bound, q))
    print('Fixed primes: maximum bound', float(worst[0]), 'at', worst[1])
    bound = smooth_predecessor_bound()
    assert bound < 2
    print('97-smooth predecessors: bound', float(bound))
