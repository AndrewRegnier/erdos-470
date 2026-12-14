"""Certify a finite cutoff for the three-center, q=e-17 tail equation."""
from itertools import combinations, product
from math import comb, isqrt

from flint import fmpq, fmpq_poly

OFFSETS = (-14, -2, 2, 4, 8, 20)
Z = fmpq_poly([0, 1])
H = 1 + Z
P = 3 * Z**2 + Z - 3
H_INVERSE = 3 * Z - 2
ERROR = 125_000
MIN_X = 1000
GAP = fmpq(1, 2500)


def local_coefficients(offset, exponent):
    """First five coefficients of the index at a baseline of 1/y."""
    return [1] + [
        sum(
            (-offset)**(degree - power) * comb(degree - 1, power - 1)
            for power in range(1, min(degree, exponent) + 1)
        )
        for degree in range(1, 5)
    ]


def numerator_coefficients(offsets, exponents):
    """Return the numerators of G_1, G_2, and the index part of G_3."""
    near = [1, 0, 0, 0, 0]
    for offset, exponent in zip(offsets, exponents[:3]):
        local = local_coefficients(offset, exponent)
        near = [
            sum(near[i] * local[degree - i] for i in range(degree + 1))
            for degree in range(5)
        ]
    far = local_coefficients(-17, exponents[3])
    powers = [H**i for i in range(5)]
    index = [
        sum(near[i] * far[degree - i] * powers[i] for i in range(degree + 1))
        for degree in range(5)
    ]
    return [Z * index[i + 1] - 3 * H * index[i] for i in (1, 2, 3)]


def linear_bounds(poly, root_bounds):
    values = [poly[0] + poly[1] * root for root in root_bounds]
    return min(values), max(values)


def norm(poly):
    return sum(abs(coefficient) for coefficient in poly)


def verify_error_bound():
    y = fmpq(1, MIN_X)
    majorant = (1 + y / (1 - 21 * y))**4
    assert majorant - (1 + 4*y + 90*y**2 + 2020*y**3) <= 50_000*y**4
    assert fmpq(3, 2) / fmpq(98, 100)**4 < 2
    # Multiplication by 1-3y/z uses the nonconstant index terms of degree >=3.
    assert 2 * (50_000 + 6 * (2020 + 50_000*y) + 2) <= ERROR


def certify():
    verify_error_bound()
    assert (H_INVERSE * H) % P == 1
    assert (6 * Z + 1)**2 % P == 37
    scale = 10**32
    sqrt_floor = isqrt(37 * scale**2)
    root_bounds = (fmpq(sqrt_floor - scale, 6 * scale),
                   fmpq(sqrt_floor + 1 - scale, 6 * scale))
    assert fmpq(1, 2) < root_bounds[0] < root_bounds[1] < 1

    checked_limits = 0
    checked_expansions = 0
    min_gap = None
    max_first_order = 0
    max_error_constant = 0
    y_max = fmpq(1, MIN_X)
    for offsets in combinations(OFFSETS, 3):
        for exponents in product(range(1, 5), repeat=4):
            n1, n2, n3 = numerator_coefficients(offsets, exponents)
            linear = (n1 * H_INVERSE) % P
            quotient, remainder = divmod(n1 - linear * H, P)
            assert not remainder

            q_at_root = (quotient * H_INVERSE) % P
            g2_at_root = (n2 * H_INVERSE**2) % P
            limit = (linear * q_at_root - g2_at_root) % P
            if 4 not in exponents:
                assert limit.degree() == 1
                low, high = linear_bounds(limit, root_bounds)
                den = linear.denom()
                left = int((low * den).floor())
                assert int((high * den).floor()) == left
                distance = min(low - fmpq(left, den), fmpq(left + 1, den) - high)
                assert distance > GAP
                min_gap = distance if min_gap is None else min(min_gap, distance)
                checked_limits += 1

                g1_bound, g2_bound = norm(n1), norm(n2)
                q_bound = norm(quotient)
                derivative_bound = (
                    norm(linear.derivative()) * q_bound
                    + norm(linear) * (norm(quotient.derivative()) + q_bound)
                    + norm(n2.derivative()) + 2 * g2_bound
                )
                slope_bound = g1_bound + g2_bound*y_max + ERROR*y_max**2
                error_constant = (
                    slope_bound*q_bound**2 + g2_bound*q_bound
                    + ERROR * (1 + q_bound*y_max)
                    + derivative_bound*slope_bound/4
                )
                max_error_constant = max(max_error_constant, error_constant)

            mu = (-linear * (6 * Z + 1) / 37) % P
            q_prime = quotient.derivative() * H_INVERSE - quotient * H_INVERSE**2
            g2_prime = n2.derivative() * H_INVERSE**2 - 2*n2 * H_INVERSE**3
            g3_at_root = n3 * H_INVERSE**3
            if exponents == (1, 1, 1, 1):
                g3_at_root -= H / 2
            first_order = (
                mu * (linear.derivative() * q_at_root + linear * q_prime - g2_prime)
                + g2_at_root*q_at_root - linear*q_at_root**2 - g3_at_root
            ) % P
            low, high = linear_bounds(first_order, root_bounds)
            max_first_order = max(max_first_order, abs(low), abs(high))
            checked_expansions += 1

    assert checked_limits == 1620
    assert checked_expansions == 5120
    assert max_first_order < 16_644
    cutoff = int((max_error_constant / GAP).ceil())
    assert MIN_X <= cutoff < 10**16
    print(f"Verified {checked_limits} limits and {checked_expansions} first-order terms.")
    print(f"Lattice distance > 1/2500 (computed lower bound {float(min_gap):.15g}).")
    print(f"First-order coefficient magnitude < 16644 (computed upper bound {float(max_first_order):.15g}).")
    print(f"Error constant <= {max_error_constant}.")
    print(f"Excluded x >= {cutoff}.")


if __name__ == "__main__":
    certify()
