"""Polynomial sign certificates for four low-excess shifts at a failed width."""

from functools import reduce
from itertools import combinations
from math import comb

from anchor105_three_offsets import times_linear
from anchor105_three_powers import geom, mul, polyadd, power

OFFSETS = (-2, 2, 4, 8)
CUTOFF = 315


def polynomial_product(factors):
    return reduce(mul, factors, (1,))


def verify_positive(poly):
    translated = [sum(poly[k] * comb(k, i) * CUTOFF ** (k - i)
                      for k in range(i, len(poly))) for i in range(len(poly))]
    assert translated[0] > 0 and min(translated) >= 0, (poly, translated)


def verify_upper(shift, free):
    """The index with the indicated exponents saturated is below 1+4/(x+shift)."""
    numerator = polynomial_product((t, 1) if t in free else (t + 1, 1) for t in OFFSETS)
    denominator = polynomial_product((t - 1, 1) if t in free else (t, 1) for t in OFFSETS)
    verify_positive(polyadd(times_linear(denominator, shift + 4),
                            times_linear(numerator, shift), -1))


def verify_lower(shift, squared):
    """The chosen minimum index exceeds 1+4/(x+shift)+2/prod(x+t)."""
    numerator = polynomial_product(geom(t, 2 if t in squared else 1) for t in OFFSETS)
    extra = polynomial_product((t, 1) for t in squared)
    denominator = polynomial_product(power(t, 2 if t in squared else 1) for t in OFFSETS)
    difference = polyadd(times_linear(numerator, shift), times_linear(denominator, shift + 4), -1)
    verify_positive(polyadd(difference, mul((2,), times_linear(extra, shift)), -1))


def main():
    verify_lower(2, ())
    verify_upper(0, OFFSETS)
    for free in [(), *((t,) for t in OFFSETS)]:
        verify_upper(1, free)
    for squared in combinations(OFFSETS, 2):
        verify_lower(1, squared)
    print('Verified 13 polynomial signs for every integer x ≥ 315')


if __name__ == '__main__':
    main()
