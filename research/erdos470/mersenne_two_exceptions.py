"""Check primitive abundant odd numbers with at most two exceptional prime powers."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod

from prime_power_smooth_excess_two import mersennes, prime, sigma_power, subsets
from subproblems.CertificateSearch import leaf_subset


def verify():
    cap = 8
    small = [p for _, p in mersennes(31) if p != 3]
    background = Fraction(2**31, 2**31 - 1)
    full = background * prod(Fraction(p + 1, p) for p in [3] + small)
    assert Fraction(3, 4) * full * Fraction(5, 4) * Fraction(7, 6) < 2
    assert full * Fraction(9, 8) * Fraction(11, 10) < 2
    assert full * Fraction(5, 4) * Fraction(113, 112) < 2
    stats = Counter()
    for r in [None] + [p for p in range(7, 113, 2) if prime(p)]:
        exponents = range(1, cap + 1)
        for a, b, c in product(exponents if r is None else [1],
                               exponents, exponents if r else [0]):
            if r in small and c == 1:
                continue  # This base belongs to the nonexceptional pool.
            bases = [(3, a), (5, b)] + ([(r, c)] if r is not None else [])
            factors = [(p, p**j, sigma_power(p, j), j == cap) for p, j in bases]
            upper = background * prod(Fraction(p, p - 1) if open_ else Fraction(g, power)
                                      for p, power, g, open_ in factors)
            for selected in subsets([p for p in small if p != r]):
                if upper * prod(Fraction(p + 1, p) for p in selected) <= 2:
                    stats['deficient'] += 1
                    continue
                rows = factors + [(p, p, p + 1, False) for p in selected]
                n = prod(row[1] for row in rows)
                sigma = prod(row[2] for row in rows)
                assert sigma >= 2 * n
                if any(sigma // g * (g - power) >= 2 * (n // p) for p, power, g, _ in rows):
                    stats['nondeficient deletion'] += 1
                    continue
                excess = sigma - 2 * n
                selection, _ = leaf_subset(rows, excess)
                assert selection is not None and len(set(selection)) == len(selection)
                assert sum(selection) == excess and all(0 < d < n and n % d == 0 for d in selection)
                stats['represented minimum'] += 1
    print(dict(stats), 'unresolved: 0')


if __name__ == '__main__':
    verify()
