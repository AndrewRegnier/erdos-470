"""All exponent boxes for three primes after the first 315/1155 width failure."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import comb, gcd, prod

from anchor105_three_powers import diff, polyadd
from anchor105_three_offsets import times_linear
from FirstGapExamples import divisors, is_prime

CUTOFF = 33_075


def sign(poly):
    if poly == (0,):
        return 0
    coefficients = [sum(poly[k] * comb(k, i) * CUTOFF ** (k - i)
                        for k in range(i, len(poly))) for i in range(len(poly))]
    if coefficients[0] > 0 and min(coefficients) >= 0:
        return 1
    if coefficients[0] < 0 and max(coefficients) <= 0:
        return -1
    raise ValueError(('sign unresolved', poly))


def full_digit(slope, constant):
    """Base coverage, optionally reflected and optionally translated by m."""
    def low(value):
        return 0 <= value <= CUTOFF - 9 and value != 2

    return (slope in (0, 1) and low(constant)
            or slope in (1, 2) and low(-6 - constant))


@cache
def affine_chain(poly, offsets, remaining):
    if len(poly) == 1:
        return ((None, 0, poly[0]),) if full_digit(0, poly[0]) else None
    for j, offset in enumerate(offsets):
        if not remaining[j]:
            continue
        rest = remaining[:j] + (remaining[j] - 1,) + remaining[j + 1:]
        residue = sum(c * (-offset) ** i for i, c in enumerate(poly))
        for slope in range(3):
            constant = residue + slope * offset
            if not full_digit(slope, constant):
                continue
            c = list(poly)
            c[0] -= constant
            c[1] -= slope
            quotient = [0] * (len(c) - 1)
            for i in range(len(c) - 1, 0, -1):
                quotient[i - 1] = c[i]
                c[i - 1] -= offset * c[i]
            assert c[0] == 0
            next_poly = polyadd(tuple(quotient), (0,))
            suffix = affine_chain(next_poly, offsets, rest)
            if suffix is not None:
                return ((offset, slope, constant),) + suffix
    return None


def verify_affine(poly, offsets, exponents):
    chain = affine_chain(poly, offsets, exponents)
    assert chain is not None, (poly, offsets, exponents)
    assert len(chain) - 1 < sum(exponents)
    counts = Counter(r for r, _, _ in chain[:-1])
    assert all(counts[r] <= a for r, a in zip(offsets, exponents))
    reconstructed = (chain[-1][2],)
    for r, slope, constant in reversed(chain[:-1]):
        reconstructed = polyadd(times_linear(reconstructed, r), (constant, slope))
    assert reconstructed == poly
    assert all(full_digit(slope, constant) for _, slope, constant in chain)


@cache
def core_digits(m):
    bits = 1
    for d in range(1, m + 1):
        if m % d == 0:
            bits |= bits << d
    return {d for d in range(2 * m - 5) if bits >> d & 1}


def verify_numeric(m, e, primes, exponents):
    available = core_digits(m)
    ordered = sorted(available)

    def search(value, remaining):
        if value in available:
            return ((None, value),)
        for j, p in enumerate(primes):
            if not remaining[j]:
                continue
            rest = remaining[:j] + (remaining[j] - 1,) + remaining[j + 1:]
            for d in ordered:
                if d > value:
                    break
                if (value - d) % p == 0:
                    suffix = search((value - d) // p, rest)
                    if suffix is not None:
                        return ((p, d),) + suffix
        return None

    chain = search(e, exponents)
    assert chain is not None, (m, primes, exponents, e)
    assert len(chain) - 1 < sum(exponents)
    counts = Counter(p for p, _ in chain[:-1])
    assert all(counts[p] <= a for p, a in zip(primes, exponents))
    reconstructed = chain[-1][1]
    for p, d in reversed(chain[:-1]):
        reconstructed = d + p * reconstructed
    assert reconstructed == e and all(d in available for _, d in chain)


def visit(support, status, certificate, stats):
    def box(exponents, free):
        stats['boxes'] += 1
        if status(support, exponents, free)[0] < 0:
            stats['deficient'] += 1
            return
        s, excess = status(support, exponents, ())
        if s >= 0:
            if s > 0:
                certificate(excess, support, exponents)
            stats['represented'] += 1
            return
        if not free:
            raise AssertionError('inconsistent saturation')
        j = min(free, key=lambda i: (exponents[i], support[i]))
        box(exponents, tuple(i for i in free if i != j))
        raised = exponents[:j] + (exponents[j] + 1,) + exponents[j + 1:]
        box(raised, free)

    stats['supports'] += 1
    box((1, 1, 1), (0, 1, 2))


def verify_boundary():
    core = [(3, 2), (5, 1), (7, 1), (109, 1)]
    weights = divisors(core)
    m = weights[-1]
    S = sum(weights[:-1])
    target = S - 2
    assert (m, S, target) == (34_335, 34_305, 34_303)
    assert 109 <= 309 - 5
    for p, attained in ((S - 4, False), (S - 2, True)):
        assert is_prime(p) and p > S - 5 and gcd(p, m) == 1
        bits = 1
        mask = (1 << (target + 1)) - 1
        for d in divisors(core + [(p, 1)]):
            if d > target:
                break
            bits = (bits | bits << d) & mask
        assert bool(bits >> target & 1) == attained
    print(f'Seam target {target} is missing at p={S - 4} and attained at p={S - 2}')


def main():
    verify_boundary()

    def affine_status(support, exponents, free):
        poly = diff(support, exponents, free)
        return sign(poly), poly

    stats = Counter()
    for offsets in combinations([k for k in range(-10, 24, 2) if gcd(k, 105) == 1], 3):
        visit(offsets, affine_status, verify_affine, stats)
    print('Symbolic m ≥ 33075:', dict(stats))

    for m in (315, 1155):
        def numeric_status(support, exponents, free):
            if free:
                index = Fraction(2 * m - 6, m)
                for j, (p, a) in enumerate(zip(support, exponents)):
                    index *= Fraction(p, p-1) if j in free else Fraction((p ** (a + 1) - 1) // (p - 1), p**a)
                return (index > 2) - (index < 2), None
            excess = (2 * m - 6)*prod((p ** (a + 1) - 1) // (p - 1) for p, a in zip(support, exponents))
            excess -= 2 * m * prod(p**a for p, a in zip(support, exponents))
            return (excess > 0) - (excess < 0), excess

        stats = Counter()
        primes = [p for p in range(m - 10, m + 24, 2)
                  if gcd(p, m) == 1 and is_prime(p)]
        for support in combinations(primes, 3):
            visit(support, numeric_status,
                  lambda e, ps, ex: verify_numeric(m, e, ps, ex), stats)
        print(f'm = {m}:', dict(stats))


if __name__ == '__main__':
    main()
