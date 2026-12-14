"""Exclude covered deficiency-six cores on the far-exponent-two large-prime curves."""

from itertools import combinations, product
from math import gcd, prod

from flint import fmpq_poly as Poly

from affine_pade_cubics import OFFSETS, near_coefficients
from bounded_unit_cores import classify


X = Poly([0, 1])
MIN_CENTER = 1203
ROOT_CUTOFF = 130000
CUTOFF = ROOT_CUTOFF ** 3


def profile(offsets, exponents):
    h = prod((X + c) ** a for c, a in zip(offsets, exponents))
    S = prod(sum((X + c) ** j for j in range(a + 1)) for c, a in zip(offsets, exponents))
    a, b, c, d, _ = near_coefficients(offsets, exponents)
    coefficients = (b * d - c * c, b * c - a * d, a * c - b * b)
    assert coefficients[-1] > 0
    content = gcd(*coefficients)
    C = Poly([v // content for v in coefficients])
    T, D = divmod(C * S, h)
    assert D.degree() == sum(exponents) - 3
    return S, C, T, D


def positive_after(poly, threshold=MIN_CENTER):
    return poly(threshold) > 0 and all(c >= 0 for c in poly(X + threshold).coeffs())


def possible_residues(offsets, S, T, ell):
    return [(x, q) for x in range(ell) for q in range(1, ell)
            if all((x + c) % ell for c in offsets) and int(T(x)) % ell == 0
            and (-6 * int(S(x)) * (q * q + q + 1) - x) % ell == 0]


def verify():
    survivors = []
    for offsets in combinations(OFFSETS, 3):
        for exponents in product((1, 2), repeat=3):
            if sum(exponents) > 4:
                continue
            S, C, T, D = profile(offsets, exponents)
            assert positive_after(C) and positive_after(T - C)
            residues = [possible_residues(offsets, S, T, ell) for ell in (5, 7)]
            if all(residues):
                survivors.append((offsets, exponents, residues, S, C, T, D))
    assert len(survivors) == 1
    offsets, exponents, residues, S, C, T, D = survivors[0]
    assert offsets == (-2, 8, 20) and exponents == (1, 1, 1)
    assert residues == [[(3, 2)], [(0, q) for q in range(1, 7)]]
    denominator = int(C.leading_coefficient())
    assert denominator == 722
    C, T, D = (f / denominator for f in (C, T, D))
    A = 6 * D * C ** 2
    B = 3 * T + X * (T - C)
    F = 6 * S + X
    for poly in (B, F, A - 63 ** 3 * F - 63 ** 2 * B, 22 ** 3 * X * F - A):
        assert positive_after(poly)
    assert 0 < T[0] < 29 and 0 < T[1] < 21
    assert 0 < (T - C)[0] < 31 and T - C == 3 * X + (T - C)[0]
    assert ROOT_CUTOFF >= 31 and ROOT_CUTOFF ** 2 >= 261
    assert 530 * denominator < 3 * ROOT_CUTOFF

    cores, stats = classify(CUTOFF)
    assert cores == [1155, 815634435]
    for m in cores:
        numerator = m * C
        divisor = 3 * T - m * (T - C)
        polynomial = (6 * D * numerator ** 3 - B * numerator * divisor ** 2
                      - C * F * divisor ** 3)
        assert polynomial.degree() == 11 and not polynomial.roots()
    print('sole modular profile', offsets, exponents, 'center cutoff', CUTOFF)
    print('bounded cores', cores, dict(stats), 'rational roots 0')


if __name__ == '__main__':
    verify()
