"""Check simultaneous cancellation of the quadratic and cubic coefficients.

The two small primes have the form m+c, the two large primes 2m+c.
The exponent category is 1, 2, or at least 3. See balanced_four.md.
"""
from itertools import combinations, product
from math import gcd


def pair_coefficients(slope):
    shifts = [c for c in range(-30, 31) if (slope + c) % 2 and gcd(c, 105) == 1]
    for offsets in combinations(shifts, 2):
        for exponents in product(range(1, 4), repeat=2):
            w = [c - int(a >= 2) for c, a in zip(offsets, exponents)]
            yield (
                -sum(w) * (4 // slope**2),
                sum(t*t + t - int(a == 2) for t, a in zip(w, exponents)) * (8 // slope**3),
            )


if __name__ == "__main__":
    small = set(pair_coefficients(1))
    large = set(pair_coefficients(2))
    matches = [(s, t) for s, t in small if (23-s, 66-t) in large]
    print(len(small), len(large), 'coefficient pairs; simultaneous cancellations:', matches)
    assert not matches
