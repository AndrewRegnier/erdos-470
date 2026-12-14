# Small deficiencies when the exact power of 5 varies

Let N be odd, x=v₃(N)≥2, b=v₅(N)≥2, with every other prime at least 11. Write D=2N−σ(N) and call the number of distinct prime factors the rank.

[The replay](auditfive.py) handles the following cases of the equation, treating every allowed exponent as unbounded.

* For odd b and ranks three through five, there are no solutions for D in {6,12,18}. At ranks two and three the starting lower bounds on x,b and the saturated index already restrict the primes heavily. The replay covers every choice of the third prime at least 11, without assuming an external search on N.
* For odd b, x=2, every other prime at least 29 and ranks three through seven, there is no solution with D=−36. For x≥3 the sum 9+27 already handles excess 36. The exclusions of D=−36 here do not claim anything about smaller third primes.
* For even b, the replay also checks positive D through 20,15,10,5 at ranks three, four, five and six respectively. These thresholds suffice for an interval of width at least 0.78 times the prefix with digit gap two and at most seven primes overall. A positive deficiency lower bound alone cannot eliminate small positive excesses missing from the divisor subset sums.

## The arithmetic search

At a node, n is the product at the minimum exponents, s=σ(n), and U/V bounds the index on that support from above. For fixed exponents take the exact ratio, and for each free prime p take p/(p−1). The product F of fixed local divisor sums divides σ(N), and n divides N. Thus gcd(F,2n) divides D. The minimum corner is tested for equality whenever no fresh primes remain.

If D is odd, every exponent is even, by parity of the geometric series. Moreover an odd exponent on any fresh q forces q+1 to divide σ(N), so gcd(15,q+1) must divide D. Failure of that test restricts the exponent to the positive even numbers.

For D=−36, σ(N)=2N+36 is exactly twice an odd integer. With b odd, σ(5ᵇ) is even, so all fresh exponents are even. Since 5≡1 mod 4 we must have b≡1 mod 4, hence b≥5. In this family no strictly larger multiple along an allowed branch of a nondeficient corner can solve the equation. Indeed multiplying an integer Y by a prime p increases its excess to p times its old excess plus σ(Y/p^{v_p(Y)}). A nondeficient Y here must already involve a fresh prime since the index of any 3,5 product is below 15/8. Removing any one prime power therefore leaves a divisor sum above 36, and the excess of the next extension exceeds 36. For positive D the simpler monotonicity of the index rules out a nondeficient corner.

When r fresh primes remain, let z be their lower bound and q their least actual value. Put d=max(D,0). Then

    2 = σ(N)/N + D/N ≤ (U/V) (z/(z−1))^r + d/(n z^r).

The right side also bounds the expression with z replaced by the actual q. With r>0, multiply that latter inequality by (1−1/q)^r and use (1−1/q)^r ≥ 1−r/q. Thus, whenever U<2V,

    q ≤ (2rVn + dV) / ((2V−U)n).

Every solution also has q>s/(2n−s). For D>0, nq must be deficient. For D=−36, a nondeficient nq would make the excess at nq² at least s>36, and q must have even exponent. Prime choices use trial division or FLINT's is_prime. If the upper bound is unavailable or the final-prime interval is too wide, the search instead splits one free exponent into its minimum and all allowed larger values. These branches are disjoint and exhaustive. No depth or magnitude cutoff accepts a box.

## Audit of the previous sector

I reviewed [sector.md](sector.md), its digit lifts and the two deficiency classifiers. I found no gap in the stated exact-5 result. Both the direct seed replay and the descending interval-union audit give 22 support seeds, minimum relative width 436/585. The independent exceptional-deficiency checker visits 4,489 boxes and 516 final prime choices, with no hits. In particular the gap estimate for the scaled 45 digits after a factor r^b uses all the earlier proper-45 layers of total 33σ(r^{j−1}) before scale r^j. The possibly large missing weights 45r^i are inserted only after these layers, when they fit. The argument remains an ordinary computational proof.

Run with the project Python environment containing python-flint. The script writes auditfive.json after verifying that all hit lists are empty. The proof of the bounds is ordinary mathematics and the traversal is not verified in Lean.

## Completed replay

All 64 hit lists were empty. The saved JSON rows agree exactly with the log. Across the three families the run visited 72,674,179 recursive nodes, counting separate traversals for separate target values. The node counts by rank are below.

| Family | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Odd b, positive D | 27 | 1,243 | 96,562 | — | — |
| Odd b, D=−36 | 1 | 1 | 2 | 51 | 5,041 |
| Even b, positive D | 228 | 4,045 | 207,197 | 72,359,781 | — |

## Review of the varying-exponent arguments

[auditfive_seeds.py](auditfive_seeds.py) independently obtains all proper divisors by trial division, merges subset-sum intervals in descending weight order, and compares actual set differences against the stated new layer. All 30 seeds and 90 one-prime lifts pass. The minimum width ratios are 11882/15075 for b=2 and 62416/75375 for b=3. All seed holes agree with fiveeven.starts() for b=2. The only multiple of six missing below the interval for b=3 is 36, and only for p=29 or p≥37 among the 15 eligible third primes. The cutoff begins at 71. For M=mv, scaling any new divisor d by v still gives a new divisor, since vd dividing M would imply d divides m, with the one exception d=m giving M itself, previously excluded. Thus the first lift supplies the required list at arbitrary powers.

In fiveeven.search the caller groups increasing targets by odd parity, multiples of four and residues two modulo four. Filtering preserves these properties. For odd targets the divisor sum is odd, forcing all exponents even. For multiples of four it is twice an odd integer, so an odd open exponent at r≡3 (mod 4) or alongside an already even fixed divisor sum is impossible. In all classes an odd exponent implies r+1 divides the divisor sum. Its gcd with twice the minimum product must divide the target. Moving to even exponents by testing r^a modulo r+1 is exact since r≥3. The fixed product divisible by four forces the target to be two modulo four.

With at least two fresh primes remaining, a nondeficient first extension nq already makes the next extension overshoot every seed hole because σ(nq) exceeds the largest target. With one remaining prime, σ(nq)−2nq=s−Dq cannot exceed the maximum target, since a nonnegative excess cannot decrease along divisibility. These give the two lower endpoints used by the code. The strict saturated-index upper bound and successive-prime product bound cover the remaining range. If a minimum corner is nondeficient, the explicit assertions ensure every first increase overshoots, while the corner is checked by subset sum if it matches. Only completed pass rows count, with assertions enabled. This review does not close open rows.
