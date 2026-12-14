"""Exact seven-support reduction for two primes above 43 and none in 19..43."""
from itertools import combinations
from math import prod

from six_distinct import next_prime, stats, tree

SMOOTH = (3, 5, 7, 11, 13, 17)


def eligible_supports(first, second):
    for size in (5, 6):
        for support in combinations(SMOOTH, size):
            if prod(p + 1 for p in support) >= 2 * prod(support):
                continue
            candidates = (*support, first, second)
            if prod(candidates) <= 2 * prod(p - 1 for p in candidates):
                continue
            yield support


def verify():
    first = next_prime(43)
    second = next_prime(first)
    assert (first, second) == (47, 53)
    supports = list(eligible_supports(first, second))
    assert supports == [(3, 5, 11, 13, 17), (3, 7, 11, 13, 17)]

    for support, nodes in zip(supports, (2, 7_995)):
        stats.clear()
        factors = tuple((p, p + 1, p, True) for p in support)
        pending = tree(first, 2, factors, skip_anchors=False, all_parity_moduli=True)
        assert not pending and stats["nodes"] == nodes
        assert stats["large"] == stats["fast"]
        print("support", support, "complete", dict(stats), flush=True)


if __name__ == "__main__":
    verify()
