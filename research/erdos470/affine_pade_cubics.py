"""Check the two polynomial remainders for every truncated near profile."""

from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, isqrt, prod


OFFSETS = (-14, -2, 2, 4, 8, 20)


def near_coefficients(offsets, exponents):
    coefficients = [1, 0, 0, 0, 0, 0]
    for c, a in zip(offsets, exponents):
        local = [1] + [sum(comb(k - 1, j - 1) * (-c) ** (k - j)
                           for j in range(1, min(a, k) + 1)) for k in range(1, 6)]
        coefficients = [sum(coefficients[i] * local[k - i] for i in range(k + 1))
                        for k in range(6)]
    return coefficients[1:]


def verify():
    regular = 0
    split = []
    for offsets in combinations(OFFSETS, 3):
        for exponents in product(range(1, 6), repeat=3):
            if sum(exponents) < 5:
                continue
            a, b, c, d, e = near_coefficients(offsets, exponents)
            leading = a * c - b * b
            linear = b * c - a * d
            constant = b * d - c * c
            assert leading != 0
            determinant = c * constant + d * linear + e * leading
            if determinant:
                regular += 1
                continue
            discriminant = linear * linear - 4 * leading * constant
            assert discriminant >= 0
            root = isqrt(discriminant)
            assert root * root == discriminant
            denom = 2 * leading
            assert (linear - root) % denom == (linear + root) % denom == 0
            shifts = tuple(sorted(((linear - root) // denom, (linear + root) // denom)))
            assert max(map(abs, shifts)) <= 20
            split.append((offsets, exponents, shifts))
    assert (regular, len(split)) == (2412, 8)
    print(regular, 'profiles with nonzero determinant and', len(split), 'split profiles')
    for row in split:
        print(*row)


def divisors(n):
    return {d for k in range(1, isqrt(n) + 1) if n % k == 0 for d in (k, n // k)}


def reducible_speed_parameters(delta):
    parameters = set()
    for a, b in product((-9, -3, -1, 1, 3, 9), divisors(3 * delta)):
        if gcd(a, b) != 1 or b + 3 * a == 0:
            continue
        j = Fraction(9 * b ** 3 - 3 * delta * a ** 3, a * b * (b + 3 * a))
        if j < 0 and j.denominator == 1:
            parameters.add(int(j))
    return parameters


def verify_comparable_squarefree():
    from flint import fmpq_mpoly_ctx, fmpq_poly

    ring = fmpq_mpoly_ctx.get(('x', 'q'), 'lex')
    x, q = ring.gens()
    cases = 0
    for offsets in combinations(OFFSETS, 3):
        h = prod(x + c for c in offsets)
        S = prod(x + c + 1 for c in offsets)
        a, b, c, _, _ = near_coefficients(offsets, (1, 1, 1))
        delta = a * c - b * b
        assert a == 3 and delta > 3
        C = 3 * x - b
        D = C * S - (C + 9) * h
        assert D.total_degree() == 1 and D[(1, 0)] == delta
        for j in reducible_speed_parameters(delta):
            speed = fmpq_poly([-9, j, 3 * j, 3 * delta])
            assert speed.gcd(speed.derivative()).degree() == 0
            curve = (6 * D * q ** 3 + 2 * j * (S - h) * q ** 2
                     + (2 * j * S - 3 * (C + 9) - 9 * x) * q
                     + 2 * j * S - 6 * C * S - j - x * C)
            _, factors = curve.factor()
            assert len(factors) == 1 and factors[0][1] == 1, (offsets, j, factors)
            cases += 1
    assert cases == 24
    print(cases, 'exceptional speed cubics squarefree and associated quartics irreducible')


if __name__ == '__main__':
    verify()
    verify_comparable_squarefree()
