# Run 221 — Independent rank-eight half-gap replay

For every odd squarefree deficient V with at most eight prime factors,
the maximum spacing G*(V) between consecutive sums of distinct proper
divisors satisfies 2G*(V)≤D(V)=2V−σ(V). This has no size cutoff.
This [second implementation](rank221.py) reproduces the
[Run 220](replay220.md) result. The two programs share the written
minimal-deletion reduction and the partition into certified branches
and individual tests. They use different search bounds, primality
and divisor arithmetic. The argument for least prime P≥5 in Run 220
also gives (P−1)G*(V)≤D(V) in this range without a computer search.

## Traversal and candidate tests

Take a divisibility-minimal violating V. By [Run 207](half207.md),
V has at least four primes. Its largest prime q satisfies
q=⌊2C/D(C)⌋ with nonzero remainder for C=V/q. Consequently
I(C)=σ(C)/C>2−2/q. All prefixes of V are deficient.
At a prefix m with s=σ(m), d=2m−s and j≥2 remaining primes,
the next odd candidate p exceeds s/d and all preceding primes.
Write z=p+2(j−1). A necessary inequality is

    s z ∏_{i=0}^{j−2}(p+2i+1) > 2m (z−1) ∏_{i=0}^{j−2}(p+2i).

Indeed q≥z and the ordered nonfinal primes are at least p+2i.
Each of the index factors and z/(z−1) decreases in p, so failure
ends the branch. The program visits each admissible odd candidate
and checks primality by full trial division. The loop terminates
because I(m)<2. With one prime left, divide 2m by d directly.
Check each candidate's deficiency and q²D(V)<2V. Generate divisors
by subsets of its prime factors. Starting with σ(V)−V, subtract
each proper digit b in **descending** order. Its difference from
the remaining mass is exactly b minus the sum of smaller digits,
so maximizing gives G*(V). The use of unbounded integers, trial
division and a monotone termination inequality avoids sieve limits.

## Certified groups at rank eight

To compare the direct ledgers, use the same sufficient prefix predicate
as Run 220 when only p<q remain. Let R=s−m, g=G*(m), h=gcd(2m,s),
w=⌊(2m+s)/d⌋. Apply the predicate h≥2g, w≤R, gw≤s, (g+1)R≥gm.
For every accepted prefix the replay also checks the following
insertion budgets independently, with B=⌊(2s−1)/d⌋.

    g≥2,  gd≤R,  B≤R,  gB≤s,  2m≤hR,  2gm≤hs.

To see sufficiency, let x be a fresh prime with x≤R and gx≤s.
Adding the missing top m and x-scaled proper digits of m preserves
spacing ≤g. If x≥d, insert x then m, possible since R+x≥m.
All remaining scaled digits fit by gx≤s, because a coefficient's
step over the preceding proper coefficients is at most g. If x<d,
insert all scaled digits first since gx≤gd≤R. Then (x+1)R≥m
since d≤R, so m fits. Any digit at most the current total plus g
preserves the gap bound by taking the union with its translate.

For j=2 the odd-progression test simplifies to dp<2s. Thus p≤B
and the first insertion is valid. At mp the new parameters satisfy
R'≥pR, d'≤pd and s'≥ps, hence gd'≤R'. Also d' is a positive
multiple of h, so q<2mp/d'≤2mp/h. The last two budgets give
q≤R' and gq≤s'. Thus both insertions preserve g, and
D(mpq) is a positive multiple of h≥2g. All these branches satisfy
the half-gap bound without any primality assumption beyond those
in the traversal.

## Evidence

The [serial desktop WSL ledger](rank221.log) matches the full SHA-256
of the ordered directly tested (V,G*,D) triples at **each** rank 4–8
from [the earlier ledger](replay220.log). The expected hashes are
comparison data only and play no role in selection or testing.

| Rank | Direct tuples | Certified prefix groups |
|---:|---:|---:|
| 4 | 1 | 0 |
| 5 | 1 | 0 |
| 6 | 20 | 0 |
| 7 | 2197 | 0 |
| 8 | 3426 | 43381 |

The earlier program reported 43454 certified groups. The odd progression
and first-odd-candidate tests remove 73 additional groups before the
predicate is applied, without losing any possible completion. The direct
rank-eight digest is unchanged. Reproduce with Python 3 and assertions
enabled via `python3 rank221.py`. The logarithmic and asymptotic claims
of Run 220 are outside this replay. See the [hashes](rank221.sha256).
