# The first failure of proper-divisor interval coverage

The covered interval is **[3, S−3]**, where $S=\sigma(m)-m$ is the sum of the proper divisors of the current deficient prefix $m$. The one-prime insertion argument passes for $p\le S-5$. It uses the overlap inequality $w+2\cdot3\le T+1$, with current total $T=S$ at the first insertion. The first failure of this sufficient test is a fresh prime $p>S-5$. At 315 this first happens at $p=307$, which is repairable. The next possible first prime, 311, leaves a genuine hole. At 1155 the first possible failed-width prime is 1151, which leaves a genuine hole. [Original insertion argument](prime_gaps.md)

For a least odd weird number every proper divisor is deficient. In the 315 or 1155 branch the anchor valuations are exact, since increasing any valuation of either anchor gives a pseudoperfect divisor. Order the remaining full prime powers by their primes and lift the covered prefix at every passing step. At a failure the factorization is $n=m\prod_{i=1}^k p_i^{a_i}$, with $p=p_1<\cdots<p_k$, all primes fresh to $m$, and arbitrary positive exponents. Every candidate must reach abundance without a nondeficient proper divisor. The calculations below exclude $k\le3$ outright, force deficiency six at $4\le k\le8$, and force $k\ge7$ when the actual excess is below $p$. For $k\ge9$ the deficiency need not be six under the proved bounds. The criteria involving a covered core apply whenever their hypotheses hold. The anchor classification covers multiples of 315 or 1155. [Least-witness reduction](PrimitiveReduction.lean) · [Anchor valuations and ratio bound](prime_gaps.md)

## A repaired step and a permanent hole

Keep the two properties from the insertion argument. Proper-divisor sums attain $[3,S-3]$, and the increasing proper divisor list $y_i$ satisfies $y_i\le 2+\sum_{h<i}y_h$. The anchors satisfy both. In addition $S\ge(309/315)m$ throughout these branches by scaling the proper divisors of the anchor. In particular $m+5\le 2S-2$ for $m\ge315$.

* **$p=S-2$**. Inserting $p$ gives the translates of $[3,S-3]$ by 0 and $p$. The intervening sums are $S-2=p$, $S-1=p+1$, and $S$, all attained. Insert $m$ next, using $m+5\le S+p$. For layer $j\ge2$ the previous total is at least $p^{j-1}S$, so the insertion of $p^j$ succeeds since $p^j+5\le p^{j-1}S$. Insert $mp^{j-1}$ next, using $m+5\le S+p$ after scaling. At every layer $j\ge1$ insert the remaining $p^j y_i$ in order. The prior weights include total $p^{j-1}(S+m)$ and the earlier $p^j y_h$. The insertion inequality follows from $y_i\le2+\sum_{h<i}y_h$ and $2p+5=2S+1\le S+m$. This proves the same interval for every positive exponent. Every inserted weight has deficit at most zero relative to the preceding total, including the exceptional first insertion $p=S-2$. Sorting cannot increase the maximum deficit, by the adjacent swap argument in the original proof. The increasing-list property also persists.
* **$p=S-4$ with $S-2$ dividing the tail as a prime**. Process $q=S-2$ first, using the repair for its entire power. If this prefix is nondeficient it represents itself and settles its multiples. Otherwise its new proper-divisor total is at least $qS$ by scaling, so the original width bound admits the entire power of $p$. Resume increasing prime order after the pair.
* **Every other failure**. The target $x=S-2$ is absent in the sums of all divisors of $m$. It is below $m$ and a sum from proper divisors would have a complement summing to two. A subset of odd divisors cannot sum to two, since at most the single divisor 1 is available below 3. Both $p$ and $S$ are odd. Either $p\ge S$, or $p=S-4$ and the only tail prime at or below $x$ is $p$. Since $x<2p$, in the latter case the only new divisor that could be used is $p$ itself. Its use would require a core sum of two. Thus $x$ stays absent through every such completion and lies in the demanded interval after inserting the first power. This hole is odd, while the actual excess throughout the anchor branches is even.

For example $m=315\cdot109=34335$ is covered, with $S=34305<m$. Both 34301 and 34303 are prime and fail the original test. With 34301 the target 34303 is missing. With 34303 it is attained by the prime itself and the repaired lift gives the full central interval. The replay checks these small targets directly. [Lean seam and permanent-hole lemmas](FirstBreakCoverage.lean) · [Exact replay](FirstBreakThree.py)

## When a missing sum can be the actual excess

Every multiple in these anchor branches has $\sigma(n)\equiv0\pmod{24}$ and $n\equiv3\pmod6$. Hence an actual excess $e=\sigma(n)-2n>0$ is $6\pmod{12}$. At a deficient covered prefix, $m\equiv S\equiv3\pmod6$ and $D=m-S\equiv6\pmod{12}$.

The full divisor sums of $m$ use a proper-divisor sum, optionally plus $m$. For a positive multiple of six through $m+S$, this gives exact coverage outside $(S,m)$. Below $S$ such a target is in the proper covered interval. Above $m$, subtracting $m$ puts the target in the proper covered interval, with the full total attained separately. For $S<e<m$, proper divisors have insufficient total and the divisor $m$ is too large. All divisors of the prefix are proper in the completion. If $e<p$, every divisor at or below $e$ divides $m$. Thus in this range the completion is weird **if and only if**

\[
 S<e<m \quad\text{or}\quad \sigma(m)<e.
\]

When $D=6$, the sole multiple of six in $(S,m)$ is $S+3=\sigma(m)/2$, divisible by four. Consequently every possible actual excess through $\sigma(m)$ has a representation, even if $e\ge p$. A weird completion must have $e\ge\sigma(m)+6=2m$. This is uniform in primes, exponents, and tail length for deficiency-six covered prefixes. In particular an excess below $p$ is excluded at any tail length when $p\le2m$.

There is also a criterion for $e<2p$. Every divisor at most $e$ outside the core equals a fresh prime $q\mid n/m$. At most one such divisor can occur in the subset. So the exact choices are a full core sum of $e$, or a full core sum of $e-q$ for some fresh $q\le e$. This excludes, for example, any target admitting two such shifts $p<q$ with $e-p,e-q\in[3,\sigma(m)-3]$ and $q-p\ge D+5$. Each shifted target is covered unless it belongs to $[S-2,m+2]$, and the difference prevents both from belonging to that interval. This last sufficient test uses only the two shifted representations and works even for $e\ge2p$. [Lean exact criteria and small-excess exclusion](FirstBreakCoverage.lean)

## Reciprocal bounds and all exponent boxes through three primes

For a nondeficient completion, saturation at every tail prime and the product inequality for $\prod_i(1-1/p_i)$ give

\[
 \frac{D}{2m}<\sum_{i=1}^k \frac1{p_i}\le\frac{k}{p}.
\]

The strict inequality holds for all finite positive exponents. At a failed width, $p>S-5\ge (309/315)m-5>8m/9$. If $k\le8$ then $D<18$, so $D=6$. Oddness now yields $p\ge m-10$. For $k\le2$ this contradicts $pD<2mk$. An excess below $p$ for $k\le6$ would force $p>e\ge2m$, also contradicting the same budget. These conclusions hold before or after applying the boundary repairs.

For $k=3$, write $p<q<r$. The reciprocal estimate gives $3/m<2/(m-10)+1/r$, hence $(m-30)r<m(m-10)<(m-30)(m+24)$. Thus all three prime offsets from $m$ are even and lie in $[-10,22]$. They are coprime to 105 because $105\mid m$ and the primes are fresh. If $m=315u$, the deficiency-six equality is $105u-104\sigma(u)=1$ and $u\equiv1\pmod{104}$. If $m=1155u$, it is $385u-384\sigma(u)=1$ and $u\equiv1\pmod{384}$. Here the anchor and cofactor are coprime. Therefore either $m=315,1155$, or $m\ge33075$.

The replay takes every offset triple and every positive exponent profile. Each recursive box has minimum exponents and a set of unfrozen exponents. A saturated deficit closes the whole box. A nonnegative minimum has a subset-sum certificate for the excess, or is perfect if its excess is zero, and the resulting representation scales to that box. Otherwise freezing a minimum exponent and raising it partition the box. The symbolic test clears denominators and checks the sign via the coefficients after replacing $m$ by $33075+t$, $t\ge0$. The two anchor runs use rational or integer arithmetic.

In symbolic certificates, the low proper digits $0,1,3,4,\ldots,m-9$ are supplied by the invariant, with high proper digits supplied by reflection in $S=m-6$. The whole core divisor $m$ can be added to either type of digit. The checker reconstructs each excess exactly as an iterated expression $d_0+p_i(d_1+p_j(\cdots))$. The number of occurrences of each prime is within its exponent, and the chain uses fewer factors than the full tail counted with multiplicity. Its layer scales are distinct divisors of the tail, none equal to the full tail. Each scaled full core divisor is then a proper divisor, and coprimality of the core and tail makes all the layers disjoint. Complementing the certificate gives a representation of the integer itself.

| Prefix range | Supports | Boxes | Deficient boxes | Nondeficient endpoints | Open |
|---|---:|---:|---:|---:|---:|
| Symbolic $m\ge33075$ | 56 | 76 | 55 | 11 | 0 |
| $m=315$ | 20 | 30 | 19 | 6 | 0 |
| $m=1155$ | 4 | 4 | 4 | 0 | 0 |

The arithmetic reductions are checked in Lean. The exponent-box and mixed-radix proof uses the independently audited ordinary exact checker. [Lean arithmetic](FirstBreakCoverage.lean) · [Replay](FirstBreakThree.py)

## Four primes when the excess is below $2p$

Suppose exactly four primes $p<q<r<s$ remain at the failed width and $e<2p$ is a hypothetical missing excess. Now $D=6$ and $e\ge2m$, so $p>m$. The reciprocal budget gives $p<4m/3$. It also forces $r<e$. If $r\ge e$, the first two primes contribute less than $2/m$, and the last two contribute at most $2/e\le1/m$.

For any $v\in\{p,q,r,s\}$ with $v\le e$, the shifted digit $e-v$ is odd and belongs to $[1,p-1]$. In this range the only possible missing odd full-core digits are $m-8,m-4,m-2,m+2$. The proper interval and its translate by $m$ cover all other odd digits, including the seam values $1,S,m$. Thus with $x=e-m$, the first three primes lie in

\[
 \{x-2,x+2,x+4,x+8\}.
\]

If $s\le e$, all four primes must be exactly this set. That case is excluded at **every** exponent profile. Put $P=(x-2)(x+2)(x+4)(x+8)$, $k=n/m$ and $T=1+3/(m-3)$. The excess identity and $e<2p<8m/3$ give

\[
 T<I(k)=T+\frac{e}{(2m-6)k}<T+\frac{2}{P}.
\]

Here $x\ge m\ge315$ and $\Delta=3x-4m$ is a multiple of three. If $\Delta\le-18$, then $T\le1+4/(x+2)$. The index at all exponents one already exceeds this upper bound plus $2/P$. If $\Delta\ge-12$, then $T\ge1+4/x$ and even the fully saturated index is below it. The remaining possibility $\Delta=-15$ gives $T=1+4/(x+1)$. With at most one exponent exceeding one, saturating that exponent still leaves the index below $T$. With at least two such exponents, keeping just two exponents equal to two and the others at one puts the index above $T+2/P$. The replay verifies these 13 strict inequalities by clearing positive denominators and checking translated polynomial coefficients at $x\ge315$. It imposes no upper bound on the core or on the exponents.

The only remaining rank-four configuration with $e<2p$ has three primes in the displayed set and $s>e$. It also satisfies $x<6m/5$. Otherwise the reciprocal sum would be at most $3/(6m/5-2)+1/(11m/5)<3/m$ for $m\ge315$. In this configuration the positive excess must therefore satisfy $2m\le e<11m/5$, with a final prime $s>e$ to an arbitrary exponent. [Lean odd-digit lemma](FirstBreakCoverage.lean) · [Exact polynomial signs](FirstBreakFourNear.py)

## An unbounded primitive abundant family with a true gap

Fix $p=631$ and $b=315p$. For each integer cutoff $R\ge631$, list the primes $q_1<q_2<\cdots$ above $R$ in the class $1\pmod5$. Let $j$ be the first index for which $n=bq_1\cdots q_j$ is abundant. The reciprocal sum diverges by Dirichlet’s theorem in its reciprocal-sum form, so $\prod_i(1+1/q_i)$ is unbounded. Since $b$ is deficient, $j$ exists and is positive. As $R\to\infty$, $j\to\infty$, since a bounded number of these primes contributes an index tending to one.

Write $I(a)=\sigma(a)/a$. Deleting $q_j$ leaves index at most two by the crossing rule. Equality is impossible. The divisor sum is divisible by four whereas twice the remaining odd integer is $2\pmod4$. Deleting any smaller new prime, including 631, reduces the index by a larger factor. Deleting one copy of a prime of the anchor reduces the index by a multiplicative factor at most $12/13$, whereas $I(n)<2(1+1/q_j)$. Hence every maximal proper divisor is deficient, and divisibility monotonicity shows that all proper divisors are deficient.

The gap $[625,630]$ persists because all new primes are at least 631 and $\sigma(315)=624$. Only 630 in this gap has the required residue $6\pmod{12}$. Yet $5\mid n$ and $\sigma(n)\equiv624\cdot2^{j+1}\not\equiv0\pmod5$, so the actual excess cannot be 630. This family refutes the claim that a persistent gap prevents primitive abundance, for tails of unbounded length. A finite primitive abundant example already has an explicit excess representation. [Known finite example](FirstGapLayers.md)

## Remaining branches

* At ranks four through eight after a failed anchor width, $D=6$ and the actual excess is at least $2m$ in every remaining candidate. Below $p$, only ranks seven and eight can occur in this range of ranks. At rank seven the remaining window is $2m\le e<p<7m/3$, with $e\equiv6\pmod{12}$. For rank eight use $p<8m/3$. The identity $e=\sigma(m)\sigma(n/m)-2n$ must put the actual excess in the window. For these windows, use the exact prime-power geometric sums in the excess equation after pruning by the saturated index.
* For $p\le e<2p$, a remaining candidate must miss all eligible prime shifts in the exact criterion. At rank four the first three primes are in the displayed palette and the fourth is larger than the excess. The next test in that branch is the exact excess equation with the fourth prime power isolated. At higher ranks use the reciprocal budget to bound how many shifts are required. For $e\ge2p$ there can be several tail-layer contributions, including scaled core divisors. The two-shift argument is still sufficient when it applies. Larger targets require additional layers or a bound forcing the actual excess into the low window.
* At rank nine and above $D\ge18$ is possible under the proved constraints. Below $p$ the central window $(S,m)$ and the window above $\sigma(m)$ both need to be tested. The permanent hole $S-2$ cannot certify a weird number in these branches. Least-witness factorizations without either anchor still need a starting core or a different argument.

Replay from the repository root with `PYTHONDONTWRITEBYTECODE=1 python3 research/erdos470/FirstBreakThree.py`, `PYTHONDONTWRITEBYTECODE=1 python3 research/erdos470/FirstBreakFourNear.py` and `python3 research/erdos470/harness.py check FirstBreakCoverage`. The exact Erdős target remains open.
