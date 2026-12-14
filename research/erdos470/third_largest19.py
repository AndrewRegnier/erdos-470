"""Check the primitive cutoff-19 masks not covered by the seven-prime sector logs."""
from fractions import Fraction
from itertools import combinations
from math import prod

from six_distinct import stats, tree

SMALLER_PRIMES = (3, 5, 7, 11, 13, 17)
FIRST_TWO_LARGE_PRIMES = (47, 53)
LOGGED_SUPPORT = (3, 11, 13, 17, 19)
EXPECTED_NODES = {
    (3, 5, 11, 13, 19): 2,
    (3, 5, 11, 17, 19): 4,
    (3, 5, 13, 17, 19): 7250,
    (3, 7, 11, 13, 19): 3094,
    (3, 7, 11, 17, 19): 3,
    (3, 7, 13, 17, 19): 7,
    (3, 7, 11, 13, 17, 19): 2,
    (5, 7, 11, 13, 17, 19): 7281,
}


def eligible_supports():
    for count in range(4, len(SMALLER_PRIMES) + 1):
        for primes in combinations(SMALLER_PRIMES, count):
            support = primes + (19,)
            if prod(p + 1 for p in support) >= 2 * prod(support):
                # The minimum squarefree core is a nondeficient proper divisor.
                continue
            upper = prod(Fraction(p, p - 1) for p in support + FIRST_TWO_LARGE_PRIMES)
            if upper > 2:
                yield support


def certify():
    found = set(eligible_supports())
    assert found == EXPECTED_NODES.keys() | {LOGGED_SUPPORT}
    for support in eligible_supports():
        if support == LOGGED_SUPPORT:
            print(support, 'covered by the completed seven-distinct sector 11')
            continue
        stats.clear()
        factors = tuple((p, p + 1, p, True) for p in support)
        pending = tree(
            FIRST_TWO_LARGE_PRIMES[0], 2, factors,
            skip_anchors=False, all_parity_moduli=True,
        )
        assert not pending
        assert stats['nodes'] == EXPECTED_NODES[support], (support, stats)
        assert stats['large'] == stats['fast'], (support, stats)
        print(support, dict(stats), flush=True)


if __name__ == '__main__':
    certify()
