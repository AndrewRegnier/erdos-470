"""Replay an exact small-excess reduction on a finite, independently chosen box."""
from collections import Counter
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path
import json


def divisors(n):
    return sorted(d for k in range(1, isqrt(n)+1) if n % k == 0
                  for d in ({k, n//k}))


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def sums(ds):
    bits = 1
    for d in ds:
        bits |= bits << d
    return bits


def interval(ds):
    total = sum(ds)
    bits = sums(ds)
    for low in range(total//2 + 1):
        high = total-low
        if (bits >> low) & ((1 << (high-low+1))-1) == (1 << (high-low+1))-1:
            return low, high
    return None


def main():
    primes = [p for p in range(3, 202, 2) if prime(p)]
    counts = Counter()
    examples = {}
    for m in range(3, 10000, 2):
        ds = divisors(m)
        S = sum(ds)
        D = 2*m-S
        if D <= 0:
            continue
        central = interval(ds[:-1])
        if central is None:
            continue
        low, high = central
        core = sums(ds)
        core_proper = sums(ds[:-1])
        for p, q in combinations(primes, 2):
            if gcd(m, p*q) != 1:
                continue
            t = p*q
            T = p+q+1
            E = S*T-D*t
            if not (0 < E < p and E < low*T):
                continue
            counts['boundary_cases'] += 1
            n = m*t
            # Full divisor calculation independently checks the equivalence.
            full = sums(d for d in divisors(n) if d <= E)
            core_hit = bool((core >> E) & 1)
            assert bool((full >> E) & 1) == core_hit
            if core_hit:
                counts['core_representable'] += 1
            else:
                counts['core_gaps'] += 1
            old_hit = any(((core_proper >> (E//u)) & 1)
                          for u in (1,p,q) if E % u == 0)
            # In this region all non-unit scales exceed E.
            assert old_hit == bool((core_proper >> E) & 1)
            if core_hit and not old_hit:
                counts['needs_core_divisor_m'] += 1
                examples.setdefault('needs_m', dict(m=m,p=p,q=q,excess=E,low=low,high=high))
            examples.setdefault('first', dict(m=m,p=p,q=q,excess=E,low=low,high=high,core_hit=core_hit))
            if not core_hit:
                examples.setdefault('gap', dict(m=m,p=p,q=q,excess=E,low=low,high=high))
    assert counts['boundary_cases']
    print(dict(counts), examples)
    report = dict(title='Small-excess boundary', status='exact replay',
                  summary='Below the least new prime, the excess is representable exactly when it is a subset sum of core divisors.',
                  next='Use the exact criterion at remaining low-excess cases; no general odd-gap exclusion is proved.',
                  counts=dict(counts), examples=examples)
    Path(__file__).with_suffix('.json').write_text(json.dumps(report, indent=2)+'\n')


if __name__ == '__main__':
    main()
