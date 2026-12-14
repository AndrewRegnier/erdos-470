"""Test primitive abundance for 3||n, 5|n, and two further exceptional bases.

An exception is any full prime power other than a Mersenne prime of exponent one.
"""
import argparse
import gzip
import json
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import count, product
from math import prod

from prime_power_smooth_excess_two import prime, subsets
from subproblems.CertificateSearch import leaf_subset

CAP = 6
prime = lru_cache(maxsize=100000)(prime)


def mersenne_prime(exponent):
    if exponent == 2:
        return True
    if not prime(exponent):
        return False
    modulus = 2**exponent - 1
    value = 4
    for _ in range(exponent - 2):
        value = (value * value - 2) % modulus
    return value == 0


LENGTHS = [j for j in range(2, 128) if mersenne_prime(j)]
SMALL = [2**j - 1 for j in LENGTHS if 2 < j <= 31]
TAIL = [j for j in LENGTHS if j > 31]


@lru_cache(maxsize=200000)
def coordinate(p, a, fixed=True):
    """Return the base, its minimum power, local sigma, and the open flag."""
    power = p**a
    return p, power, (power * p - 1) // (p - 1), not fixed


def tighten(row, freeze):
    p, power, sigma, _ = row
    if freeze:
        return p, power, sigma, False
    return p, power * p, sigma * p + 1, True


def ceil(x):
    return -(-x.numerator // x.denominator)


@lru_cache(None)
def tail_upper(i):
    # After the certified list, include all integer exponents starting at 128.
    exponent = TAIL[i] if i < len(TAIL) else 128
    scale = 2**(exponent - 1)
    return Fraction(scale, scale - 1)


def upper(rows, i):
    result = tail_upper(i)
    for p, power, sigma, free in rows:
        result *= Fraction(p, p - 1) if free else Fraction(sigma, power)
    return result


class Replay:
    def __init__(self, certificates):
        self.certificates = certificates
        self.counts = Counter()
        self.max_q = 0

    def split(self, callback, rows, i):
        # The smallest p^(a+1) gives the largest remaining multiplicative change.
        free = [(p * power, j) for j, (p, power, _, open_) in enumerate(rows) if open_]
        pivot = min(free, default=None)
        if pivot is not None and pivot[0] <= tail_upper(i).numerator:
            _, j = pivot
            for freeze in (True, False):
                callback(rows[:j] + (tighten(rows[j], freeze),) + rows[j + 1:], i)
            return
        if i == len(TAIL):
            raise ArithmeticError(('unresolved Mersenne tail above exponent 127', rows))
        p = 2**TAIL[i] - 1
        callback(rows, i + 1)
        if all(row[0] != p for row in rows):
            callback(rows + (coordinate(p, 1),), i + 1)

    def certify_minimum(self, rows, n, sigma):
        if any(sigma // g * (g - power) >= 2 * (n // p) for p, power, g, _ in rows):
            self.counts['nondeficient deletion'] += 1
            return
        excess = sigma - 2 * n
        selected, _ = leaf_subset(list(rows), excess)
        assert selected is not None and len(set(selected)) == len(selected)
        assert sum(selected) == excess and all(0 < d < n and n % d == 0 for d in selected)
        self.counts['represented minima'] += 1
        if self.certificates is not None:
            self.certificates.write(json.dumps([[[p, power] for p, power, _, _ in rows],
                                               excess, selected], separators=(',', ':')) + '\n')

    def fixed(self, rows, i):
        n = prod(r[1] for r in rows)
        sigma = prod(r[2] for r in rows)
        if sigma >= 2 * n:
            self.certify_minimum(rows, n, sigma)
        elif upper(rows, i) <= 2:
            self.counts['deficient completion'] += 1
        else:
            self.counts['refined completion'] += 1
            self.split(self.fixed, rows, i)

    def prefix(self, rows, i):
        p = rows[2][0]
        m = prod(r[1] for r in rows)
        s = prod(r[2] for r in rows)
        if s >= 2 * m:
            self.counts['nondeficient prefix'] += 1
            return
        bound = upper(rows, i)
        if bound * Fraction(p + 2, p + 1) <= 2:
            self.counts['deficient prefix'] += 1
            return
        if bound >= 2:
            self.counts['refined prefix'] += 1
            self.split(self.prefix, rows, i)
            return
        # Removing one old prime yields a proper divisor even after adjoining q.
        deletion = max(Fraction(s // g * (g - power), m // t) for t, power, g, _ in rows)
        low = max(p + 2, int(deletion / (2 - deletion)) + 1)
        high = ceil(2 / (2 - bound)) - 1
        if high - low > 300000 and any(r[3] for r in rows):
            self.counts['refined wide prefix'] += 1
            self.split(self.prefix, rows, i)
            return
        self.max_q = max(self.max_q, high)
        for q in range(low | 1, high + 1, 2):
            if not prime(q) or any(q == r[0] for r in rows):
                continue
            for a in range(1, CAP + 1):
                if a == 1 and q in SMALL:
                    continue
                row = coordinate(q, a, a != CAP)
                _, power, g, free = row
                if (bound.numerator * q <= 2 * bound.denominator * (q - 1) if free else
                        bound.numerator * g <= 2 * bound.denominator * power):
                    self.counts['deficient q box'] += 1
                    continue
                if (s * (g - power) >= 2 * m * (power // q) or
                        deletion.numerator * g >= 2 * deletion.denominator * power):
                    self.counts['nondeficient q deletion'] += 1
                    continue
                self.fixed(rows + (row,), i)

    def run(self, only):
        background = tail_upper(0) * prod(Fraction(t + 1, t) for t in [3] + SMALL)
        for p in count(7, 2):
            if background * Fraction(5, 4) * Fraction(p, p - 1)**2 <= 2:
                break
            if not prime(p) or only is not None and p != only:
                continue
            for a, b in product(range(1, CAP + 1), repeat=2):
                if b == 1 and p in SMALL:
                    continue
                base = (coordinate(3, 1), coordinate(5, a, a != CAP), coordinate(p, b, b != CAP))
                for group in subsets([t for t in SMALL if t != p]):
                    self.prefix(base + tuple(coordinate(t, 1) for t in group), 0)
            print('Closed smaller base', p, 'counts', dict(self.counts), flush=True)
        print('First excluded odd base', p, 'largest final-prime endpoint', self.max_q, flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--smaller-base', type=int)
    parser.add_argument('--certificates', help='gzip JSONL stream of exact subset witnesses')
    args = parser.parse_args()
    if args.certificates:
        with gzip.open(args.certificates, 'xt', compresslevel=3) as out:
            Replay(out).run(args.smaller_base)
    else:
        Replay(None).run(args.smaller_base)
