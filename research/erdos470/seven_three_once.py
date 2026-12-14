"""Rank-seven sectors with v3=1, v5>=1 and no factor 7."""

from argparse import ArgumentParser
from itertools import combinations
from math import isqrt, prod

from fourth17_support4 import FringeBudgetExceeded, certify_pair_range
from fourth_largest13 import covers_final_interval
from six_distinct import is_prime, next_prime, stats, tree
from variable_digit_pair import covers_pair


FLOORS = (19, 29, 47, 53)
CORE = ((3, 4, 3, False), (5, 31, 25, True))


def verify_rank_products():
    # Lower bounds on the other six primes when 3 is exact and 5 is absent.
    without_five = (7, 11, *FLOORS)
    num = 4 * prod(without_five)
    den = 3 * prod(p - 1 for p in without_five)
    assert (num, den, 2 * den - num) == (422742628, 217002240, 11261852)
    # In the branch containing 5, a third prime at least 19 is too large.
    assert not feasible(19, (23, 29, 47, 53))


def primes(lo, hi):
    return [p for p in range(lo | 1, hi + 1, 2) if is_prime(p)]


def saturated(third, tail=()):
    return 5 * third * prod(tail), 3 * (third - 1) * prod(p - 1 for p in tail)


def feasible(third, tail):
    num, den = saturated(third, tail)
    return num > 2 * den


def tail_prefixes(third):
    num, den = saturated(third, (19,))
    assert num < 2 * den
    cap = (6 * den - 1) // (2 * den - num)
    for a, b in combinations(primes(19, cap), 2):
        if b < 29:
            continue
        c = max(47, next_prime(b))
        d = max(53, next_prime(c))
        if feasible(third, (a, b, c, d)):
            yield a, b


def third_tails(third, pairs):
    for a, b in pairs:
        num, den = saturated(third, (a, b))
        assert num < 2 * den
        cap = (2 * den + isqrt(2 * den * num)) // (2 * den - num)
        for c in primes(max(47, b + 2), cap):
            d = next_prime(c)
            if not feasible(third, (a, b, c, d)):
                break
            yield (a, b, c), d


def initial_factors(third, tail):
    return CORE + tuple((p, p + 1, p, True) for p in (third, *tail))


def verify_5_once():
    # Fixing the exponent of 5 at one replaces 5/4 with 6/5.
    small_core = ((3, 4, 3, False), (5, 6, 5, False))
    for third in (13, 17):
        num = 8 * third * prod(FLOORS)
        den = 5 * (third - 1) * prod(p - 1 for p in FLOORS)
        assert num < 2 * den
    num = 8 * 11 * prod(FLOORS[:3])
    den = 5 * 10 * prod(p - 1 for p in FLOORS[:3])
    cap = (2 * den - 1) // (2 * den - num)
    assert cap == 58
    supports = [tail for tail in combinations(primes(19, cap), 4)
                if all(p >= floor for p, floor in zip(tail, FLOORS))
                and 8 * 11 * prod(tail) > 2 * 5 * 10 * prod(p - 1 for p in tail)]
    assert supports == [FLOORS]
    stats.clear()
    for tail in supports:
        factors = small_core + tuple((p, p + 1, p, True) for p in (11, *tail))
        assert not tree(tail[-1] + 2, 0, factors, skip_anchors=False, all_parity_moduli=True)
    assert stats == {'nodes': 1, 'palette': 1}
    print('v5=1 complete', len(supports), 'support', dict(stats), flush=True)


def verify_17():
    num, den = saturated(17, FLOORS[:3])
    assert num < 2 * den
    cap = (2 * den - 1) // (2 * den - num)
    assert cap == 91
    supports = [tail for tail in combinations(primes(19, cap), 4)
                if all(p >= floor for p, floor in zip(tail, FLOORS)) and feasible(17, tail)]
    assert len(supports) == 24 and all(tail[0] == 19 for tail in supports)
    stats.clear()
    for tail in supports:
        assert not tree(tail[-1] + 2, 0, initial_factors(17, tail),
                        skip_anchors=False, all_parity_moduli=True)
    assert stats == {'nodes': 642, 'parity': 28, 'palette': 24, 'large': 11, 'fast': 11}
    print('17 complete', len(supports), 'supports', dict(stats), flush=True)


def verify_13():
    pairs = list(tail_prefixes(13))
    rows = list(third_tails(13, pairs))
    assert (len(pairs), len(rows)) == (15, 101)
    stats.clear()
    for tail, last in rows:
        assert not tree(last, 1, initial_factors(13, tail),
                        skip_anchors=False, all_parity_moduli=True)
    assert stats == {'nodes': 32759, 'parity': 1174, 'palette': 3360,
                     'direct': 425, 'large': 2139, 'fast': 2139, 'bulk': 202}
    print('13 complete', len(rows), 'prefixes', dict(stats), flush=True)


def split_prefix(start, factors):
    i = min((i for i, f in enumerate(factors) if f[3]),
            key=lambda i: factors[i][0] * factors[i][2])
    p, s, w, opened = factors[i]
    next_w = p * w
    next_s = s + next_w
    if opened == 2:
        next_w *= p
        next_s += next_w
    before, after = factors[:i], factors[i + 1:]
    return [(start, 2, before + ((p, next_s, next_w, opened),) + after),
            (start, 2, before + ((p, s, w, False),) + after)]


def pair_upper(factors):
    return (prod(p if opened else s for p, s, w, opened in factors),
            prod(p - 1 if opened else w for p, s, w, opened in factors))


def expand(start, left, factors):
    if left == 2:
        m = prod(w for _, _, w, _ in factors)
        sigma = prod(s for _, s, _, _ in factors)
        deficiency = 2 * m - sigma
        if deficiency <= 0:
            stats['nodes'] += 1
            return []
        start = max(start, sigma // deficiency + 1) | 1
        if not is_prime(start):
            start = next_prime(start)
        num, den = pair_upper(factors)
        if num >= 2 * den:
            stats['nodes'] += 1
            stats['split saturated prefixes'] += 1
            return split_prefix(start, factors)
        second = next_prime(start)
        if num * start * second <= 2 * den * (start - 1) * (second - 1):
            stats['nodes'] += 1
            return []
        if covers_pair(start, factors):
            stats['nodes'] += 1
            stats['two-prime digit interval'] += 1
            return []
        try:
            hi = certify_pair_range(start, factors)
        except FringeBudgetExceeded:
            hi = None
        if hi is not None:
            stats['nodes'] += 1
            stats['two-prime exact interval'] += 1
            if hi < start:
                return []
            first = next_prime(hi if hi % 2 else hi - 1)
            second = next_prime(first)
            if num * first * second <= 2 * den * (first - 1) * (second - 1):
                return []
            return [(first, 2, factors)]
    elif left == 1:
        if not is_prime(start):
            start = next_prime(start if start % 2 else start - 1)
        if covers_final_interval(start, factors):
            stats['nodes'] += 1
            stats['one-prime digit interval'] += 1
            return []
    return tree(start, left, factors, max_nodes=1, skip_anchors=False, all_parity_moduli=True)


def verify_11(sector):
    pairs = list(tail_prefixes(11))
    assert len(pairs) == 37 and pairs[0] == (19, 29)
    assert [pair for pair in pairs if saturated(11, pair)[0] >= 2 * saturated(11, pair)[1]] == [(19, 29)]
    pairs = pairs[:1] if sector == 'special' else pairs[1:]
    pending = [(max(47, next_prime(b)), 2, initial_factors(11, (a, b))) for a, b in reversed(pairs)]
    stats.clear()
    while pending:
        pending.extend(expand(*pending.pop()))
    expected = {'special': (836, 32), 'other': (22705, 425)}[sector]
    assert (stats['nodes'], stats['large']) == expected and stats['large'] == stats['fast']
    print('11', sector, 'complete', len(pairs), 'prefixes', dict(stats), flush=True)


if __name__ == '__main__':
    cli = ArgumentParser(description=__doc__)
    sectors = ('17', '13', '11-special', '11-other', '5-once')
    cli.add_argument('sector', choices=('all', *sectors), nargs='?', default='all')
    args = cli.parse_args()
    verify_rank_products()
    for sector in sectors if args.sector == 'all' else (args.sector,):
        if sector == '17':
            verify_17()
        elif sector == '13':
            verify_13()
        elif sector == '5-once':
            verify_5_once()
        else:
            verify_11(sector.split('-')[1])
