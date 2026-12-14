"""Upper bounds for the index when every odd prime of n+1 is Fermat."""
from fractions import Fraction
from itertools import combinations
from math import isqrt, prod

CUTOFF = 100_000
SMALL = (3, 5, 17, 257)


def index_bound(support):
    # Exactly the even successors through CUTOFF supported on 2 and support.
    successors = [2 ** a for a in range(1, CUTOFF.bit_length())
                  if 2 ** a <= CUTOFF]
    for q in support:
        for v in successors.copy():
            w = v * q
            while w <= CUTOFF:
                successors.append(w)
                w *= q
    assert len(successors) == len(set(successors))
    index = Fraction(1)
    for v in successors:
        p = v - 1
        if p < 3 or p in support or any(p % i == 0 for i in range(3, isqrt(p) + 1, 2)):
            continue
        if p == 3:
            index *= Fraction(40, 27)
        elif p == 5:
            index *= Fraction(6, 5)
        else:
            index *= Fraction(p, p - 1)

    # The next possible large Fermat successor has q-1 at least 2^16.
    # Summing 2^(-k) over every k >= 16 includes every 1/q at least once.
    total = prod(Fraction(q, q - 1) for q in support) / (1 - Fraction(1, 2 ** 15))
    missing = total - sum(Fraction(1, v) for v in successors)
    # Omitted successors all exceed 65536, including those involving
    # a Fermat prime above 257. 1/(v-1) <= (65536/65535)/v.
    loss = Fraction(65536, 65535) * missing
    assert 0 <= loss < 1
    return index / (1 - loss)


if __name__ == '__main__':
    for size in range(len(SMALL) + 1):
        for support in combinations(SMALL, size):
            bound = index_bound(support)
            assert bound < 2, (support, bound)
            print(support, f'{float(bound):.7f}')
