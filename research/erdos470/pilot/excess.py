#!/usr/bin/env python3
"""Enumerate locally admissible 3^a 5^b 7^c prefixes, 1 <= a,b,c <= 12."""
import itertools
import json
import math
import os
from pathlib import Path

LIMIT = 12

def sigma_power(p, a):
    return (p ** (a + 1) - 1) // (p - 1)

rows = []
for a, b, c in itertools.product(range(1, LIMIT + 1), repeat=3):
    n = 3**a * 5**b * 7**c
    s = sigma_power(3, a) * sigma_power(5, b) * sigma_power(7, c)
    # A proper divisor of an excess-two solution is deficient, and its
    # divisor sum is coprime to the solution, hence to this prefix.
    if s < 2*n and math.gcd(n, s) == 1 and a == 1:
        rows.append((a, b, c, n, s))
even = [r for r in rows if r[2] % 2 == 0]
counts = {"exponent_triples": LIMIT**3, "admissible_prefixes": len(rows),
          "even_seven_exponent": len(even), "odd_seven_exponent": len(rows)-len(even)}
print(json.dumps(counts, sort_keys=True))
print('first even-7 prefix (a,b,c,n,sigma):', even[0])
result = {"title": "Excess two at multiples of 105", "status": "local test",
          "summary": "Local necessary conditions allow an even exponent of 7; they do not establish an excess-two solution.",
          "next": "Find an additional constraint coupling the remaining cofactor to the divisor sum.", "counts": counts}
path = Path(__file__).with_suffix('.json')
tmp = path.with_suffix('.json.tmp')
tmp.write_text(json.dumps(result, indent=2) + '\n')
os.replace(tmp, path)
