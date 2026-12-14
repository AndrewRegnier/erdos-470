"""Check polynomial inverse coefficients and the remaining fixed shifts."""

from collections import Counter
from itertools import combinations, product
from math import prod

from flint import fmpq, fmpq_poly as Poly


OFFSETS = (-2, 2, 4, 8)


def fixed_shifts(n, k, lead, second, d0, x):
    if n == 3:
        for s in range(8, (2 * k - d0) // 3 + 1, 4):
            d = 3 * s + d0
            if 2 * k % d == 0:
                yield s, 2 * k // d - 2 * lead
        return
    if n == 4:
        roots = ((2 * second - lead * x) * (3 * x + d0) - 2 * k).roots()
        candidates = [r for r, _ in roots]
    else:
        candidates = [fmpq(2 * second, lead)]
    for s in candidates:
        if s.denominator == 1 and s >= 8 and int(s) % 4 == 0:
            yield int(s), -2 * lead


def verify(bound=4):
    x = Poly([0, 1])
    counts = Counter()
    for offsets in combinations(OFFSETS, 3):
        for exponents in product(range(1, bound + 1), repeat=3):
            n = sum(exponents)
            h = prod((x + c) ** a for c, a in zip(offsets, exponents))
            S = prod(sum(((x + c) ** j for j in range(a + 1)), Poly())
                     for c, a in zip(offsets, exponents))
            gcd, inverse, _ = S.xgcd(h)
            assert gcd == Poly([1])
            inverse %= h
            k = int(inverse.denom())
            R = k * inverse
            U, remainder = divmod(S * R - k, h)
            assert not remainder and R.degree() == n - 1
            lead = int(R[n - 1])
            second = int(R[n - 2] - R[n - 1] * h[n - 1])
            assert n > 3 or lead > 0
            counts['profiles'] += 1
            d0 = 6 + sum(c - int(a >= 2) for c, a in zip(offsets, exponents))
            for s, j in fixed_shifts(n, k, lead, second, d0, x):
                m = x - s
                e = m + x
                delta = m * h - (m - 3) * S
                relation = 2 * k * m * (m - 3) + e * ((m - 3) * U - m * R) - j * delta
                assert relation, (offsets, exponents, s, j)
                counts[f'fixed shifts, degree {n}'] += 1
            if n == 3:
                print(offsets, k, tuple(map(int, R.coeffs())))
    print(dict(counts))


if __name__ == '__main__':
    from argparse import ArgumentParser

    parser = ArgumentParser(description=__doc__)
    parser.add_argument('bound', type=int, nargs='?', default=4)
    verify(parser.parse_args().bound)
