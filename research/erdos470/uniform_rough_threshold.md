# A uniform threshold for every rough multiplier

Write $I(v)=\sigma(v)/v$. Among sums of reciprocals of distinct divisors $d>1$ of $v$, let $1-\gamma(v)$ be the greatest sum at most one. Thus $v$ is pseudoperfect exactly when $\gamma(v)=0$. Write $F(v)=I(v)+\gamma(v)$. For deficient $v$, $F(v)=2$.

Fix any weird $w$. For **every** positive integer $k$ whose prime factors exceed $B>P^+(w)$, if $wk$ remains weird, then
\[
 I(wk)\le F(w)+O_w(B^{-1/3}).
\]
Conversely $I(wk)<F(w)$ always preserves weirdness. These bounds allow arbitrary exponents, gaps, and prime counts. In particular the abundancy ratios of rough multipliers which flip a fixed base have a uniform transition window shrinking to its sharp threshold. The [consecutive-prime construction](sharp_flip.md) already shows that the threshold is approached from above. For a given multiplier the region within the error above the threshold remains open.

## A thinner band suffices

For sufficiently large dyadic $P$, take a band with $d>100P^{2/3}$ distinct prime divisors in $[P,2P)$ and let $M$ contain their full powers. The following modifies the [band digit argument](rough_pair_digits.md). It gives a radius $R\le P^{15}$, interval width initially exceeding $4P^2$, and maximum gap at most $4P^2$ in the proper-divisor subset sums of $M$.

Pair disjoint consecutive primes. Their total difference is less than $P$. With $H=\lceil 4P/d\rceil\le5P/d$, at least $d/4-1$ pairs differ by at most $H$. Some even difference $h\le H$ occurs on at least $d/(5H)$ pairs for large $P$. Take $r=\lfloor d/(10H)\rfloor$ such pairs, so $r\ge d^2/(60P)$ and $r\ge h$ by the hypothesis on $d$. Reserve $h-1$ unused primes for residues. At least half the band primes remain untouched, since $H\ge4$, $r\le d/40$ and $H=o(d)$.

Use the signed product choices of degrees $1$ through $7$ on the selected pairs. For degree $j$ there are $\binom rj$ independent choices of difference $h^j$. After dividing by $h$ these give all integers through $W/h$, where $W=\sum_{j=1}^7\binom rj h^j$. Indeed, before step $h^{j-1}$ the preceding denomination $h^{j-2}$ already occurs at least $h$ times, since $\binom ri\ge r$ for $1\le i\le6<r$. The reserved units cover every residue modulo $h$, at a cost $E\le2Ph$. The seed width $W-E$ exceeds $4P^2$ for large $P$ since $r\gg P^{1/3}$ and $\binom r7\gg P^{7/3}$. Its radius is at most $E+\sum_{j=1}^7(4Pr)^j\le P^{15}$ eventually. Unique factorization keeps every divisor choice disjoint.

The same spare-prime replacements as in the band proof absorb each remaining proper divisor larger than $4P^2$. They use two primes from the untouched half, giving $\gg d^2>P$ times any fixed constant for large $P$. The bound on the maximum gap follows from the same earlier-divisor comparison. Also $M\ge P^d$ and the proper-divisor total $T\ge dM/(2P)$. For any coprime $v$ supported below $2P$, lift the band interval through the prime powers of $v$ in increasing order. The starting width far exceeds $2P\cdot4P^2$. The [interval-lifting proof](rough_pair_digits.md) gives every integer in $[R,T\sigma(v)-R]$ using the divisors with proper $M$ component.

## Summing the decreases

Put $g=v\gamma(v)$, an integer. Suppose $vM$ is not pseudoperfect. Then $v$ is not pseudoperfect and $Mg\ge M>R$. Put $L=T\sigma(v)$. Scale the best undershoot at $v$ by $M$. When $Mg>L$ use the entire disjoint lower layer, leaving $Mg-L$. When $Mg\le L-R$, the interval fills the gap exactly, which is impossible here. In the remaining case use $L-R$, leaving $Mg-L+R>0$. After normalizing,
\[
 F(vM)\le F(v)+R/(vM).
\]
There is also the unconditional opposite inequality $F(vM)\ge F(v)$. In fact for any $v\mid n$ the old reciprocal denominators form a subset of the new ones, and their additional total is $I(n)-I(v)$. Restricting any undershoot at $n$ to old denominators proves the opposite inequality. The same nesting gives $\gamma(n)\le\gamma(v)$.

To apply this, replace $B$ by the dyadic $P_0\le B<2P_0$ and take $P_0>P^+(w)$ (automatic eventually). Start at $w$ and adjoin just the bands of $k$ satisfying the count above, in increasing order. Each intermediate product divides $wk$, so pseudoperfectness anywhere would propagate to $wk$. Each retained band contributes at most $P^{15}/P^{100P^{2/3}}$ to the increase of $F$. Their sum is $o(P_0^{-1/3})$. In all discarded bands together the logarithm of the index is bounded by
\[
 \sum_{j\ge0} 200(2^jP_0)^{-1/3}=O(P_0^{-1/3})
\]
using the saturated prime-power contribution $\log(p/(p-1))\le2/P$. Multiplying the bound on the retained product by the discarded index proves the assertion. For the converse, an exact representation at $wk$ would restrict to an undershoot at $w$ with new total at least $\gamma(w)$. Abundance persists under multiplication.

## An effective finite-divisor question

For each $\varepsilon>0$, there is an effectively computable $H(\varepsilon)$ such that **every weird $n$ with $I(n)\ge2+\varepsilon$ has a weird divisor at most $H(\varepsilon)$**. This holds in either parity. Take $P_0$ a sufficiently large dyadic cutoff depending only on $\varepsilon$. Let $u$ be the part of $n$ supported below $P_0$, and truncate its exponents at $A$ to obtain $b\mid u$. If $b$ is abundant it is weird, by divisibility. Otherwise $F(b)=2$ (the perfect case already makes $n$ pseudoperfect). The ratio $I(u)/I(b)$ is at most $\prod_{p<P_0}(1-p^{-(A+1)})^{-1}$ by the geometric sum formula; choose $A$ large enough to make this as close to one as desired. Thus $I(u)-I(b)$ is small uniformly because $I(b)\le2$. By nesting, $F(u)\le2+I(u)-I(b)$. Apply the retained-band estimate starting at $u$; only positivity and failure of pseudoperfectness were used. The preceding error bounds, including the multiplicative discarded factor, give $I(n)<2+\varepsilon$ for sufficiently large $P_0,A$. Take $H(\varepsilon)=\prod_{p<P_0}p^A$. All cutoff inequalities above involve elementary powers or geometric series and can be bounded effectively.

This gives a finite test at each positive tolerance. Any nonexistence argument based on it still needs control as $\varepsilon$ decreases to zero. For the least odd weird number alone, the prime-deletion bound already controls its relative excess. Finite detection here applies also to multiples with abundant proper divisors.

The elementary [square-root band estimate](iterated_band_digits.md) gives a stronger count threshold; [two published progression theorems](dense_product_band.md) give independent proofs. At a fixed base a positive index increment forces many reciprocal divisors across several bands, giving the substantially sharper [fixed-base estimate](rough_fixed_gap.md).
