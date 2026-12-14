#!/usr/bin/env python3
"""Exact finite replay of the 70 crossing obstruction; no dependencies."""
import json
from pathlib import Path
import tempfile


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def sums(values):
    result = {0}
    for value in values:
        result |= {s + value for s in result}
    return result


w = 70
proper = divisors(w)[:-1]
old = sums(proper)
assert sum(proper) > w and w not in old
sets = {}
for p in (3, 5, 7):
    m = w
    while m % p == 0:
        m //= p
    lower = sums(divisors(m))
    sets[p] = {h for h in range(1, w + 1) if w - h in old and p * h in lower}
    print(f'p={p}, p-free part={m}, deficits={sorted(sets[p])}')
assert sets[5] == {2, 3} and sets[7] == {1}
assert sets[3] and sets[5] and sets[7] and not set.intersection(*sets.values())
print('70 is weird; all three crossings exist; common deficit: none')

report = dict(title="Simultaneous crossings", status="even example",
              summary="The even weird number 70 has pseudoperfect 3, 5 and 7 multiples. Its 5 and 7 deficit sets are disjoint.",
              next="Find a constraint specific to odd numbers.",
              counts=dict(surrogate_weird_numbers=1, crossing_primes=len(sets),
                          common_deficits=len(set.intersection(*sets.values()))))
path = Path(__file__).with_suffix(".json")
with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False) as tmp:
    json.dump(report, tmp, indent=2)
Path(tmp.name).replace(path)
