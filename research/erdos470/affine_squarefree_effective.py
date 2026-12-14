"""Exact quadratic certificates for squarefree three-center affine gaps."""
from argparse import ArgumentParser
from fractions import Fraction
from itertools import combinations
from math import comb, gcd, lcm, prod

ALL_OFFSETS = (-14, -2, 2, 4, 8, 20)
INTRINSIC = (-2, 2, 4, 8)
MIN_CENTER = 1_203
CORE_RESIDUE = 1_155
CORE_MODULUS = 3_360
CENTER_MODULUS = 420


def cubic(roots):
    a, b, c = roots
    return [a * b * c, a * b + a * c + b * c, a + b + c, 1]


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, first in enumerate(left):
        for j, second in enumerate(right):
            result[i + j] += first * second
    return result


def difference(left, right):
    return [
        (left[i] if i < len(left) else 0) - (right[i] if i < len(right) else 0)
        for i in range(max(len(left), len(right)))
    ]


def at_x(poly, x):
    value = 0
    for coefficient in reversed(poly):
        value = value * x + coefficient
    return value


def positive_from(poly, lower):
    """Certify positivity by expansion in powers of x-lower."""
    return at_x(poly, lower) > 0 and all(
        sum(poly[j] * comb(j, i) * lower ** (j - i) for j in range(i, len(poly))) >= 0
        for i in range(1, len(poly))
    )


def permanent_sign(poly, lower):
    leading = next((c for c in reversed(poly) if c), 0)
    return leading != 0 and positive_from(poly if leading > 0 else [-c for c in poly], lower)


def inverse_polynomials(offsets, h, sigma):
    inverse = [Fraction(0)] * 3
    for i, c in enumerate(offsets):
        other = [d for k, d in enumerate(offsets) if k != i]
        denominator = at_x(sigma, -c) * prod(d - c for d in other)
        for j, numerator in enumerate((prod(other), sum(other), 1)):
            inverse[j] += Fraction(numerator, denominator)
    k = lcm(*(value.denominator for value in inverse))
    r = [int(k * value) for value in inverse]
    a = r[2]
    # The quotient of (sigma-h)R-K by h is linear.
    t = [r[0] + 3 * r[1] + (sigma[1] - h[1] - 3 * h[2]) * a,
         r[1] + 3 * a, a]
    assert difference(multiply(sigma, r), multiply(h, t)) == [k, 0, 0, 0, 0, 0]
    return k, r, t


def at_line(a, b, c, slope, intercept):
    a0, a1 = a
    b0, b1, b2 = b
    c0, c1, c2, c3 = c
    return [
        a0 * intercept**2 + b0 * intercept + c0,
        a1 * intercept**2 + 2 * a0 * slope * intercept
        + b1 * intercept + b0 * slope + c1,
        a0 * slope**2 + 2 * a1 * slope * intercept
        + b2 * intercept + b1 * slope + c2,
        a1 * slope**2 + b2 * slope + c3,
    ]


def center_classes(offsets, r, modulus):
    classes = {}
    for x in range(3, CENTER_MODULUS, 12):
        h = prod(x + c for c in offsets)
        if gcd(h, 105) == 1:
            j = -x * at_x(r, x) * pow(h, -1, modulus) % modulus
            classes.setdefault(j, []).append(x)
    return classes


def bracket_polynomials(a, b, c, slopes, residues):
    lines = []
    certificates = []
    for slope in slopes:
        constant = at_line(a, b, c, slope, 0)
        assert constant[3] == 0
        intercept = -constant[2] / (2 * a[1] * slope + b[2])
        denominator = slope.denominator
        step = Fraction(gcd(CORE_MODULUS * denominator, CENTER_MODULUS * slope.numerator), denominator)
        remainders = [(CORE_RESIDUE - slope * x - intercept) % step for x in residues]
        radius = min(min(r, step - r) if r else step for r in remainders) / 2
        low = at_line(a, b, c, slope, intercept - radius)
        high = at_line(a, b, c, slope, intercept + radius)
        assert low[2] * high[2] < 0
        certificates.extend((low, high, at_line(a, b, c, slope, intercept)))
        lines.append((slope, intercept, radius))

    high_slope, high_intercept, high_radius = lines[0]
    low_slope, low_intercept, low_radius = lines[1]
    separation = [high_intercept - high_radius - low_intercept - low_radius,
                  high_slope - low_slope]
    return certificates, separation


def fixed_shift_excluded(sigma, w, shift, lower):
    numerator = difference(multiply([-shift - 3, 1], sigma), [-shift // 2, 1])
    denominator = difference([3 * v for v in sigma], multiply([-shift, 1], w))
    while denominator and not denominator[-1]:
        denominator.pop()
    quotient = [Fraction(0)] * (len(numerator) - len(denominator) + 1)
    remainder = list(map(Fraction, numerator))
    for i in reversed(range(len(quotient))):
        quotient[i] = remainder[i + len(denominator) - 1] / denominator[-1]
        for j, coefficient in enumerate(denominator):
            remainder[i + j] -= quotient[i] * coefficient
    lattice = lcm(*(v.denominator for v in quotient))
    if not permanent_sign(remainder, lower):
        return False
    if at_x(remainder, lower) < 0:
        remainder = [-v for v in remainder]
    return positive_from(difference(denominator, [lattice * v for v in remainder]), lower)


def bounded_integer_roots(poly, residues, lower, upper):
    if lower > upper:
        return []
    modulus = CENTER_MODULUS
    residues = list(residues)
    for prime in (11, 13, 17, 19, 23, 29, 31, 37, 41):
        roots = [x for x in range(prime) if at_x(poly, x) % prime == 0]
        inverse = pow(modulus, -1, prime)
        residues = [
            r + modulus * (((x - r) * inverse) % prime)
            for r in residues
            for x in roots
        ]
        modulus *= prime
        residues = [r for r in residues if lower + ((r - lower) % modulus) <= upper]
        if not residues or modulus > upper - lower:
            break
    assert not residues or modulus > upper - lower
    candidates = [lower + ((r - lower) % modulus) for r in residues]
    return [x for x in candidates if at_x(poly, x) == 0]


def verify_offsets(offsets, maximum, find_smaller):
    h = cubic(offsets)
    sigma = cubic(tuple(c + 1 for c in offsets))
    k, r, t = inverse_polynomials(offsets, h, sigma)
    a = r[2]
    assert a > 0 and positive_from(r, MIN_CENTER)
    # e <= 2x-48 forces eR/h < 2a.
    assert positive_from(difference([2 * a * v for v in h], multiply([-48, 2], r)), MIN_CENTER)

    w = difference(sigma, h)
    # D = 3 sigma - x w + s w > (14/5) s x^2; check the slope
    # in s and the intercept at the smallest admissible shift s=48.
    margin = difference([5 * v for v in w], [0, 0, 14])
    assert positive_from(margin, MIN_CENTER)
    base = difference([15 * v for v in sigma], multiply([0, 5], w))
    assert positive_from(difference(base, [-48 * v for v in margin]), MIN_CENTER)

    modulus = gcd(k, 105)
    classes = center_classes(offsets, r, modulus)
    j_min = 6 * ((-2 * a) // 6 + 1)
    j_max = (5 * k - 1) // 336

    # For K=315 the subtractive term eR/h already exceeds 9, so j<0.
    if k == 315:
        assert positive_from(difference(multiply([0, 1], r), [9 * v for v in h]), MIN_CENTER)
        j_max = -1

    count = 0
    fixed_shifts = set()
    largest_lower = 0
    known_core_roots = []
    for j in range(j_min, j_max + 1, 6):
        residues = classes.get(j % modulus)
        if not residues:
            continue
        aa = difference([2 * k + t[0], t[1], t[2]], r)[:2]
        bb = [
            -6 * k - 3 * t[0] + j * w[0],
            t[0] - r[0] - 3 * t[1] + j * w[1],
            3 * j,
        ]
        cc = [-3 * j * sigma[0], -3 * t[0] - 3 * j * sigma[1],
              -3 * t[1] - 3 * j * sigma[2], -3 * a - 3 * j]
        assert positive_from(aa, MIN_CENTER)
        slopes = (Fraction(1), Fraction(-a-j, a))
        certs, separation = bracket_polynomials(aa, bb, cc, slopes, residues)
        if not (all(permanent_sign(poly, maximum) for poly in certs)
                and positive_from(separation, maximum)):
            assert j > 0, (offsets, j, maximum)
            # j < 5K/(7s) reduces this class to a short fixed-shift list.
            shift_max = (5 * k - 1) // (7 * j)
            remaining = set(range(48, shift_max + 1, 12)) - fixed_shifts
            for shift in remaining:
                assert fixed_shift_excluded(sigma, w, shift, maximum), (offsets, j, shift, maximum)
            fixed_shifts.update(remaining)
            largest_lower = maximum
            count += 1
            continue
        lower = maximum
        if find_smaller:
            lower = MIN_CENTER
            while not (all(permanent_sign(poly, lower) for poly in certs)
                       and positive_from(separation, lower)):
                lower *= 2
        lower = min(lower, maximum)
        largest_lower = max(largest_lower, lower)
        if set(offsets) <= set(INTRINSIC):
            for m in (1_155, 815_634_435):
                upper = min(lower - 1, (4 * m - 1) // 3 + 14)
                poly = at_line(aa, bb, cc, 0, m)
                known_core_roots.extend(
                    (m, x, j) for x in bounded_integer_roots(poly, residues, m + 48, upper)
                )
        count += 1
    assert not known_core_roots, (offsets, known_core_roots)
    return count, largest_lower, sorted(fixed_shifts)


def verify(include_all):
    offsets = ALL_OFFSETS if include_all else INTRINSIC
    maximum = 10**16 if include_all else 40_365_981_696
    for triple in combinations(offsets, 3):
        count, bound, shifts = verify_offsets(triple, maximum, not include_all)
        print(triple, "integer j classes", count, "center bound", bound,
              "fixed shifts used", shifts, flush=True)


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--all-offsets", action="store_true")
    verify(cli.parse_args().all_offsets)
