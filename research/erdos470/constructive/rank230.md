# Run 230 — Rank ten with unrestricted powers

Let N be odd with ten distinct prime factors, least prime 5 and
2 ≤ σ(N)−2N ≤ 4. Among the 32 seven-prime prefixes from
[Run 229](finish229.md), two more are impossible.
They end in **19,23,41** and **17,29,43**.
The 30 remaining choices after 5,7,11,13 are as follows. Ranges include
both endpoints and only primes.

| Fifth | Sixth | Seventh |
|---:|---:|---:|
| 17 | 19 | 23–73 |
| 17 | 23 | 29–53 |
| 17 | 29 | 31–41 |
| 17 | 31 | 37–41 |
| 19 | 23 | 29,31,37,43 |
| 19 | 29 | 31 |

## Bounds and verification

The [script](rank230.py) uses the box invariants and proper-divisor
lemma of [Run 227](replay227.md). At each fresh support K, raise the
minimum exponent of p while gcd(σ(p^a),K)>1. Any excluded exponent
would force a prime ≥5 to divide the excess. As in Run 227, split
exponent boxes until they are abundant or their saturation bounds
are deficient, taking the maximum deficient bound.

If the seven-prime cap is a/b and the eighth prime is p, a necessary
condition is a p³ > 2b(p−1)³. The ratio p/(p−1) decreases, so stop
at the first failure. With p included, let c/d be the new cap.
The ninth prime q must satisfy c q² > 2d(q−1)² and hence

    p < q ≤ floor((4d−1)/(2d−c)).

For each q in this range the search starts afresh on nine primes.
The final-prime inversion uses Run 227's endpoints, splitting until the
interval has width at most three or all nine powers are fixed. It
admits every odd final candidate above the sieve table, including
composites. This enlarges the search. Any apparent hit would abort
for inspection. The ninth-prime iterator uses a segmented sieve if
the upper bound exceeds one million.

The [first log](rank230-first.log) covers eighth primes 43,47,53
for prefix 29 (zero-based). The [resume log](rank230-main.log)
covers the other 23 choices through 167. Together they checked
4,337 ninth-prime supports, 12,553,446 last-prime boxes and 9,965,756
complete boxes with no hit. The resume log also covers all 19 eighth
primes for prefix 23 (ending in 17,29,43). It checked 17,774 ninth-prime
supports, 32,861,711 last-prime boxes and 14,904,388 complete boxes
without a hit. Nothing is claimed for the interrupted prefix 22.

After the prefix number and eighth
prime, each finished line gives a reserved zero, cumulative support,
last-prime and complete box counts, then CPU seconds. Counts restart
at each prefix and each pass. Only finished lines certify coverage.

## Scale of the remaining search

The [survey](rank230-survey.log) lists each prefix, the number of
eighth primes with a nonempty ninth-prime range, the total number
of ninth-prime choices across those ranges and the largest upper
endpoint paired with its eighth prime. These counts measure work
under the displayed bounds. Further pruning can reduce them.

Of 2,509,699,691 ninth-prime choices for the original 32 prefixes,
2,509,677,580 remain in the other 30. Just two prefixes ending in
17,19,23 and 17,23,29 account for 897,148,190 and 1,412,312,685
respectively. In the former, eighth prime 27,197 gives the maximum
ninth-prime endpoint of 6,697,424,941.

To count primes through x, remove the first π(⌊x^(1/4)⌋) primes
by inclusion-exclusion. Apart from 1 and the surviving primes, the
survivors have two or three prime factors counted with multiplicity.
Subtract these by enumerating the smallest factor or smallest two
factors and counting the possible largest factor recursively.

## Reproduction

Run serially with assertions enabled. CPU cutoffs can change the last
finished line.

```sh
ssh drewdesktop wsl.exe -d Ubuntu -- nice -n 17 python3 - 30 first 29 23 22 21 24 11 < rank230.py
ssh drewdesktop wsl.exe -d Ubuntu -- nice -n 17 python3 - 118 resume 29 23 22 21 24 11 < rank230.py
ssh drewdesktop wsl.exe -d Ubuntu -- nice -n 17 python3 - 18 survey < rank230.py
```

To replay both exclusions in one pass, run the first command
with `165 first 29 23` as the only arguments after the dash. Check
for `done 29` with 4,337 trials and `done 23` with 17,774. The resume mode skips eighth primes
through 53 only for prefix 29.
