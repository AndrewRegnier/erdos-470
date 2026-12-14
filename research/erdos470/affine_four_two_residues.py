"""Exclude three exact Bezout quotient values in every degree-four center profile."""
from collections import Counter
from itertools import combinations
from math import gcd

from affine_four_two_curve import ALL_OFFSETS, at_x, profile_polynomials


def possible(mod, offsets, polys, j):
    h, sigma, k, r, t = polys
    # m is a multiple of 105 and m = 3 mod 96 from sigma(m) = 2m-6.
    cores = [m for m in range(mod) if m % gcd(105, mod) == 0
             and (m - 3) % gcd(96, mod) == 0]
    units = [q for q in range(mod) if gcd(q, mod) == 1]
    for x in range(mod):
        if any(gcd(x + c, mod) != 1 for c in offsets):
            continue
        H, S, R, T = (at_x(poly, x) for poly in (h, sigma, r, t))
        for m in cores:
            if (x-m) % gcd(12, mod):
                continue
            e = m+x
            for q in units:
                Y = 2*(m-3)*(q*q+q+1)
                if ((Y*S-2*m*H*q*q-e) % mod == 0
                        and (k*Y-e*R-j*H) % mod == 0
                        and (2*k*m*q*q-e*T-j*S) % mod == 0):
                    return True
    return False


def verify():
    for multiple in (-2, -1, 0):
        excluded = Counter()
        for offsets in combinations(ALL_OFFSETS, 3):
            for doubled in range(3):
                polys = profile_polynomials(offsets, doubled)
                j = multiple * polys[3][-1]
                for mod in (3, 5, 7, 8):
                    if not possible(mod, offsets, polys, j):
                        excluded[mod] += 1
                        break
                else:
                    raise AssertionError((offsets, doubled, j))
        assert sum(excluded.values()) == 60
        print(multiple, dict(sorted(excluded.items())))


if __name__ == '__main__':
    verify()
