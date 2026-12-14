#!/usr/bin/env python3
"""Exact bounded checks of necessary cofactor congruences; no existence claim."""
import json
import math
import os
from pathlib import Path

B = 12
LIMIT = 100_000
MOD2 = 4096

def sp(p, e):
    return sum(p**i for i in range(e + 1))

def v2(n):
    return (n & -n).bit_length() - 1

# Independent divisor enumeration for sigma(k).
sigma = [0] * (LIMIT + 1)
for d in range(1, LIMIT + 1):
    for k in range(d, LIMIT + 1, d):
        sigma[k] += d

prefixes = []
for b in range(1, B + 1):
    for c in range(1, B + 1):
        m = 3 * 5**b * 7**c
        s = 4 * sp(5, b) * sp(7, c)
        if math.gcd(m, s) == 1 and s < 2*m:
            prefixes.append((b, c, m, s))

counts = {"admissible_prefixes": len(prefixes), "cofactors_per_prefix_limit": LIMIT,
          "pairs_coprime_to_105": 0, "pairs_passing_2adic_test": 0,
          "pairs_passing_all_congruences": 0, "exact_solutions_in_box": 0}
for b, c, m, s in prefixes:
    L = s // 2
    assert math.gcd(m, L) == 1 and math.gcd(m, s) == 1
    for k in range(1, LIMIT + 1, 2):
        if math.gcd(k, 105) != 1:
            continue
        counts["pairs_coprime_to_105"] += 1
        lhs, rhs = s * sigma[k], 2 * (m*k + 1)
        if (lhs-rhs) % MOD2:
            continue
        counts["pairs_passing_2adic_test"] += 1
        # The relevant valuations are below the 2-adic test precision here.
        assert math.isqrt(k)**2 != k
        if c % 2:
            assert k % 8 == 3
            assert (m*k + 1) % (1 << (5 + v2(c + 1))) == 0
        else:
            assert k % 4 == 1
        if (m*k + 1) % L or (s*sigma[k] - 2) % m:
            continue
        counts["pairs_passing_all_congruences"] += 1
        if lhs == rhs:
            counts["exact_solutions_in_box"] += 1

m = 3*5**2*7**4
s = 4*sp(5, 2)*sp(7, 4)
assert (m, s, s//2) == (180075, 347324, 173662)
assert (-pow(m, -1, s//2)) % (s//2) == 6797
assert (2*pow(s, -1, m)) % m == 7048

result = {"title": "Excess two: 105 cofactor compatibility", "status": "proved restriction; bounded check",
          "summary": "The cofactor is nonsquare; odd 7-exponent forces n = -1 modulo 2^(5+v2(c+1)).",
          "next": "Control unrestricted cofactor prime powers subject to both divisor-sum and product congruences.",
          "counts": counts}
print(json.dumps(result, indent=2))
path = Path(__file__).with_suffix('.json')
tmp = path.with_suffix('.json.tmp')
tmp.write_text(json.dumps(result, indent=2) + '\n')
os.replace(tmp, path)
