"""Certify one-free-prime-power slices of the four-exception family."""

import argparse
import gzip
import json
from collections import Counter
from pathlib import Path

from mersenne_three_once import SMALL, Replay, coordinate
from prime_power_smooth_excess_two import subsets


def saved_triples():
    """Recover the first three exceptional powers of the four-exception examples."""
    path = Path(__file__).with_name('four_exception_pairs.json')
    triples = set()
    for record in json.loads(path.read_text()):
        factors = sorted([tuple(row) for row in record['core']]
                         + [(record['x'], 1), (record['q'], 1)])
        exceptional = [(p, a) for p, a in factors if a != 1 or (p + 1) & p]
        if len(exceptional) == 4:
            triples.add(tuple(exceptional[:3]))
    return sorted(triples)


def run(certificates):
    totals = Counter()
    max_q = 0
    for triple in saved_triples():
        assert triple[0] == (5, 2)
        for exponent in (1, 2):
            factors = ((5, exponent),) + triple[1:]
            rows = tuple(coordinate(p, a) for p, a in factors)
            replay = Replay(certificates)
            for group in subsets([3] + SMALL):
                replay.prefix(rows + tuple(coordinate(p, 1) for p in group), 0)
            totals.update(replay.counts)
            max_q = max(max_q, replay.max_q)
            print(factors, 'largest q endpoint', replay.max_q, dict(replay.counts), flush=True)
    print('Total', 'largest q endpoint', max_q, dict(totals), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificates', help='new gzip JSONL output for exact excess witnesses')
    args = parser.parse_args()
    if args.certificates:
        with gzip.open(args.certificates, 'xt', compresslevel=3) as out:
            run(out)
    else:
        run(None)
