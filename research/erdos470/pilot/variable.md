# A variable-core two-prime test

The earlier sweep fixed the prefix exponents at their minima. The new screen reads every literal two-tail prefix with at least one variable exponent from coverage.sqlite. It retains the fixed slots, allows independent unbounded increases of the open exponents, and uses the smallest corresponding source lower bound on the first new prime. A covered record asserts that none of these completions is weird. All arithmetic is integral. The result is a computational argument, with generic interval insertion separately checked in Lean.

## Search invariant

A node stores a product n with σ(n)=s at the minimum exponents. The genuine index of any extension on this support is at most U/V, using r/(r−1) for each open prime r and the exact geometric series for each fixed power. The unfixed fresh primes are bounded below by z. With j slots missing a nonabundance certificate is U z^j ≤ 2 V (z−1)^j. If both slots are missing and U<2V, the first tail prime p satisfies (2V−U)p < 4V by the two-power bound. Enumerate all such admissible primes by sieve, stopping once even the decreasing saturated upper bound is at most two.

At any node with s≥2n, represent the excess s−2n in proper divisor sums at the minimum corner. This makes n pseudoperfect, and its representation scales to every multiple in the node. The interval is computed afresh for each changed minimum core. As in sweep.md, the weights are all proper divisors of the core multiplied by all divisors of the existing tail. For zero, one or two tail primes, the tested excess must be inside the resulting interval or present in the seed bitset. Failed checks leave the prefix unresolved.

## Skipping whole ranges of q

With one slot missing, write n=m p^a at the current minimum powers. Then σ(nq)−2nq=s−(2n−s)q. All eligible q smaller than floor((s−L)/(2n−s))+1 have excess at least L. The checks Gp≤W and Gq≤Wp^a give the interval from sweep.md. Its upper endpoint suffices since the two-prime cofactor has index below two. Consequently every such nq is pseudoperfect and the entire skipped range remains covered under any later change to any open exponent. Subsequent children inherit this larger lower bound on q.

When U<2V, any abundant completion requires (2V−U)q < 2V. A narrow residual range is scanned at every eligible odd integer, including extra composites. The proof uses the geometric series and divisor arguments only on genuine prime branches. Extra composite branches can only make the test more conservative. Outside the short-range case the algorithm splits an open exponent into its current exact value and all strictly larger values. It repeats this disjoint split on a coordinate with minimum r^(e+1). Depth, node, sieve and memory limits all return unresolved results.

## Replay

The source is night/variable.py. Use the project Python environment with --until followed by a future ISO timestamp with timezone. Each SQLite record in night/variable.sqlite contains the exact exponent flags, lower bound, node count and result. The input and program digests must match for continuation. A successful row covers its prefix; the process status alone certifies no row.

## Recovering the high prime ceilings

The follow-up night/ceiling.py splits the open prefix exponents before choosing a tail prime whenever the saturated ceiling is too large. The split into an exact exponent and its strict successors is exhaustive. At a fully fixed deficient m put h=gcd(2m,σ(m)), D=2m−σ(m), and let L,W,G be the seed lower endpoint, interval length and maximum successive difference. Assume

* G floor((4m−1)/D) ≤ W and 2mG ≤ hW.
* Every nonnegative multiple of h below L occurs among the seed sums.

Then every abundant completion by two fresh odd prime powers is pseudoperfect. The first inequality inserts the p layers because abundance forces Dp < 4m. If mpᵃ is nondeficient, represent its excess directly. Otherwise its deficiency is a positive multiple of h. Abundance of mpᵃqᵇ forces hq < 2mpᵃ by the limiting index at q. Thus Gq ≤ Wpᵃ, inserting the q layers too. Both possible excesses are multiples of h. For either tail t the upper slack from the full sum of proper m digits at all scales is m(2t−σ(t)), at least m since two distinct odd prime powers have index below two. This proves the interval test including its upper endpoint. A failed shortcut falls back to sweep.screen with a checked sieve ceiling or leaves the record open.

For row 34861 the high corner m=3⁴·5⁷·29²·59²·61² has h=18, L=23 and G=2. Its only holes below L are 2,7,11,22. The test skips a ceiling of 95,885,167. All other branches of this row passed the ordinary variable screen. The secondary database keys results by prefix, original digest and solver digest.

Row 42572 exceeded the split limit in ceiling.py. The separate night/widened.py replay used the original variable.visit recursion with an 8,000,000 sieve and a 150,000,000 node limit. It covered the row in 61,702,524 nodes.

## Combining support and exponent bounds for row 45286

The prefix is 3²·5⁴·11^a·163^b·853^c with a≥2, b,c≥1. Two more primes start at 855. For a=3,4,5 use C=3²·5⁴·11^a, h=gcd(2C,σ(C)) and the seed [L,σ(C)−C−L] of width W and gap G. Respectively h=66,55,198. For any coprime tail with at most floor(hW/(2CG)) distinct primes (respectively 16,13,48), every positive prefix deficiency is at least h. Abundance forces the next prime p below 2kCu/h at processed tail prefix u with k primes remaining. Thus Gp≤Wu and proper C digits at all tail scales join, including every exponent. At the first nondeficient prefix Ct, the excess is a multiple of h≥L. If σ(t)<2t its upper slack is C(2t−σ(t))≥L. Otherwise the target Ct itself has slack at least (2σ(C)−3C)t≥L. This handles all four tail primes simultaneously.

With a≥6, increasing b or c to at least two gives one of two checked pseudoperfect corners. The disjoint residual boxes a=2 or (a≥6,b=c=1) passed the original variable.visit recursion with a 2.4 million sieve. night/mixed.py checked 6,121,117 ordinary nodes combined. This avoids the saturated ceiling above 53 million.

Rows 51056, 51058 and 51064 exceeded the original seed limit. See GapLift.md for the uniform estimate at arbitrary exponents, night/uniform.py for the completed searches, and night/validate_uniform.py for independent direct comparisons.
