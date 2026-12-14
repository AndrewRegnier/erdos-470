# Two unrestricted last primes above the 105 anchor

Let $u$ be odd and coprime to 105. Suppose its increasing prime-power factorization satisfies the bounded-digit prefix inequalities $r\le1+29\sigma(v)$ at each new prime $r$, where $v$ is the product of the preceding exact prime powers of $u$. The case $u=1$ is allowed. Let $p<q$ be odd fresh primes, each coprime to $105u$ and larger than every prime of $u$. Then for any positive exponents $a,b$, every nondeficient integer

\[
n=105u p^a q^b
\]

is pseudoperfect. In particular this family contains no weird number, even if either of the two last primes interrupts the prefix inequalities. The covered portion $u$ can have unbounded size, number of primes and exponents. The same argument works with at most one remaining prime. One may also replace the prefix inequalities by the weaker requirement that the first prime of $u$ is at most 30 and each later prime $r$ satisfies $r\le1+T(105v)/3$, where $T(m)=\sigma(m)-m$. The original prefix inequalities are exactly complete bounded divisor-digit coverage at $H=29$. [Digit criterion](bounded_digit_density.md) · [Exact seed checker](anchor105_two_gaps.py)

## The interval invariant

For $m=105v$ with $v$ odd and coprime to 105 let $T=T(m)=\sigma(m)-m$. Say that $m$ has the interval property when its proper-divisor subset sums contain all integers in $[0,T]$ apart from possible omissions at

\[
2,14,17,\qquad T-2,T-14,T-17.
\]

Throughout this family, $T\ge87$ and $3\mid T$ since $\sigma(m)=192\sigma(v)$. Thus omitted values are separated by at least three, 0 and 1 and their reflections are attained, and all multiples of three are attained. The central interval $I=[18,T-18]$ has $W=T-35$ integers. When $v>1$, $v\ge11$ and $\sigma(v)\ge v+1$, so $T\ge87v+192\ge1149$. For all $v$ here $T/m\ge29/35$ follows from $\sigma(v)\ge v$.

Consider a lower group of divisor weights whose proper part has this interval property, and whose optional full divisor is $m$. Suppose a disjoint upper group consists of $R$ times a list of proper divisors of total $L$, with attainable sums $Q$ obeying the same property in $[0,L]$. Then the full attainable set contains $I+RQ$ and $m+I+RQ$. If $2R\le W$, the successive translates in $I+RQ$ overlap or touch since the consecutive elements of $Q$ differ by at most two. This gives the interval $[18,T-18+RL]$. It joins its translate by $m$ if $m\le W+RL$. The joined interval ends 18 below the total $m+T+RL$. Below 18 the old attainable sums persist by using only the lower proper weights. Complementation gives the corresponding upper fringe. This proves preservation of the interval property under the stated inequalities.

## Starting and continuing the covered prefix

The checker verifies the interval property at 105 and at $m_1=105r$ for each eligible first prime $r\in\{11,13,17,19,23,29\}$. It also verifies

\[
2r^2\le T(m_1)-35,\qquad m_1\le T(m_1)-35+r^2T(105).
\]

For exponent $e\ge2$, the proper divisors of $105r^e$ partition into all divisors of $105r$ and $r^2$ times the proper divisors of $105r^{e-2}$. The first set has $r$-valuations 0 and 1, and the second has valuations at least 2. This partition uses exact valuations, even though the scale $r^2$ shares a prime with the lower group. Since $T(105r^{e-2})\ge T(105)$, the preceding interval argument with $R=r^2$ applies by induction starting at exponents 0 and 1. It handles every first prime power. [Exact seed inequalities](anchor105_two_gaps.py)

Next let $m=105v$ already have the interval property with $v>1$. For a fresh prime $r\le T/3+1$, the proper divisors of $mr^e$ partition into all divisors of $m$ and $r$ times the proper divisors of $mr^{e-1}$. The conditions of the interval argument hold for every step. Indeed $2r\le2T/3+2\le T-35$ as $T\ge1149$. Also $L=T(mr^{e-1})\ge T$ and $m\le(35/29)T\le W+rL$. Induction gives the property for every exponent. If $r$ is a prime of the covered portion of $u$, then the hypothesis $r\le1+29\sigma(v)$ implies $r\le1+T/3$, because $T=192\sigma(v)-105v\ge87\sigma(v)$. Every covered prefix therefore has the interval property.

## The smaller of the two remaining primes

Suppose $m=105u$ is deficient. Let $D=m-T=2m-\sigma(m)>0$. The abundance of $mp^a q^b$ implies

\[
2-D/m>2(1-1/p)(1-1/q)>2(1-2/p),\qquad pD<4m.
\]

The first inequality follows by bounding the two finite prime-power indices by $p/(p-1)$ and $q/(q-1)$. The second uses $q>p$. The same conclusion follows if the product is perfect, since both prime-power bounds are strict. At $u=1$ this gives $p<70/3$ because $m=105$ and $D=18$. The smaller prime must then be one of the seeds through 23 and its entire power preserves the property. If $u>1$ and $p\le T/3+1$, the ordinary fresh-prime lift applies.

It remains to treat $u>1$ and $p>T/3+1$. The positive deficiency $D=210u-192\sigma(u)$ is 6 modulo 12. If $D\ge18$ then $pD>6T\ge(174/35)m>4m$, a contradiction. Thus

\[
D=6,\qquad T=m-6,\qquad m/3-1<p<2m/3.
\]

Since $m\ge1155$, this implies $p\le W=m-41$, $m-p\le W$ and $p<m$. The bounds suffice to bridge a single missing upper-layer value even when $2p>W$.

To see this, keep the lower group fixed at $m$. At each exponent step use the upper proper divisors of $mp^{e-1}$, with total $L$ and subset sums $Q$. Between consecutive upper sums that differ by 1, the two unshifted translates of $I$ already join. If $h$ is missing in $Q$, then $h-2,h-1,h+1$ are attained, because the missing values are at least three apart and the smallest possible hole is 2. Relative to the unshifted start at $h-1$, the next unshifted start is at $2p$. Shifted starts at $m-p$ and $m$ are available, using $h-2$ and $h-1$ respectively.

- If $p\le m\le2p$, use both shifted starts. The successive differences to the next unshifted start are $m-p,p,2p-m$, all at most $W$.
- If $2p<m<3p$, use the start at $m-p$ only. The differences are $m-p$ and $3p-m$, each at most $W$.
- If $m\ge3p$, then $2p\le m-p\le W$, so the unshifted translates join directly.

All holes between the unshifted translates are therefore covered. The full attainable set contains $[18,T-18+pL]$. Its reflection in the total $m+T+pL$ gives $[m+18,m+T-18+pL]$. They join since $m-p\le W$ and $L\ge1$, and the lower fringe persists from $m$. The upper fringe follows by complementing subsets. This lifts the full property through every exponent of $p$, so $mp^a$ has complete proper-divisor coverage at stride three. [Checks of the two shifted-interval orders](anchor105_two_gaps.py)

## The final prime

A nondeficient prefix with the interval property is pseudoperfect, since its target is divisible by 3 and lies between 0 and its proper-divisor total. Its representation scales to all multiples. Thus the earlier case of nondeficient $m=105u$ is already closed, and we may assume the intermediate prefix $f=mp^a$ is deficient after the preceding lifts. Write $f=3M$, $T(f)=3H$, and $\delta=M-H$. For every such deficient prefix $\delta\ge2$, since its unscaled deficiency is 6 modulo 12. If $fq^b$ is nondeficient then the strict bound on the last prime-power index gives $q\delta<2M$. Hence $(q-2)\delta<2H$, which implies $q\le H+1$ and $M\le qH$ using $\delta\ge2$ and $q\ge3$.

In units of three, the lower group of the $fq^e$ decomposition attains $[0,H]$ and its translate by $M$, using the optional full divisor $f$. If the preceding upper proper group covers $[0,K]$ with $K\ge H$, the unshifted translates cover $[0,H+qK]$ by $q\le H+1$. The translate by $M$ joins because $M\le qH\le qK$. This gives the full interval through the new proper-divisor total. Induction from $e=0$ establishes complete stride-three coverage at all exponents. The target of the nondeficient extension is therefore represented. The argument also applies directly when only one prime remains, even at $f=105$. [Lean version of the last-prime lift](ProperPowerCoverage.lean)
