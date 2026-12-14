"""Audit minimum certificate cardinalities for the distinct four-exception examples."""
import json
from itertools import product
from math import prod
from pathlib import Path


def main():
    items = json.loads(Path(__file__).with_name('four_exception_pairs.json').read_text())
    unique = {item['n']: item for item in items}
    for n, item in sorted(unique.items()):
        fs = item['core'] + [[item['x'], 1], [item['q'], 1]]
        exceptions = sum(a != 1 or p & (p+1) != 0 for p, a in fs)
        if exceptions != 4:
            continue
        target = item['excess']
        best = {0: ()}
        for exponents in product(*(range(a+1) for _, a in fs)):
            d = prod(p**j for (p, _), j in zip(fs, exponents))
            if d >= n or d > target:
                continue
            for previous, terms in list(best.items()):
                total = previous + d
                if total <= target and (total not in best or len(best[total]) > len(terms)+1):
                    best[total] = (*terms, d)
        assert sum(best[target]) == target
        print(n, target, sorted(best[target]))


if __name__ == '__main__':
    main()
