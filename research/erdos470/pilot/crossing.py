#!/usr/bin/env python3
"""Check the parity restrictions using exact subset-sum bitsets."""
import json
from math import isqrt
from pathlib import Path


def divisors(n):
    small, large = [], []
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            small.append(d)
            if d * d != n:
                large.append(n // d)
    return small + large[::-1]


def subset_bits(values):
    bits = 1
    for v in values:
        bits |= bits << v
    return bits


def contains(bits, n):
    return bool((bits >> n) & 1)


def p_free(n, p):
    while n % p == 0:
        n //= p
    return n


def condition(n, p):
    if p == 2:
        return n % 3 == 0
    if p == 3:
        return n % 5 == 0
    if p == 5:
        return n % 9 == 0 or n % 21 == 0
    if p == 7:
        return n % 13 == 0 or n % 33 == 0 or n % 45 == 0
    raise ValueError(p)


primes = (2, 3, 5, 7)
limit = 5001
examples = {p: None for p in primes}
missing_examples = {p: None for p in primes}
missing = 0
for n in range(3, limit + 1, 2):
    old = subset_bits(divisors(n)[:-1])
    target_missing = not contains(old, n)
    missing += target_missing
    for p in primes:
        lower = subset_bits(divisors(p_free(n, p)))
        assert not contains(lower, p), (n, p)
        assert contains(lower, 2 * p) == condition(n, p), (n, p)
        h2 = contains(old, n - 2) and contains(lower, 2 * p)
        if h2 and examples[p] is None:
            examples[p] = n
        if h2 and target_missing and missing_examples[p] is None:
            missing_examples[p] = n
assert all(x is not None for x in examples.values())
# Genuine odd divisor sets can satisfy every h=2 condition, but 945 is pseudoperfect.
old_945 = subset_bits(divisors(945)[:-1])
assert contains(old_945, 943) and contains(old_945, 945)
assert all(contains(subset_bits(divisors(p_free(945, p))), 2 * p) for p in primes)
print('Odd n tested:', (limit - 1) // 2, '; target missing:', missing)
print('First h=2 examples, irrespective of target:', examples)
print('First h=2 examples with target missing:', missing_examples)
report = dict(title='Odd crossing parity restrictions', status='proved necessary condition',
              summary='For odd w, crossing deficits at 2, 3, 5 and 7 are at least 2; deficit 2 forces specific small divisors.',
              next='Use the forced divisors together with missing subset sums or larger deficits; this does not exclude odd weird numbers.',
              counts=dict(odd_bases_tested=(limit - 1) // 2, bases_missing_target=missing,
                          crossing_primes_checked=len(primes), h2_restrictions_checked=4))
Path(__file__).with_suffix('.json').write_text(json.dumps(report, indent=2) + '\n')
