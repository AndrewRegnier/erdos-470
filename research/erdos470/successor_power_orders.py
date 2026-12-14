"""Abundancy budget at odd prime lengths for an exponent-one prime predecessor."""
from fractions import Fraction
from math import prod

from mersenne_three_once import LENGTHS, prime

CUTOFF = 10000
MAX_COST = 90


def audit(ell):
    small_mersennes = [2**a - 1 for a in LENGTHS if a <= 31]
    baseline = Fraction(2**60, 2**60 - 1)
    for r in small_mersennes:
        if (r - 1) % (2*ell) == 0:
            baseline *= Fraction(r+1, r)
    remaining = Fraction(CUTOFF+1, CUTOFF)
    scores = []
    for r in range(2*ell+1, CUTOFF+1, 2*ell):
        if not prime(r):
            continue
        factor = (Fraction(r*r, r*r-1) if not r & (r+1) else Fraction(r, r-1))
        if factor > remaining:
            scores.append(factor)
    scores.sort(reverse=True)
    upper = baseline
    for h in range(1, MAX_COST+1):
        for i in range((ell-1)*(h-1), (ell-1)*h):
            upper *= scores[i] if i < len(scores) else remaining
        # y=p+1 >= 2*3^h;  I(m)>2*(1-1/y).
        assert upper <= 2 - Fraction(1, 3**h), (ell, h, float(upper))
    print(ell, 'costs 1 through', MAX_COST, 'excluded')


if __name__ == '__main__':
    for ell in range(3, 31, 2):
        if prime(ell):
            audit(ell)
    # H_{90 ell} <= 1+ceil(log_2(90 ell)) <= ell/2 for ell>=31.
    # Beyond the base step, doubling ell multiplies this upper estimate by at most two;
    # equivalently 90*(ell+2) <= 2*90*ell suffices for odd ell.
    assert 2*(1 + (90*31-1).bit_length()) <= 31
