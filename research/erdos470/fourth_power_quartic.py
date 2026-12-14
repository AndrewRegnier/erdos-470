"""Certified numerical checks for fourth_power_quartic.md (Python and python-flint)."""

from fractions import Fraction
from math import isqrt

from flint import acb, arb, ctx, fmpz_poly


GENERATOR = (Fraction(-3, 4), Fraction(57, 8))


def add(left, right):
    """Add on the model y² = z³ − z² − 25z + 33, with None at infinity."""
    if left is None:
        return right
    if right is None:
        return left
    z, y = left
    other_z, other_y = right
    if z != other_z:
        slope = (other_y - y) / (other_z - z)
    elif y != other_y or y == 0:
        return None
    else:
        slope = (3 * z**2 - 2 * z - 25) / (2 * y)
    result_z = slope**2 + 1 - z - other_z
    return result_z, slope * (z - result_z) - y


def verify_height_bounds():
    z, y = GENERATOR
    assert y**2 == z**3 - z**2 - 25 * z + 33
    two = add(GENERATOR, GENERATOR)
    assert two == (Fraction(251761, 51984), Fraction(17023393, 11852352))
    four = add(two, two)
    eight_z, _ = add(four, four)
    assert abs(eight_z.numerator) >= 2**291

    log_two = arb(2).log()
    assert (291 - arb(128) / 3) * log_two / 128 > 1
    assert (2 + arb(128) / 6) * log_two < 17

    # Bound David's canonical height on the plane cubic at 2G and P_0.
    for z_height_bound in (arb(251761).log(), arb(13).log()):
        assert 3 * (z_height_bound / 2 + arb(1072).log() / 6) < 100
    assert arb(1755904).log() < 15
    assert arb(2736).log() < 15


def normalized_logs():
    roots = fmpz_poly([664, -684, 0, 27]).complex_roots()
    assert len(roots) == 3
    assert all(root.imag.contains(0) and multiplicity == 1 for root, multiplicity in roots)
    e3, e2, e1 = sorted(root.real for root, _ in roots)
    assert 5 > e1 > e2 > e3
    gap = e1 - e3
    parameter = (e2 - e3) / gap
    complete = acb(parameter).elliptic_k().real
    complementary = acb(1 - parameter).elliptic_k().real
    period = 4 * complete / gap.sqrt()
    assert period > arb(1) / 10
    assert 3 * arb.pi() * complete / (2 * complementary) < 100

    def normalized_log(x):
        assert x > e1
        t = (gap / (x - e3)).sqrt()
        incomplete = t * acb.elliptic_rf(1 - t**2, 1 - parameter * t**2, 1).real
        result = incomplete / (2 * complete)
        assert 0 < result < arb(1) / 2
        return result

    alpha = normalized_log(arb(234433) / 51984)
    beta = 2 * normalized_log(arb(20) / 3 + 4 * arb(2).sqrt())
    return alpha, beta


def verify_reduction(alpha, beta, bound, new_bound):
    """Find a convergent and certify exclusion of new_bound <= |m| <= bound."""
    prior_numerator, numerator = 0, 1
    prior_denominator, denominator = 1, 0
    remainder = alpha
    for _ in range(1000):
        digit = int(remainder.floor().unique_fmpz())
        prior_numerator, numerator = numerator, prior_numerator + digit * numerator
        prior_denominator, denominator = denominator, prior_denominator + digit * denominator
        if denominator > 100 * bound:
            rounded_beta = int((denominator * beta + arb(1) / 2).floor().unique_fmpz())
            beta_distance = abs(denominator * beta - rounded_beta)
            error = bound * abs(denominator * alpha - numerator)
            lower_bound = beta_distance - error
            upper_bound = arb(denominator) * 20 * arb(17 - new_bound**2).exp()
            if lower_bound > arb(1) / 100 and upper_bound < arb(1) / 100:
                print(f"Verified |m| < {new_bound}.")
                return
        remainder = 1 / (remainder - digit)
    raise AssertionError("No convergent certified the reduction")


def verify_remaining_points():
    point = None
    for _ in range(1, 6):
        point = add(point, GENERATOR)
        z, y = point
        x = z - 7
        for ordinate in (y, -y):
            u = (4 * ordinate + 14 * x + 80) / (x**2 - 32)
            assert u.denominator != 1 or abs(u) < 20

    solutions = []
    for u in range(-19, 20):
        value = 2 * u**4 + 10 * u**3 + 20 * u**2 + 14 * u + 4
        if value >= 0:
            v = isqrt(value)
            if v % 2 == 0 and v**2 == value:
                solutions.append((u + 1, v // 2))
    assert solutions == [(1, 1)]
    print("Only (p, x) = (1, ±1).")


def main():
    ctx.prec = 2048
    verify_height_bounds()
    alpha, beta = normalized_logs()
    verify_reduction(alpha, beta, 10**200, 24)
    verify_reduction(alpha, beta, 24, 6)
    verify_remaining_points()


if __name__ == "__main__":
    main()
