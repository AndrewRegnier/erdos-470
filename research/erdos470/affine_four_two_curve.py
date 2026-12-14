"""Check the two exceptional quartic factor obstructions for N=4 and b=2."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import lcm

from affine_squarefree_effective import ALL_OFFSETS, at_x, difference, multiply


def solve_linear(rows):
    matrix = [list(map(Fraction, row)) for row in rows]
    size = len(matrix)
    for i in range(size):
        pivot = next(j for j in range(i, size) if matrix[j][i])
        matrix[i], matrix[pivot] = matrix[pivot], matrix[i]
        divisor = matrix[i][i]
        matrix[i] = [value / divisor for value in matrix[i]]
        for j in range(size):
            if i == j:
                continue
            factor = matrix[j][i]
            matrix[j] = [
                value - factor * base for value, base in zip(matrix[j], matrix[i])
            ]
    return [row[-1] for row in matrix]


def monic_quotient(numerator, denominator):
    assert denominator[-1] == 1
    remainder = numerator.copy()
    quotient = [0] * (len(remainder) - len(denominator) + 1)
    for i in reversed(range(len(quotient))):
        coefficient = remainder[i + len(denominator) - 1]
        quotient[i] = coefficient
        for j, value in enumerate(denominator):
            remainder[i + j] -= coefficient * value
    assert not any(remainder)
    return quotient


def profile_polynomials(offsets, doubled):
    h = [1]
    sigma = [1]
    for i, c in enumerate(offsets):
        if i == doubled:
            h = multiply(h, [c * c, 2 * c, 1])
            sigma = multiply(sigma, [c * c + c + 1, 2 * c + 1, 1])
        else:
            h = multiply(h, [c, 1])
            sigma = multiply(sigma, [c + 1, 1])

    roots = [-c for c in offsets]
    rows = [
        [1, z, z**2, z**3, Fraction(1, at_x(sigma, z))]
        for z in roots
    ]
    z = roots[doubled]
    derivative = [i * value for i, value in enumerate(sigma) if i]
    rows.append([0, 1, 2 * z, 3 * z**2,
                 Fraction(-at_x(derivative, z), at_x(sigma, z)**2)])
    inverse = solve_linear(rows)
    k = lcm(*(value.denominator for value in inverse))
    r = [int(k * value) for value in inverse]
    t = monic_quotient(difference(multiply(sigma, r), [k]), h)
    return h, sigma, k, r, t


def verify():
    counts = Counter()
    for offsets in combinations(ALL_OFFSETS, 3):
        for doubled in range(3):
            h, sigma, k, r, t = profile_polynomials(offsets, doubled)
            a = r[3]
            assert a != 0 and t[3] == a
            if a > 0:
                # For j=-a the low factor could only be q^2+u(q+1).
                b = difference(multiply([3, 1], t), [a * c for c in sigma])
                assert b[4] == 0
                u = Fraction(b[3], 3 * a)
                assert 12 * k * u * (u - 1) != -a, (offsets, doubled)
                counts["positive leading inverse coefficient"] += 1
            else:
                # For j=-2a the only possible linear complement is q+1,
                # which would make C(x) constant.
                w = difference(sigma, h)
                c = difference(
                    difference(multiply([3, 1], t), multiply([0, 1], r)),
                    [2 * a * value for value in w],
                )
                assert c[4] == c[3] == 0 and c[2] != 0, (offsets, doubled)
                counts["negative leading inverse coefficient"] += 1
    assert counts == Counter({
        "positive leading inverse coefficient": 5,
        "negative leading inverse coefficient": 55,
    })
    print(dict(counts), "exceptional factors 0")


if __name__ == "__main__":
    verify()
