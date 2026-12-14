# A finite list of excesses for seven distinct prime factors

Subject to the earlier inputs below, every odd weird N with at most seven distinct prime factors has **exactly seven**, every proper divisor is deficient, and

    σ(N) − 2N ∈ {2, 6, 7, 11, 18, 22}.

This statement concerns all such N. It does not bound N or the exponents, and does not rule out any of the listed excesses globally. These are ordinary computer-assisted arguments. The complete theorem has no Lean certificate.

The [subsequent size check](rank36.md) excludes these candidates through 10³⁶, and square candidates through 10⁶⁰.

## Inputs and scope

Use the [six-prime exclusion](../six_distinct.md), including its published small-number input, the [factor-nine result](../seven_three_once.md), [five primes above 7](../fifth_largest7.md), and the [completed second-prime 11 and ≥13 sectors](../seven_distinct.md). Thus 9 divides N and exactly one of 5 and 7 divides N. For the 7 sector and the subsequent dominant-power extension we also use the fourth, third and second largest prime bounds linked in [sevenbranch.md](sevenbranch.md). The earlier exclusion for second prime at least 11 applies by taking a least counterexample in that sector. Lowering exponents without losing a prime preserves the second prime, and losing a prime leaves at most six. Those earlier computations are inputs, not rerun here.

Every proper divisor with fewer than seven primes is deficient. Otherwise it is weird, excluded by the six-prime input, or pseudoperfect, whose representation scales to N. In particular every prefix obtained by removing one or more full prime powers is deficient. We do not assume deficiency of a divisor that merely lowers an exponent on the same support.

## Second prime 5

By [sector.md](sector.md) and [fiveodd.md](fiveodd.md) the exponent b of 5 must be even, at least two. Let p be the third prime. Saturation at 3 and 5 gives an index below 15/8, so even five primes starting at 71 cannot suffice. For each of the 15 possible p start with 225p. The [independent seed audit](auditfive_seeds.py) checks the proper subset sums, gap two, width at least 0.78 times the seed, and the new divisors for each exponent increase. Use the interleaved lift in fiveodd.md to raise all three exponents to their actual values.

At ranks 3,4,5,6 the [deficiency checks](auditfive.md) give D at least 21,16,11,6 respectively. With k slots remaining these give 0.78D ≥ 4k, so the next prime q satisfies 2q < 0.78m at a prefix m by Dq < 2km. The fresh-prime lift of sector.md preserves coverage for all its powers. Thus the excess of N must be a missing seed sum below the central interval. Otherwise its representation complements to a representation of N. This argument uses the full exponents of N throughout.

For the small holes use the exact index search of fiveeven.py. The minimum product n divides the answer, and the fixed local sums divide its divisor sum. See auditfive.md for the parity, gcd and exponent-stride rules. For an odd target E, N must be a square by parity of the divisor sum. Thus each local sum S must admit a square root of −2E modulo S since (2√N)² ≡ −2E. A negative Jacobi symbol or a nonsquare at a tested prime divisor excludes the exponent. If E is prime and E ∤ N, then E ∤ σ(N), excluding each local sum divisible by E. For the final prime q forced to have exponent at least two, σ(nq²)−2nq² = s + q(s−Dq) must be at most E, where s=σ(n). This decreases on q>s/D. These tests only discard impossible minima or whole intervals satisfying the bound.

For p=29 and E=36 the exponent of 3 is exactly two since 9+27 represents 36. With just this restriction the original search finishes in 12,959 nodes. Independently, σ(9)=13 forces N≡8 modulo 13, a nonsquare. Exactly one exponent is odd since σ(N)≡2 modulo 4. Its prime must be a nonsquare modulo 13, excluding 29. This refined search takes 10,189 nodes.

The surviving pairs for rank seven in this sector are as follows. The last two exclusions of 11 used five11.py with 3500000 nodes for p=29 and 15000000 for p=23. Their completed searches used 1,637,373 and 6,520,313 boxes respectively. Both also passed the experimental two-prime filter, which is unnecessary for the result.

| p | possible excesses |
|---|---|
| 11 | 2, 7, 22 |
| 13 | 2 |
| 17, 19 | 2, 7, 11 |
| 23, 29 | 2, 22 |
| 31 | 2 |

The row p=31 uses a further check after the original eight-value reduction and the resulting primitivity proof. With E=22, the prime 11 is absent, so 11 cannot divide any local divisor sum. The [two-prime sieve](sevennew.md) with this exclusion and the starting powers 9, 25 and 31 visits 7,703,284 boxes and excludes 22. This uses the ranked prime floors in both sectors. Run fivefresh.py 12000000 31,22 and compare fivefresh22.log. The earlier manifest describes the state before this refinement.

In particular a square must have p in {11,17,19}. For excess 7 its exponent of 5 is at least ten. If p=11 then its exponent of 11 is also at least ten. In that case the exponent of 3 is exactly two, since increasing it to four makes the three-prime prefix abundant. With m=9·55^10 the ratio σ(m)/(2m−σ(m)) exceeds 142. The next prime must exceed this ratio to preserve deficiency and therefore is at least 149. Consequently N ≥ 755736415537576868209706561806640625 in that subcase. For excess 11 the exponent of 3 is two or at least sixteen. These local tests are in squarefloors.py, using factorization of the small geometric sums and the same square condition.

## Second prime 7

The [49-pair computation](sevenbranch.md) leaves 15 possible pairs with excess in {2,6,14,18,26}. To apply its proof to every N, run sevenlast.py. At the six-prime prefix this also excludes D=2 and D=3 in all 49 strata, in 463,746 and 101,950 nodes respectively. Hence D≥4 there. The paired width test 1.74D ≥ 6k now holds at every fresh insertion, including the last. The earlier proof's exceptional step requiring minimality is never needed. The signed sieve tests equality for the entire number and requires only that a nondeficient minimum cannot have a larger extension with one of the small target excesses.

## Primitivity

If a proper divisor is nondeficient it must itself be weird and have the same seven prime factors. On multiplying any such divisor by a prime l, the excess is multiplied by l and increased by the divisor sum of the part coprime to l. That part has six distinct prime factors, so the increase alone exceeds 26. Further multiplications only increase the excess, contradicting the list. Thus every proper divisor is deficient.

## A further restriction on the largest prime power

By [dominant7.md](dominant7.md), if any exact prime power exceeds its complementary factor, its base exceeds one billion, its exponent is at least 121 and N exceeds 5·10^2177. This additional conclusion uses the ranked prime bounds in both sectors.

## Replay

Use the project Python with python-flint and assertions enabled. The baseline commands are fiveodd.py, auditfive.py, auditfive_seeds.py, fiveeven.py 200000, five_extend.py, fivesquare.py 2000000, five36check.py, five36.py 5000000 29,7,36, fivebound.py 2000000 23,7,7 and sevenlast.py. Use the saved fiveeven2.log as the baseline input to the extension and square scripts. The completed lower-rank fivebound.py rows use a 3000000 budget and targets 23,6,2 23,6,22 19,6,2. The sevenbranch.md replays and sevenbranch_audit.py cover the other sector. Run reconcile470.py to check the partition and file digests against rank7-manifest.json. The digests identify files at reconciliation time. They do not independently establish how older logs were generated. Open or interrupted rows never certify exclusions.

## Refined small excesses

The original eight-value list followed from the two sectors above. The [subsequent exact searches](sevennew.md) eliminate 14 and 26 and further restrict the remaining pairs. These refinements apply after primitivity has been deduced using the original list. The opening statement includes the refinements.

With 7 present the remaining third prime, fourth prime and possible excesses are

    11 19 [2, 6]
    11 23 [2, 6]
    11 29 [6]
    13 19 [2, 6, 18]
    13 23 [2, 6]
    17 19 [2, 6]

Use sevennewaudit.py to reconcile the supplied search logs. A row remaining here is an open necessary condition.

## Nearly balanced powers

The [small quotient result](quotient.md) also applies to these squares. For each exact power Q=p^a with p≤10⁷ or a≤40, the complementary factor m satisfies 2m>103Q. The extension beyond p=10⁷ uses the ranked prime bounds. The general result for p≤10⁷ does not use this seven-prime argument.
