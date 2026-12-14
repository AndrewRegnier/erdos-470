"""Remove the coprimality hypothesis for the single-prime bounds, except at 3."""
from fractions import Fraction
from math import prod

from single_prime_support import fixed_prime_bound, prime


def check_31():
    # 31 is three modulo four, so it cannot divide the odd part of p²+1.
    # All odd exponents are one. The only even-exponent lengths are 3 and 5.
    q = 31
    cutoff = 1_000_000
    successors = set()
    for i in range(1, cutoff.bit_length()):
        v = 2 ** i
        while v <= cutoff:
            successors.add(v)
            v *= q
    index = prod(Fraction(v, v - 1) for v in successors if prime(v - 1))
    tail = Fraction(q, q - 1) - sum(Fraction(1, v) for v in successors)
    index /= 1 - tail
    even_powers = []
    for length in (3, 5):
        for residue in range(2, q):
            if pow(residue, length, q) != 1:
                continue
            for p in range(residue, cutoff, q):
                if not prime(p) or p == 2:
                    continue
                value = (p ** length - 1) // (p - 1)
                while value % q == 0:
                    value //= q
                if value == 1:
                    even_powers.append((p, length - 1))
    assert even_powers == [(5, 2)]
    index *= Fraction(31, 25) / (1 - Fraction(16, cutoff))
    assert index / min(Fraction(31, 25), Fraction(992, 991)) < 2
    # All of these contributions are therefore individually compulsory.
    factors = (3, 25, 7, 31, 61, 127, 991)
    m = prod(factors)
    s = 4 * 31 * 8 * 32 * 62 * 128 * 992
    subset = (9439275, 215047, 217, 35, 3, 1)
    assert len(set(subset)) == len(subset) and all(m % d == 0 and 0 < d < m for d in subset)
    assert s - 2 * m == sum(subset)
    return index


if __name__ == '__main__':
    for q in (7, 127, 8191):
        assert fixed_prime_bound(q) * Fraction(q + 1, q) < 2
    print('Index bound before excluding a divisor at 31:', float(check_31()))
