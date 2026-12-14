"""Exact endgame for odd excess three with divisor sum 5^A r^B."""
from fractions import Fraction
from math import isqrt, prod

from repunit_pair_wheel import survives


def cheap_indices():
    """Allow every prime p below 10^6 dividing 5^A-3, subject to the 7,11 cut."""
    limit, cap = 10**6, 637
    flags = bytearray(b'\x01') * limit
    flags[:2] = bytes(2)
    for p in range(2, isqrt(limit - 1) + 1):
        if flags[p]:
            flags[p*p::p] = bytes((limit - 1 - p*p) // p + 1)

    bases = [[] for _ in range(cap+1)]
    for p in range(7, limit, 2):
        if not flags[p]:
            continue
        first_hit = None
        residue = 1
        for a in range(1, cap+1):
            residue = 5*residue % p
            if residue == 3:
                first_hit = a
                bases[a].append(p)
            if residue == 1:
                if first_hit is not None:
                    for repeat in range(first_hit + a, cap+1, a):
                        bases[repeat].append(p)
                break

    assert not survives(7, 11, 12600)
    indices = []
    for a in range(1, cap+1):
        factors = bases[a]
        # If both are eligible, 7 gives the larger of the two allowed factors.
        available = [p for p in factors if p != 11 or 7 not in factors]
        index = prod((Fraction(p, p-1) for p in available), start=Fraction(1))
        indices.append((index, a))
    return max(indices)


def main():
    low, worst = cheap_indices()
    assert (low, worst) == (Fraction(224383, 177408), 557)
    # Partial summation for eight reduced classes modulo 60, with log(10)>2.
    error = (Fraction(17, 12000) + Fraction(34, 1000)*(Fraction(1, 12)+Fraction(1, 144))
             + Fraction(1, 100*28**2) + (Fraction(1, 18)+Fraction(1, 648))/100
             + Fraction(1, 10**6))
    assert error < Fraction(51, 10000)
    root = Fraction(153, 100)
    assert root**2 > Fraction(14, 6)
    middle = root/(1-error)
    # Total large pure bases: small odd j by divisibility, large j by sum j <= B.
    endpoint, cutoff = 10**14, 10**5
    tail = (Fraction(637*2*(cutoff+1)**2, 4*28)
            + Fraction(4*10**16, cutoff))/endpoint
    assert tail < Fraction(52, 10000)
    # All mixed bases together contribute reciprocal mass below 10^-100.
    bound = low * middle / (1-tail-Fraction(1, 10**100))
    assert bound < Fraction(197, 100)
    print('A=1..637; maximum cheap index', low, 'at A =', worst)
    print('full saturated index below 197/100; unresolved 0')


if __name__ == '__main__':
    main()
