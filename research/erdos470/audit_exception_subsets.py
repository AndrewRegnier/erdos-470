"""Independently validate the gzip JSONL certificates from the three-exception sweep."""
import argparse
import gzip
from collections import Counter
from functools import lru_cache
import json
from math import isqrt, prod


@lru_cache(maxsize=100000)
def check_power(p, power):
    assert p >= 3 and p % 2 and all(p % j for j in range(3, isqrt(p) + 1, 2))
    assert power >= p
    residue = power
    while residue % p == 0:
        residue //= p
    assert residue == 1
    return (power*p-1)//(p-1)


def audit(path):
    counts = Counter()
    with gzip.open(path, 'rt') as source:
        for line in source:
            factors, excess, subset = json.loads(line)
            assert len({p for p, _ in factors}) == len(factors)
            n = prod(power for _, power in factors)
            sigma = prod(check_power(p, power) for p, power in factors)
            assert excess == sigma-2*n and excess >= 0
            assert sum(subset) == excess and len(subset) == len(set(subset))
            assert all(0 < d < n and n % d == 0 for d in subset)
            counts['certificates'] += 1
            counts['divisors checked'] += len(subset)
    print(dict(counts))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('path')
    audit(parser.parse_args().path)
