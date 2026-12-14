# Seven prime factors with 9 and 7 present and 5 absent

Consider an odd weird number N all of whose proper divisors are deficient, with support
3,7,p,r,t,u,v in strictly increasing order, 9 dividing N, r≥19, t≥29, u≥47, v≥53.
There is no size or exponent cutoff. The following are ordinary arguments with exact computational subclaims, without Lean verification.

* N is not a square.
* The only remaining (p,r) pairs and possible excesses E=σ(N)−2N are in this table. Inclusion is only a necessary condition.

| p | r | E |
|---|---|---|
|11|19,23|2,6|
|11|29,31,37,41,43,47|2,6,26|
|13|19,23,29,31|2,6,18|
|17|19,23|2,6,14|
|19|23|2,6,14,18|

For p=13 the preliminary target 36 is impossible. If 3 occurs exactly twice then 13=σ(9) divides both N and σ(N), hence 13 divides E. Otherwise 36=9+27 is represented.

For the application to a minimal counterexample, see the existing [six-prime](../six_distinct.md), [three-once](../seven_three_once.md), [fourth](../fourth_largest17.md), [third](../third_largest23.md), and [large-prime](../symbolic_prime.md) inputs. The result above states the hypotheses explicitly so it can be used without asserting those computations anew. In particular minimality within a sector alone would not justify assuming every proper divisor deficient.

## Reducing to very small excess

Saturate the factor for each prime l at l/(l−1). The product 7/4 times the five factors for p,r,t,u,v must exceed two, even when the last three are as small as permitted. Increasing p or r only decreases the resulting bound. This gives 49 pairs. With 3 and 7 individually desaturated by their missing factors 1−l^(−a−1) it also gives necessary minimum exponents x and y, including the requirement x≥2. See strata() in [sevenbranch_exact.py](sevenbranch_exact.py).

For a prefix m write T=σ(m)−m, D=m−T. The proper divisors have subset sums between 0 and T. For each pair the seed m=3^min(x,3)·7pr has a covered central interval [c,T−c] of integer length W=T−2c+1≥0.75m, with 1≤c≤46. The original bitset assertion checks only 0.74m. The [independent interval audit](../constructive/rank7_audit.py) checks the stronger bound on all 49 seeds, with minimum ratio 137236/169911. The 0.74 estimates below suffice for raising existing powers because the actual width ratio cannot decrease. Consecutive sums differ by at most three. Record all missing positive sums below c. [sevenbranch_seed.py](sevenbranch_seed.py) computes them by bitset, and bounds gaps by inserting sorted weights d using the maximum of d minus the preceding total. This bound follows by adjoining a translated copy of the preceding set. The union of low holes is 2,5,6,14,15,18,23,26,27,36,42,45.

Raise seed exponents freely. For each seed factor l^a let C=m/l^a and G be the calculated gap bound for proper C digits. Check lG≤0.74C and lT(C)≥0.26C. In a larger prefix M=Cz·l^b with b≥a and l coprime to Cz, z times the proper C digits are among the proper Cz digits. All additional proper digits are ≤zC divided by the least prime of C, hence ≤zT(C). They preserve the gap bound zG. To raise b by one, adjoin these proper Cz digits at scale l^(b+1). The gap is at most 0.74M, so translates of the central interval join. Its new length is at least 0.74M + l^(b+1)zT(C) ≥ M, allowing the remaining weight M. These are exactly the new proper divisors. The endpoint c stays fixed, W/M cannot decrease under divisibility, the lower fringe persists, and the upper fringe follows by complement. Hence the gap bound three persists.

For a fresh prime q with 3q≤m+W and deficient m, all powers are allowed by the [paired layer argument](../deficient_perfect_anchor.md). Indeed proper digits at mq^j consist of all m divisors and q times the preceding proper digits at mq^(j−1). Each run of preceding sums has length at least two because 1 is a weight. If 3q≤W the unshifted translates join and the additional shift by m fits since qT≥m. Otherwise q≤(m+W)/3≤W and m−q<m−W/3≤W by W≥3m/4. The original 0.74 estimate alone does not imply the second inequality. The [Lean proof](../constructive/Rank7.lean) checks this insertion and the all-power induction. For adjacent preceding digits the offsets 0,q,m,m+q join. Between runs the difference is at most 3q≤m+W. Thus coverage, the old lower fringe and gap bound persist for every power, keeping m fixed in the width test.

If k fresh primes remain, abundance forces Dq<2km for the least q, by bounding the product of (1−1/l) below by one minus their reciprocal sum. Thus 1.74D≥6k suffices. At ranks four, five and six, [the signed sieve](sevenbranch_exact.py) excludes respectively D=1..10, D=1..6 and D=1, leaving only D=2,3 at rank six to consider when 3q>m+W. Here Dq<2m implies Dq≤2m−D because D divides 2m. So mq is nondeficient, forcing N=mq. Then E=2m−D−Dq<T−c since q>0.58m, c≤46 and m≥9·7·11·19. Therefore E is represented by proper m digits unless among the recorded holes. On the paths with every width test successful, E≤T(N)−c because N≥c. Again E must be among the holes, since a representation of E complements to one of N.

## Exact signed sieve

For σ(n)=2n+e, odd e forces every exponent even by parity. The free powers begin at their allowed minima and increase by two in this case, otherwise by one. At each box let n,s be minimum product and divisor sum on the current support. Let U/V be the saturated index on free powers times the fixed index. With F the product of fixed local divisor sums, gcd(2n,F) divides e, and if 4 divides F then e≡2 modulo four. A nondeficient corner is tested for equality if complete, then pruned. Increasing an exponent from b to b+1 at l multiplies the old excess by l and adds the divisor sum of the cofactor, larger than all positive targets. Adding a fresh prime has the same formula with b=0. Deficient targets have only deficient divisors.

Write L=max(0,−min e). An upper index completed with the smallest allowed remaining primes plus L divided by the minimum completed product must be at least two. With k remaining primes and 2V>U, the least remaining prime q satisfies

    q(2V−U)n ≤ 2kVn + LV.

Indeed the index before those k primes is at least (2−L/(nq)) times the product of 1−1/l, hence at least 2−2k/q−L/(nq). For d=2n−s>0 and more than one missing prime, nq must be deficient, so q>s/d. The same holds for a final negative target. At the last prime with positive targets, s−dq≤max e is necessary. Enumerate eligible primes within these bounds or partition a free power into its minimum and strict successors. The replay reports exhausted budgets or wide ranges as open, and equality as a check, never success.

The extra [square sieve](sevenbranch_norm.py) uses (2√N)²≡−2e modulo every divisor of each exact local divisor sum. A Jacobi symbol −1 or a nonsquare modulo a tested prime divisor excludes that exponent. Test these and the gcd condition even before splitting a power, skipping only failed minima. For example σ(19²)=3·127 and −30 is a nonsquare modulo 127, eliminating an especially wide e=15 branch.

## Replay

Use Python with python-flint, assertions enabled, from this directory.

    for k in 4 5 6; do python -B sevenbranch_exact.py "$k"; done
    python -B sevenbranch_solve.py 1 7 3000000
    python -B sevenbranch_norm.py
    python -B sevenbranch_solve.py 0 7 500000
    python -B sevenbranch_even.py

The three deficiency runs terminate after 204, 4,941 and 27,272 nodes. The [odd run](sevenbranch_odd.log) closes 45 pairs, and [the norm replay](sevenbranch_norm2.log) closes all seven odd targets across its four remaining pairs. The [even run](sevenbranch_even.log) closes 31 pairs. The [even refinement](sevenbranch_even.py) checks gcd and mod-four conditions at each proposed local minimum, and restricts an open power of q to even exponents if gcd(2n,F(q+1)) divides no target. Indeed q+1 divides its divisor sum for every odd exponent. It [clears](sevenbranch_even2.log) (13,37), (11,59) and (11,53), leaving 15 pairs. Unfinished rows are not used as evidence of exclusion.

[The audit](sevenbranch_audit.py) reconstructs the 49 central intervals and fringe holes by trial-division divisor lists and integer interval merging, checks the outer p cutoff at 31 and prints the remaining pairs from the supplied logs. It does not independently verify the signed sieve. Run it with the archived log names unchanged, using python -B sevenbranch_audit.py.
