"""Exact certificates for the four-center affine finiteness proof."""
from collections import Counter
from itertools import combinations, product
from math import comb, prod

from flint import fmpq_poly

from affine_power_curve import curve, simple_branch_count
from five_center_remainder import OFFSETS, index_coefficients

X = fmpq_poly([0, 1])


def polynomials(offsets, exponents):
    h = prod((X+c)**a for c, a in zip(offsets, exponents))
    S = prod(sum((X+c)**i for i in range(a+1)) for c, a in zip(offsets, exponents))
    gcd, inverse, _ = S.xgcd(h)
    assert gcd == 1
    R = inverse % h
    T, remainder = divmod(S*R-1, h)
    assert not remainder
    return h, S, R, T


def certify():
    counts = Counter()
    min_delta = min_moment = min_affine = None
    branch_minima = {3: 100, 4: 100}
    for offsets in combinations(OFFSETS, 4):
        for exponents in product(range(1, 6), repeat=4):
            _, a, B, C, F, G = index_coefficients(offsets, exponents, 5)
            assert a == 4
            delta = a*C - B*B
            moment = delta*G - a*F*F + 2*B*C*F - C**3
            assert delta > 0 and moment > 0
            min_delta = delta if min_delta is None else min(min_delta, delta)
            min_moment = moment if min_moment is None else min(min_moment, moment)

            # Here X is the integral shift 3*x-4*m.
            t = X/3
            d = 16 + 4*t - B
            f = 4*t**2 + 16*t + 4*B - C
            g = 4*t**3 + 16*t**2 + 4*B*t + 4*C - F
            j = 4*t**4 + 16*t**3 + 4*B*t**2 + 4*C*t + 4*F - G
            remainder = -f**3 + 2*d*f*g - d**2*j
            assert remainder
            assert all(root.denominator != 1 or d(root) <= 0 for root, _ in remainder.roots())
            counts['moment and bounded-shift profiles'] += 1

        for exponents in product(range(1, 4), repeat=4):
            _, _, B, C = index_coefficients(offsets, exponents, 3)
            for far in (1, 2, 3):
                # Here X denotes the inverse far slope.
                a = 4 + X
                h2, h3 = int(far >= 2), int(far >= 3)
                b0 = B + 4*X + h2*X**2
                c0 = C + B*X + 4*h2*X**2 + h3*X**3
                bound = 16*(a*c0 - b0*b0) - X*(-2*b0 + a*(4 + 2*h2*X))**2
                degree = bound.degree()
                transformed = [
                    sum(bound[i]*comb(degree-i, k-i) for i in range(k+1))
                    for k in range(degree+1)
                ]
                smallest = min(transformed)
                assert smallest > 0
                min_affine = smallest if min_affine is None else min(min_affine, smallest)
                counts['affine-line profiles'] += 1

        for doubled in range(4):
            exponents = tuple(1 + (i == doubled) for i in range(4))
            _, S, R, T = polynomials(offsets, exponents)
            r = R[4]
            assert r
            _, a, B, C, F, _ = index_coefficients(offsets, exponents, 5)
            C2 = fmpq_poly([B*F-C*C, B*C-a*F, a*C-B*B])
            far_congruence = (7*r/4)*(2*S-1) - 2*(X+3)*T
            assert C2.gcd(far_congruence) == 1
            counts['degree-five coprime checks'] += 1

        _, S, R, T = polynomials(offsets, (1,)*4)
        r = R[3]
        assert r > 0
        low = (X+3)*T-r*S
        assert low.degree() <= 3
        u = low[3]/(3*r)
        assert 12*u*(u-1) != -r
        counts['squarefree quartic factor checks'] += 1

        a, b, c = curve(offsets, (1,)*4)
        assert a.degree() == 1 and b.degree() <= 2 and c.degree() == 6
        for degree in (3, 4):
            simple = simple_branch_count(a, b, c, degree)
            assert simple >= degree+1
            branch_minima[degree] = min(simple, branch_minima[degree])
            counts['squarefree ramification checks'] += 1

    assert counts == {
        'moment and bounded-shift profiles': 9375,
        'affine-line profiles': 3645,
        'degree-five coprime checks': 60,
        'squarefree quartic factor checks': 15,
        'squarefree ramification checks': 30,
    }
    assert (min_delta, min_moment, min_affine) == (136, 22_577, 2176)
    assert branch_minima == {3: 13, 4: 19}
    print(dict(counts))
    print('minimum coefficients', min_delta, min_moment, min_affine)
    print('minimum simple finite branch points', branch_minima)


if __name__ == '__main__':
    certify()
