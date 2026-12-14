"""Verify the polynomial remainder checks for affine degrees three through five."""
from collections import Counter
from itertools import combinations, product
from math import prod

from flint import fmpq_mpoly_ctx, fmpq_poly

X = fmpq_poly([0, 1])
OFFSETS = (-14, -2, 2, 4, 8, 20)


def certify_cubic_irreducibility(h, S, C, T):
    """Exclude a rational-function root for every nonzero rational parameter."""
    context = fmpq_mpoly_ctx.get(('x', 'j'))
    x, j = context.gens()

    def lift(poly):
        return sum(coefficient * x**degree for degree, coefficient in enumerate(poly))

    coefficient_2 = 2*j*lift(S - h)
    coefficient_1 = 2*j*lift(S) - 3*lift(T) - x*lift(T - C)
    coefficient_0 = 2*j*lift(S) - 6*lift(C*S) - j - x*lift(C)

    def cleared_cubic(numerator, denominator):
        return (
            6*numerator**3
            + coefficient_2*numerator**2*denominator
            + coefficient_1*numerator*denominator**2
            + coefficient_0*denominator**3
        )

    # The only possible root is quadratic with leading coefficient -j.
    numerator, denominator = -j*x**2, context.constant(1)
    for degree in (1, 0):
        coefficient = sum(
            value * j**power
            for (x_degree, power), value in cleared_cubic(numerator, denominator).terms()
            if x_degree == degree + 4
        )
        # At these degrees the change per added root coefficient is 6*j**2.
        numerator, denominator = (
            6*j**2*denominator**2*numerator - coefficient*x**degree,
            6*j**2*denominator**3,
        )

    residual = cleared_cubic(numerator, denominator)
    assert residual.degrees()[0] <= 3
    coefficients = {}
    for (degree, power), value in residual.terms():
        coefficients.setdefault(degree, fmpq_poly())[power] = value
    common = fmpq_poly()
    for coefficient in coefficients.values():
        common = common.gcd(coefficient)
    assert common == X**9


def certify():
    counts = Counter()
    for offsets in combinations(OFFSETS, 3):
        for exponents in product(range(1, 4), repeat=3):
            degree = sum(exponents)
            if degree > 5:
                continue
            powers = [X + offset for offset in offsets]
            h = prod(p**a for p, a in zip(powers, exponents))
            S = prod(sum(p**k for k in range(a + 1)) for p, a in zip(powers, exponents))
            gcd, inverse, _ = S.xgcd(h)
            assert gcd == 1
            R = inverse % h
            T, remainder = divmod(S * R - 1, h)
            assert not remainder
            lead = R[degree - 1]
            assert lead

            if degree == 3:
                C2, D2 = R, fmpq_poly([1])
                C3, D3 = h, fmpq_poly()
                assert lead > 0
                certify_cubic_irreducibility(h, S, C2, T)
                counts['degree-three irreducibility checks'] += 1
            elif degree == 4:
                shifted = X * R % h
                ratio = shifted[degree - 1] / lead
                C2, D2 = shifted - ratio * R, X - ratio
                C3, D3 = R, fmpq_poly([1])
            else:
                remainders = [X**i * S % h for i in range(4)]
                a0, a1, a2, a3 = [poly[degree - 1] for poly in remainders]
                b0, b1, b2, b3 = [poly[degree - 2] for poly in remainders]
                det = a0 * b1 - a1 * b0
                assert det
                C2 = fmpq_poly([a1*b2-a2*b1, a2*b0-a0*b2, det])
                C3 = fmpq_poly([a1*b3-a3*b1, a3*b0-a0*b3, 0, det])
                D2, D3 = C2 * S % h, C3 * S % h

                # The far-prime congruence when (eR-Y)/h is eventually 2*lead.
                F = 2 * lead * (2*S - 1) - 2 * (X + 3) * T
                assert C2.gcd(F) == 1, (offsets, exponents)
                counts['degree-five coprime checks'] += 1

            assert C2.degree() == 2 and C3.degree() == 3
            assert C2 * S % h == D2 and C3 * S % h == D3
            assert max(D2.degree(), D3.degree()) <= degree - 3
            relation, remainder = divmod(D2*C3 - D3*C2, h)
            assert not remainder and relation.degree() == 0, (offsets, exponents)
            counts[f'degree {degree}'] += 1

    assert counts == {'degree 3': 20, 'degree-three irreducibility checks': 20,
                      'degree 4': 60, 'degree 5': 120,
                      'degree-five coprime checks': 120}
    print(dict(counts))


if __name__ == '__main__':
    certify()
