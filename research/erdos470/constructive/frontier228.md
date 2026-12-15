# Run 228 — Rank ten at least prime 5

Suppose N is odd with ten distinct prime factors, least prime 5 and
2 ≤ σ(N) − 2N < 5. The first four primes must be **5, 7, 11, 13**,
so 5005 divides N. Exponents are unrestricted. This is a partial
computational exclusion using [Run 227](replay227.md).

For a support R put D = 2∏(p−1) − ∏p. Positive D excludes abundance
since σ(N)/N < ∏ p/(p−1). The product decreases as any prime increases.
The smallest possible supports in three cases give these exact values.

| Case | Smallest support | D |
|---|---|---:|
| second ≥ 11 | 5 11 13 17 19 23 29 31 37 41 | 113410682495 |
| third ≥ 17 | 5 7 17 19 23 29 31 37 41 43 | 202702029565 |
| fourth ≥ 23 | 5 7 11 23 29 31 37 41 43 47 | 271963234235 |

The [scout](frontier228.py) reverses the order of admissible children
at the first three support choices after 5. The saturation stopping
rule still scans ascending primes. Each completion line follows a
full recursive return and a hit would abort. The [log](frontier228.log)
records 252 penultimate supports for 5,7,13 and 28 more for 5,7,11,19.
A further 12,827 penultimate supports completed 5,7,11,17. These
branches visited 8,626,273 complete boxes without a hit. The CPU
cutoff left 5,7,11,13 unresolved.
Counts are cumulative, so nested completion lines overlap.

## Reproduction

From this directory run

```sh
{ cat frontier228.py; echo "scout('''"; cat replay227.py; echo "''')"; } | ssh drewdesktop wsl.exe -d Ubuntu -- nice -n 17 python3 -
```

An [initial attempt](frontier228-first.log) exhausted Run 227's prime
table at q = 10076572691 during the 5,7,11,17 branch. The saved
script expands the table to primes below one million and limits CPU
time to 30 seconds (hard stop 32). Timing and progress may vary.
