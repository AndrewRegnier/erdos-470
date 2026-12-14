# A uniform count of prime bases with smooth geometric sums

For a set $S$ of $s\ge1$ primes, call a prime $p$ eligible if $G_\ell(p)=1+\cdots+p^{\ell-1}$ has all its prime factors in $S$ for some prime length $\ell$. For $B\ge3$,
\[
 \#\{B\le p<2B:p\text{ eligible}\}\ll_s (1+\log B)^{2s+3},
 \qquad
 \sum_{p\ge B\ {\rm eligible}}\frac1p\ll_s\frac{(1+\log B)^{2s+3}}{B}.
\]
The constants are effective and independent of the sizes of the primes in $S$. Consequently **the number of distinct primes dividing $\sigma(n)$ tends to infinity with the least prime factor of an abundant integer**. For every $p^a\parallel n$, an arbitrary prime divisor $\ell$ of $a+1$ makes $G_\ell(p)$ divide $\sigma(n)$. Abundance implies $\sum_{p\mid n}1/p>1/2$. This conclusion needs no primitivity, no prescribed excess, and no hypothesis about the factorization of $n+1$.

## How many small bases can involve the largest prime?

Fix $D=2s+3$, let $R=\max S$, $X=\log R$, and assume $R$ sufficiently large in terms of $s$. There are at most $s$ different odd primes $p\le\exp(X^{1/D})$ with a full geometric sum $G_m(p)$ supported on $S$ and divisible by $R$. Here $m\ge2$ can be composite.

Write $G_m(p)=\prod_{z\in S}z^{b_z}$. The product-minus-one
\[
 1-\frac{(p-1)\prod z^{b_z}}{p^m}=p^{-m}
\]
is nonzero. Matveev's real rational bound, in at most $s+2$ logarithms, shows that $Y=m\log p$ satisfies
\[
 Y\le C_s(1+\log p)^2(1+X)^s(1+\log(2Y)).
\]
Indeed each $b_z\le Y/\log2$, $m\le Y$, and the rational heights are bounded by the displayed logarithms. Terms of exponent zero may be omitted. This bounds $Y,m,b_z$ by a polynomial in $X$ with effective coefficients depending only on $s$; use $1+\log(2Y)\le3\sqrt Y$ for $Y\ge2$. [Matveev in product form, Theorem 9.4](https://doi.org/10.4007/annals.2006.163.969)

If $s+1$ distinct bases $p_i$ qualify, their vectors $(b_{iz})_{z\in S}$ have an integral dependence $c\ne0$ with coefficients bounded polynomially in $X$. Select independent rows and columns of full rank and use signed minors to express one further vector; minors have size at most $s!(\max b_{iz})^s$. Thus
\[
 T=\prod_i\left(\frac{p_i^{m_i}}{p_i-1}\right)^{c_i}
   =\prod_i\left(1+\frac1{(p_i-1)G_{m_i}(p_i)}\right)^{c_i}.
\]
The largest $p_i$ with $c_i\ne0$ has nonzero valuation in $T$, since all active denominators are smaller than that prime. The [integer cross-product lemma](RepunitLeadingProduct.lean) checks this noncancellation with the pinned kernel. The second expression gives $|T-1|\ll_s \mathrm{poly}_s(X)e^{-X}$ for sufficiently large $X$. Apply Matveev a second time to the first expression with bases $p_i,p_i-1$, coefficients $m_i c_i,-c_i$. The coefficient logarithm is $O_s(\log X)$ and all heights are at most $X^{1/D}$. This gives $-\log|T-1|\ll_s X^{(2s+2)/D}(1+\log X)$. Its exponent on $X$ is less than one, contradicting the preceding upper bound on $|T-1|$ for effectively large $R$. In particular the same small-base conclusion holds up to $(\log R)^2$ after adjusting the threshold.

## Counting one dyadic interval

Assign each eligible $p$ one witnessing length, then let $z$ be the largest prime actually dividing its witnessing sum. For $2B\le\exp((\log z)^{1/D})$ and $z$ above the effective threshold, the preceding result applied to the allowed subset $S_{\le z}$ gives at most $s$ such bases. The same proof uses the common exponent $D=2s+3$ for all smaller ranks. In the other case $\log z\ll_s(1+\log B)^D$. Hence $\sum_{r\in S_{\le z}}\omega(r-1)\ll_s(1+\log B)^D$.

For long lengths, the earlier root-packing proof gives at most one base in the interval for each assigned pair of divisor-sum prime and length, hence at most this last sum. Its thresholds are effective; $128s^2$ suffices for a long length. For each shorter length, $G_\ell(p)\le2(2B)^{\ell-1}$. There are at most $O_s((1+\log B)^s)$ possible exponent vectors in $S_{\le z}$, and each vector gives at most one base by monotonicity. Sum over at most $s$ choices of $z$ to obtain the count. Summing over $[2^iB,2^{i+1}B)$ proves the reciprocal bound. [Root-packing proof including repeated prime factors](smooth_length_escape.md)

## An effective gap around abundancy two

Fix $s,K$. Consider odd squares in which all but at most $K$ full prime powers have their divisor sums collectively supported on at most $s$ unspecified primes. There is an effectively computable $\delta_{s,K}>0$ such that **every one** satisfies
\[
                    |\sigma(n)/n-2|\ge\delta_{s,K}.
\]
A second version allows arbitrary odd integers with no perfect divisor, provided every exponent-one factor is among the $K$ unrestricted full powers. Both conclusions allow prime powers arbitrarily large and contain no numerical cutoff on the allowed divisor-sum primes.

First, when there are only $K$ full powers in all, compactify each coordinate by allowing a prime tending to infinity (limiting factor 1) and an exponent at a fixed prime tending to infinity (limiting factor $p/(p-1)$). Fixed primes at distinct positions stay distinct. For squares every possible limiting product has odd numerator before reduction, ruling out equality with two. In the second version, if any fixed prime is saturated, the largest such prime cannot divide any denominator $p_i-1$ of a saturated factor, or any fixed exact prime base. It cannot divide 2 either, precluding equality. With no saturated factor, equality would give a finite perfect core dividing the integers along that subsequence, contrary to hypothesis. The same reasoning works with an additional fixed odd core of the indicated type, coprime to the free coordinates. [Kernel-checked square parity lemma](SquareIndexLimit.lean) · [Mixed saturated-index lemma](SaturatedIndex.lean)

These are effective gaps. At stage $N$ enumerate fixed primes through $N$ and exact exponents through $N$, intervals from $I(p^N)$ to $p/(p-1)$ for larger exponents, and the interval $[1,(N+1)/N]$ for primes above $N$. Restrict exponents to even values in the square version, respect distinctness at fixed primes, and discard any box whose fixed data already forces a perfect divisor in the second version. The widths tend uniformly to zero for a fixed number of factors. If intervals could still contain 2 for arbitrarily large $N$, pass to a subsequence fixing each finite prime/exponent coordinate or sending it to infinity. The limiting product would be 2, which the preceding argument excludes. In the no-perfect-divisor version an exact limiting perfect core is eventually present in the fixed data. Hence some finite stage gives the gap by rational endpoints. This establishes the base $s=0$. When all $s$ allowed primes are effectively bounded, the [higher-power finiteness theorem](fixed_sigma_support.md) supplies an effectively finite list of cores. The remaining $K$ coordinates use the same argument.

For the induction, take the *largest actually used* divisor-sum prime $R$ in the restricted coordinates, and set $B=(\log R)^2$. For large enough $R$, at most $s$ bases $p\le B$ in those coordinates have local sum divisible by $R$, by the two-logarithm-bounds argument above. Move these bases to the unrestricted coordinates. Delete all remaining restricted powers whose local sum is divisible by $R$; their bases exceed $B$. Each such base has an eligible prime length dividing its actual length. By the uniform reciprocal bound their total saturated index is at most $1+o_s(1)$ effectively. (The earlier bound with $W(S)$ also suffices at this specific $B$.) The retained divisor has parameters $(s-1,K+s)$ and still has no perfect divisor when that hypothesis is used.

Apply the induction gap to the retained divisor. If its index is above two, restoring the deleted factors only increases it. If below, a product of index at most $2-\delta_{s-1,K+s}$ and the tail $1+o_s(1)$ remains below $2-\delta_{s-1,K+s}/2$ for effectively large $R$ (decrease the gap to at most $1/2$ if needed). All smaller $R$ were dealt with by the finite-core argument, completing the induction.

For each fixed positive odd excess $e$ and fixed $s$, **there are only effectively finitely many odd $n$ with $\sigma(n)=2n+e$ and $\omega(\sigma(n))\le s$**, since $n$ is a square and $n\le e/\delta_{s,0}$. At arbitrary fixed positive excess the same finiteness holds for odd weird $n$ with both $\omega(\sigma(n))$ and the number of exponent-one primes bounded. In particular an upper bound on $v_2(\sigma(n))$ suffices for the latter condition; it is automatically one at positive excess divisible by four. For excess three this includes *all* divisor sums with two distinct primes, permitting both multiplicities to vary. The proof gives no feasible enumeration of this finite set. Unbounded divisor-sum support and, at even excess, unbounded numbers of exponent-one factors are genuine remainders.

## The growth rate forced by rough abundance

Let $P$ be the least prime factor of an abundant integer $n$. Uniformly as $P\to\infty$,
\[
 \boxed{\displaystyle\omega(\sigma(n))\ \ge\ (1/2-o(1))\frac{\log P}{\log\log P}.}
\]
Here the dependence on the support size in the preceding estimate matters. The constants denoted $C$ in this paragraph are absolute and effective.

For a bin $[y,2y)$ put $U=1+\log(2y)$ and for the largest used prime $z$ put $V=1+\log z$. If more than $s$ bases through $2y$ give a geometric sum divisible by $z$ and supported in $S_{\le z}$, repeat the two applications of Matveev without a cutoff on $z$. The rational-field constant with at most $2s+2$ logarithms is at most $\exp(Cs)$. In the first application $Y=m\log p$ satisfies $Y\le e^{Cs}U^2V^s(1+\log(2Y))$, so $\log(2Y)\le C[s(1+\log V)+\log U]$. The logarithm of the largest coefficient in the second application, including the lengths and the minors, is at most $C[s^2(1+\log V)+s\log U]$. If the upper bound for $|\log T|$ is too large to imply $|T-1|\le2|\log T|$, then $\log z$ itself is at most the logarithm of twice the sum of the absolute relation coefficients. Otherwise compare the upper and lower bounds for $|T-1|$ as above. Both alternatives yield
\[
 V\le A(1+\log V),\qquad A=e^{Cs}U^{2s+2}(1+\log U).
\]
Increasing $C$ if necessary, monotonicity of $v/(1+\log v)$ for $v>1$ gives $V\le 4A\log(2A)\le e^{C's}U^{2s+2}(1+\log U)^2$.

For long lengths the root packing therefore gives at most $e^{Cs}U^{2s+2}(1+\log U)^2$ bases in the bin after summing over $z$. Levels with at most $s$ small bases cost at most $s^2$ in total. For $\ell<128s^2$, the sum of multiplicities in a witnessing geometric sum is at most $C s^2 U$. The number of exponent vectors of total degree at most this bound is at most $(C' s U)^s$ by the binomial coefficient formula. Including all short lengths costs at most a further $128s^2$. When $s\le U$ the long-length bound absorbs this contribution as well.

Suppose $s\le(1/2-\epsilon)\log P/\log\log P$ for fixed $0<\epsilon<1/2$. For all $y\ge P$ and sufficiently large $P$, monotonicity of $\log y/\log\log y$ and the preceding explicit dependence give a bin count at most $y^{1-\epsilon}$. Indeed its logarithm is at most $(2s+2)\log U+O(s+\log(1+\log U))$, with an absolute implied constant. Summing reciprocal weights on dyadic bins above $P$ gives at most $P^{-\epsilon}/(1-2^{-\epsilon})$, eventually smaller than the $1/2$ required for abundance. This proves the stated growth rate.

## Consequence at the least-witness root

For fixed $s,K$, one can effectively enumerate **all odd primitive abundant integers** with at most $s$ distinct primes in the divisor sum and at most $K$ exponent-one prime factors, where primitive means all proper divisors deficient. For a primitive abundant square the exponent-one bound is automatic. Such an integer has no perfect divisor. The index-gap theorem gives $I(n)\ge2+\delta_{s,K}$. For every $p^a\parallel n$, deficiency of $n/p$ gives
\[
 I(n)=I(n/p)\left(1+\frac1{p+\cdots+p^a}\right)
       < 2+\frac2{p^a}.
\]
Hence every full power is below $2/\delta_{s,K}$ and there are only effectively finitely many possible integers. This consequence has no fixed-excess hypothesis. Its bound is theoretical; no such enumeration at unrestricted $s,K$ has been performed.

## Using the next prime at a deficient prefix

Let $m$ be deficient, $D=2m-\sigma(m)>0$, and let $h$ be coprime to $m$ with least prime factor at least $P$. If $\omega(\sigma(h))\le s$, write $R_s(P)=C_s(1+\log P)^{2s+3}/P$ with the effective uniform constant above. For $R_s(P)<1$,
\[
 I(mh)\le\frac{I(m)}{1-R_s(P)}.
\]
It follows that $R_s(P)\le D/(2m)$ excludes abundance for **all** such tails, with unrestricted exponents and numbers of tail primes. For fixed $m$, abundance as $P\to\infty$ forces $\omega(\sigma(h))\ge(1/2-o(1))\log P/\log\log P$: the quantitative argument applies unchanged with the fixed positive reciprocal-mass threshold $D/(2m)$ in place of $1/2$. This supplies a first-prime-gap exclusion when there is control on divisor-sum support.

Likewise, for a fixed weird $w$ with closest undershoot $g>0$, pseudoperfectness of $wh$ requires $I(h)-1\ge g/\sigma(w)$ for coprime $h$. The same growth rate is forced on $\omega(\sigma(h))$ along any sequence of such pseudoperfect multiples with arbitrarily rough multipliers. At fixed rank all sufficiently rough multipliers preserve weirdness. [Multiplier threshold and its hypotheses](sharp_flip.md)

For the remaining primitive case with unboundedly many exponent-one factors, a [necessary rational infinite product](successor_index_limit.md) survives the same prime-support decomposition.
