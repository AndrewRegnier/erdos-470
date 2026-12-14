"""Certify an index bound on the odd-exponent part at four odd successor primes."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import count
from math import prod

from excess_two_smooth import prime, smooth_successors

CUTOFF = 10_000
LEAST = 11
BOUND = Fraction(397, 200)


@lru_cache(None)
def possible_lengths(support):
    return sorted({ell for q in support for ell in range(3, q, 2)
                   if (q - 1) % ell == 0 and prime(ell)})


def smooth(value, support):
    for q in (2,) + support:
        while value % q == 0:
            value //= q
    return value == 1


def may_exceed_one(p, support):
    if smooth(p * p + 1, support):
        return True
    return any(smooth((p**ell - 1) // (p - 1), support)
               for ell in possible_lengths(support))


def visit(support, counts):
    successors = smooth_successors(support, CUTOFF)
    total = prod((Fraction(q, q - 1) for q in support), start=Fraction(1))
    tail = (total - sum(Fraction(1, v) for v in successors)) * Fraction(CUTOFF, CUTOFF - 1)
    assert 0 <= tail < 1
    eligible = [v - 1 for v in successors if v - 1 >= LEAST and v - 1 not in support
                and prime(v - 1)]
    room = 4 - len(support)
    upper = Fraction(1, 1 - tail)
    for p in eligible:
        if room or may_exceed_one(p, support):
            upper *= Fraction(p, p - 1)
        else:
            upper *= Fraction(p + 1, p)
    assert upper < BOUND, (support, upper)
    counts[len(support)] += 1
    if not room:
        return
    first = support[-1] + 2 if support else 3
    for q in count(first, 2):
        new_mass = total * ((Fraction(q, q - 1))**room - 1) * Fraction(LEAST + 1, LEAST)
        if upper <= BOUND * (1 - new_mass):
            return
        if prime(q):
            visit(support + (q,), counts)


if __name__ == '__main__':
    counts = Counter()
    visit((), counts)
    print('Finite supports by size:', sorted(counts.items()))
    print('Upper bound:', BOUND, 'unresolved branches: 0')
