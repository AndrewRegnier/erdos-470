"""Exact moment, bounded-shift and affine-line certificates for five center primes."""
from collections import Counter
from itertools import combinations, product
from math import comb

from flint import fmpq_poly

OFFSETS = (-14, -2, 2, 4, 8, 20)
X = fmpq_poly([0, 1])


def index_coefficients(offsets, exponents, degree):
    """Coefficients at 1/x through the requested degree for S/h."""
    index = [1] + [0]*degree
    for c, a in zip(offsets, exponents):
        local = [1] + [
            sum((-c)**(r-j)*comb(r-1, j-1) for j in range(1, min(a, r) + 1))
            for r in range(1, degree + 1)
        ]
        index = [
            sum(index[j]*local[r-j] for j in range(r + 1))
            for r in range(degree + 1)
        ]
    return index


def certify():
    counts = Counter()
    min_delta = min_moment = min_affine_coefficient = None
    for offsets in combinations(OFFSETS, 5):
        for exponents in product(range(1, 6), repeat=5):
            if exponents == (1,)*5:
                continue
            _, a, B, C, F, G = index_coefficients(offsets, exponents, 5)
            assert a == 5
            delta = a*C - B**2
            moment = a*C*G - a*F**2 - B**2*G + 2*B*C*F - C**3
            assert delta > 0 and moment > 0
            min_delta = delta if min_delta is None else min(delta, min_delta)
            min_moment = moment if min_moment is None else min(moment, min_moment)

            # X denotes the integer shift x - 5m/3 in this check.
            d = 25 + 5*X - B
            f = 5*X**2 + 25*X + 5*B - C
            g = 5*X**3 + 25*X**2 + 5*B*X + 5*C - F
            j = 5*X**4 + 25*X**3 + 5*B*X**2 + 5*C*X + 5*F - G
            remainder = -f**3 + 2*d*f*g - d**2*j
            assert remainder
            assert all(root.denominator != 1 or d(root) <= 0 for root, _ in remainder.roots())
            counts['moment and bounded-shift profiles'] += 1

        for exponents in product(range(1, 4), repeat=5):
            _, _, B, C = index_coefficients(offsets, exponents, 3)
            for far in (1, 2, 3):
                # X denotes the inverse far slope 1/rho in this check.
                a = 5 + X
                h2, h3 = int(far >= 2), int(far >= 3)
                b0 = B + 5*X + h2*X**2
                c0 = C + B*X + 5*h2*X**2 + h3*X**3
                bound = 20*(a*c0 - b0**2) - X*(-2*b0 + a*(5 + 2*h2*X))**2
                degree = bound.degree()
                transformed = [
                    sum(bound[i]*comb(degree-i, k-i) for i in range(k+1))
                    for k in range(degree+1)
                ]
                minimum = min(transformed)
                assert minimum > 0
                min_affine_coefficient = (
                    minimum if min_affine_coefficient is None else min(minimum, min_affine_coefficient)
                )
                counts['affine-line profiles'] += 1

    assert counts == {'moment and bounded-shift profiles': 18_744, 'affine-line profiles': 4374}
    assert (min_delta, min_moment, min_affine_coefficient) == (1205, 8_908_724, 24_100)
    print(dict(counts), 'minimum coefficients', min_delta, min_moment, min_affine_coefficient)


if __name__ == '__main__':
    certify()
