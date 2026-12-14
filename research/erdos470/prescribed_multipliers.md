# Isolating a weird number from all its small multiples

Fix a weird integer $n$ of either parity. Write $S=\sigma(n)$, let $n-g$ be its largest proper-divisor subset sum below $n$, and set $\alpha=g/S>0$. For every sufficiently large dyadic integer $P$ there is a squarefree $h$, containing only primes at least $P$, such that $nh$ is weird and **$knh$ is pseudoperfect for every integer $2\le k<P$**. The multiplication preserves the exponent at every prime below $P$. Moreover $\log(nh)\asymp_n P^{1+\alpha}$. The proof is ordinary mathematics using the existing prime-band interval. It requires no conjecture about prime gaps.

Take consecutive primes starting at $P$ and stop immediately before the first prime $x$ at which the multiplier index reaches or exceeds $1+\alpha$. If $t=I(h)-1$, then
\[
  0<\alpha-t\le (1+\alpha)/x .
\]
The quantitative Mertens product formula for $\prod(1+1/p)$ gives $\log x=(1+\alpha)\log P+O_n(1)$: divide the two products $c(\log y+O(1))$ at $x$ and $P$, using the bounded overshoot above. The prime number theorem gives $\log(nh)\sim x$, since $x/P\to\infty$. Meanwhile $\alpha<1/2$, so $2P<x<P^2$ eventually. The strict lower side of the [multiplier threshold](sharp_flip.md) makes $nh$ weird. Its nearest undershoot is exactly $hg-S(\sigma(h)-h)$: no old undershoot can be smaller than $g$, and all the lower weights can be added to the scaled best old sum. In particular its new parameter is $(\alpha-t)/I(h)>0$ and tends to zero.

For any prime $p<P$, one has $I(np)/I(n)\ge1+1/P$ for large $P$, uniformly in $p$. Fresh $p$ gives $1+1/p$. The finitely many $p^a\parallel n$ give $1+1/(p\sigma(p^a))$, also at least $1+1/P$ eventually. In all cases this ratio is at most $3/2$. Thus
\[
 t-\frac{pg}{\sigma(np)}
   =t-\alpha\frac{I(n)}{I(np)}
   \ge\frac{\alpha}{P+1}-\frac{1+\alpha}{x}
   \gg_n 1/P .
\]

Write $T_h=\sigma(h)-h$. The complete band $[P,2P)$ and the bound $x<P^2$ give an interval $[R,T_h-R]$ in the proper divisor sums of $h$, with $R\le P^6$, by the [interval construction and lifting proof](sharp_flip.md). The band product alone is at least $P^{P^{15/16}}$ for large $P$, hence $R/h=o(1/P)$. For every $d\mid np$, use the interval scaled by $d$. All lists consist of distinct proper divisors of $nph$ with proper $h$ component, by coprimality. Their sums attain every integer in $[R\sigma(np),(T_h-R)\sigma(np)]$: the first interval has width larger than $nP$, so all subsequent translates at step $d\le nP$ touch or overlap. By the preceding displayed bound and $pg/\sigma(np)\ge2\alpha/3$, the target $hpg$ lies inside. Add a disjoint subset of multiples of $hp$ summing to $hp(n-g)$, using the original best subset at $n$. This represents $nph$. Any integer $2\le k<P$ is a multiple of a prime $p<P$, so pseudoperfectness transfers.

## Consequences for the existence question

* Given any finite list of multipliers greater than one, odd weird existence is equivalent to existence of a single odd weird number whose multiples by every member of the list are pseudoperfect. The witnesses for different lists can differ. For any one fixed list, a nonempty set of such witnesses has positive lower natural density: the [weirdness-preserving multiplier count](density.md) supplies positive density, and each prescribed pseudoperfect multiple remains pseudoperfect after scaling. The pinned Lean kernel checks the explicit lower bound and its consequence for any fixed list. [Counting theorem and axiom audit](PrimeFlipDensity.lean)
* If an odd weird number exists, for each $\varepsilon>0$ there are arbitrarily large odd weird $w$ with $kw$ pseudoperfect for every $2\le k\le(\log w)^{1-\varepsilon}$. For $0<\varepsilon<1$, first use the construction to obtain a fixed base whose new parameter $\alpha'$ has $1/(1+\alpha')>1-\varepsilon$. Apply the size estimate at that base as $P$ tends to infinity.
* At the least odd weird base $n$, every nondeficient divisor of $nh$ in this construction is divisible by $n$. Indeed each proper $d\mid n$ is deficient. Its fractional slack $2/I(d)-1$ exceeds $\alpha$ by the [scaled undershoot inequality](sharp_flip.md). Thus $dh$ is deficient. As $h$ is coprime to $n$, every divisor that omits part of $n$ divides one of these deficient integers. The least base can therefore be recovered as the unique primitive abundant divisor of the constructed number.

The [fixed-cofactor proof](small_prime_profile_crossing.md) gives a different restriction on the auxiliary factorization at 3, 5 and 7, with [exact row checks at 11 and 13](prime_row_screen.md). The consecutive-prime proof here applies to every finite list, but takes a variable number of auxiliary primes. Neither proof shows the simultaneous crossing impossible at odd parity. Even weird numbers satisfy the same consecutive-prime conclusion.

The small multipliers $2,3,5,7$ already flip the even weird number 70. Excess 4 is missing at 70, while the representations of the excesses at the four multiples are $56=1+20+35$, $156=21+30+105$, $44=2+7+35$, and $46=1+10+35$, respectively. Thus an argument for excluding all four flips must use oddness or a separate condition unavailable at 70.
