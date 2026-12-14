"""Finite digit and width checks for two-prime restoration above the deficient-perfect anchor."""

from fractions import Fraction


DIAGONAL = (0, 0, 1, 0, 1, 1, 3, 3, 4, 1, 3, 4, 4, 4, 7)


def verify():
    holes = {2, 5, 6}
    assert DIAGONAL[0] == 0 and DIAGONAL[-1] == 7
    for t, z in enumerate(DIAGONAL):
        assert 0 <= z <= t and z not in holes and t - z not in holes
    assert all(abs(v - u) <= 3 for u, v in zip(DIAGONAL, DIAGONAL[1:]))

    b = 9018009
    min_ratio = Fraction(33, 50)
    max_ratio = Fraction(7777, 10000)
    assert Fraction(2, 3) * b - 277 >= min_ratio * b
    assert (Fraction(7, 9) - max_ratio) * b >= Fraction(4160, 9)
    assert 4 * min_ratio - 3 * max_ratio > 0
    assert 3 * max_ratio - 2 + Fraction(819, b) < Fraction(1, 3)
    assert b >= 1300 and Fraction(819, b) <= Fraction(1, 100)
    assert max_ratio / min_ratio < Fraction(5, 4)
    assert 3 * max_ratio / min_ratio < Fraction(98, 100) * b
    assert 2 * min_ratio * Fraction(99, 100) > max_ratio
    assert (2 * min_ratio * Fraction(199, 100) - 3 * max_ratio**2) * b**2 > 13
    assert 1 / min_ratio + 317 / max_ratio < Fraction(819, 2)
    assert Fraction(24 * 318, 7) < 2 * 819
    print("15 diagonal choices and all numerical aperture bounds verified")


if __name__ == "__main__":
    verify()
