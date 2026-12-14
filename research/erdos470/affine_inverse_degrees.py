"""Exact lower bounds on rational polynomial degrees, by good reduction."""
from collections import Counter
from itertools import combinations, product
from flint import nmod_poly

OFFSETS = (-14, -2, 2, 4, 8, 20)
MODULUS = 1_000_000_007


def verify():
    x = nmod_poly([0, 1], MODULUS)
    rows = {}
    for offset in OFFSETS:
        p = x + offset
        h = s = x**0
        for a in range(1, 35):
            h = h*p
            s = s+h
            rows[offset, a] = h, s
    counts = Counter()
    for offsets in combinations(OFFSETS, 3):
        for exponents in product(range(1, 35), repeat=3):
            # The generic bounded-I argument below is needed for b=N.
            # Then the far prime power is largest. The eventual three near
            # exponent bounds, sorted by power size, imply these sorted caps.
            if any(a > cap for a, cap in zip(sorted(exponents), (5, 9, 17))):
                continue
            n = sum(exponents)
            if n < 5:
                continue
            h = s = x**0
            for c, a in zip(offsets, exponents):
                hp, sp = rows[c, a]
                h *= hp
                s *= sp
            g, inverse, _ = s.xgcd(h)
            assert g == 1 and inverse.degree() == n-1, (offsets, exponents, g, inverse.degree())
            remainder = h % inverse
            assert remainder.degree() >= 3, (offsets, exponents, remainder)
            counts[n] += 1
    print('certified profiles', sum(counts.values()), 'near degrees', sorted(counts))


if __name__ == '__main__':
    verify()
