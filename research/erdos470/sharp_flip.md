# The exact cost of making a weird number pseudoperfect by multiplication

Let $w$ be weird, $S=\sigma(w)$, and let $z$ be the largest sum of distinct proper divisors of $w$ below $w$. Put $g=w-z$ and $\alpha=g/S$. For every lower bound $B_0$, one has
\[
 \inf_{h}\bigl(\sigma(h)/h-1\bigr)=\alpha,
\]
where $h$ ranges over squarefree integers coprime to $w$, all of whose prime factors exceed $B_0$, and $wh$ is pseudoperfect. The same infimum holds without the squarefree or roughness conditions, retaining coprimality. The infimum need not be attained. This statement applies in either parity. The lower obstruction is the reciprocal-gap parameter of Benkoski and Erdős. Their sufficient condition for retaining weirdness gives this side of the equality. The construction below proves sharpness with consecutive large primes. [Benkoski and Erdős](https://doi.org/10.1090/S0025-5718-1974-0347726-9) · [Finite Lean implications](MultiplierThreshold.lean)

**Lower bound.** In a representation of $wh$, terms divisible by $h$ contribute $ha$, where $a$ is a proper-divisor subset sum at $w$. Nonnegativity gives $a\le w$, and weirdness excludes equality, so $w-a\ge g$. All terms outside this layer together weigh $S(\sigma(h)-h)$ by coprimality. Therefore $hg\le S(\sigma(h)-h)$. In fact, equality of these two bounds is itself sufficient for pseudoperfectness, by using $hz$ and the entire lower layer.

**Upper bound.** Fix $0<\eta<1-\alpha$, where $0<\alpha<1/2$ by abundance. At a sufficiently large dyadic $P$, take $h$ to be the product of consecutive primes starting at the first prime $\ge P$ and stopping at the first product with $I(h)>1+\alpha+\eta$, where $I(s)=\sigma(s)/s$. Mertens' product theorem gives
\[
 \prod_{P\le p\le P^t}(1+1/p)\longrightarrow t
\]
for fixed $t>1$, since the product of $1-1/p^2$ over this range tends to one. The product over $[P,2P)$ tends to one as well. Thus the largest prime of $h$ lies between $2P$ and $P^2$, and the overshoot is at most $(1+\alpha+\eta)/P$.

Let $b$ be the product of the primes in $[P,2P)$, and $h=bv$. The prime number theorem gives $d>P^{15/16}$ band primes for sufficiently large $P$. The digit construction for a band with this many primes gives a radius $R\le P^6$, an interval $[R,T_b-R]$ among its proper-divisor sums, and a maximum gap $G\le4P^2$, with $T_b=\sigma(b)-b$. This uses only the local band construction, so the band product itself may be deficient. Also $b\ge P^d$ and $T_b\ge db/(2P)$ from its distinct divisors $b/p$. [Band proof](rough_pair_digits.md)

First use the divisor weights of the form $a s$ with $a$ a proper divisor of $b$ and $s\mid v$. When appending a prime $q\mid v$, the old sumset $X$ of total $T$ becomes $X+qX$. The old central interval and all its translates by $qu$, $u\in X$, cover the full new central interval with the same radius if $qG\le T-2R+1$. The new maximum gap stays at most $G$ because the old low fringe survives and its reflection covers the new high fringe. Initially $T_b-2R+1$ exceeds $4P^4$ for large $P$, while every $q<P^2$. This proves coverage of $[R,T_b\sigma(v)-R]$ after all such primes. The omitted proper divisors of $h$ are $bs$ for proper $s\mid v$. Each is at most $bv/P$, already below the interval width since $T_bv-2R\ge bv/P$ for large $P$. Appending them one by one gives a full interval $[R,T_h-R]$ with $T_h=\sigma(h)-h$.

For each divisor $u\mid w$, use an independent copy of those proper-$h$ digits scaled by $u$. The weights are distinct by coprimality. Starting with $u=1$, the available interval has width at least $w$ for large $P$. Each next row of choices $uR,u(R+1),\ldots,u(T_h-R)$ therefore gives touching translates. Their total attainable set contains $[SR,S(T_h-R)]$. Now $R/h\to0$ and $T_h/h>g/S+\eta$, so $gh$ belongs to this interval. Append the disjoint top-layer representation of $hz$ to obtain $wh$. Since $\eta$ can be arbitrarily small, this establishes the infimum. The upper construction is an ordinary mathematical proof. The pinned kernel checks the finite subset assembly and lower obstruction.

**Critical scale for consecutive primes.** For fixed $t>1$, let $h(P,t)$ be the product of primes in $[P,P^t]$ at dyadic $P$. For every $1<t<1+\alpha$, $wh(P,t)$ is eventually weird. For every $t>1+\alpha$, it is eventually pseudoperfect, since it contains a completed prefix as above for a sufficiently small fixed $\eta$. No assertion at $t=1+\alpha$ follows from the limit.

## An equivalent disproof via primitive pseudoperfect numbers

Here primitive pseudoperfect means pseudoperfect with no pseudoperfect proper divisor. If $w$ is the least odd weird number, all proper divisors $d$ of $w$ are deficient. Taking all proper divisors of $d$ and scaling by $w/d$ furnishes an undershoot of $w$. Consequently
\[
 g\le(w/d)(2d-\sigma(d)),\qquad S>(w/d)\sigma(d).
\]
The latter comparison follows because the scaled full divisor list omits 1. Thus $\alpha$ is strictly below the minimum of $(2d-\sigma(d))/\sigma(d)$ over proper divisors $d$ of $w$. Choose the positive slack in the construction small enough that $dh$ remains deficient for every such $d$.

Take a divisor $k$ of $h$ minimal for $wk$ to be pseudoperfect. Every proper divisor of $wk$ that contains $w$ is abundant and fails pseudoperfectness by this choice. Every proper divisor omitting any part of $w$ divides a deficient $dh$ and is deficient. Hence $wk$ is odd primitive pseudoperfect, $k>1$ is squarefree and arbitrarily rough, and every deletion of a prime of $k$ leaves a weird number. As the slack tends to zero and the roughness bound increases, the lower bound for $k$ and the upper bound for $h$ squeeze $I(wk)$ to
\[
 (S+g)/w > 2.
\]
The number of such prime deletions is unbounded: if all primes in $k$ exceed $P$, then $\log(1+\alpha)\le\log I(k)\le\omega(k)/P$.

It follows that **there is no odd weird number if and only if the abundancy indices of odd primitive pseudoperfect integers tend to two along every sequence with largest prime factor tending to infinity**. Indeed, in the absence of odd weird numbers every proper divisor of such an integer is deficient. For $p^a\parallel n$ this gives
\[
 I(n)=I(n/p)\frac{\sigma(p^a)}{\sigma(p^a)-1}
 < 2+\frac{2}{\sigma(p^a)-1}\le 2+\frac{2}{p}.
\]
The lower bound is $I(n)\ge2$ by pseudoperfectness. The sharp multiplier construction proves the opposite implication. The same equivalence holds with $n\to\infty$ since the largest exact prime power then tends to infinity. A proof of the convergence for odd primitive pseudoperfect integers would settle the original problem. Convergence of a sum of their reciprocals is a different assertion. [Related work on primitive semiperfect numbers](https://doi.org/10.5281/zenodo.21401811)

At the even test case $w=70$, $S=144$ and $z=69$ is attained by $1,2,7,10,14,35$. With $h=139$ the lower divisors other than 5 sum to $144-5=139$. Together with the top sum $139\cdot69$ they represent $9730$. Every proper divisor of 70 remains deficient after multiplication by 139, so 9730 is primitive pseudoperfect with the abundant proper divisor 70. This finite example tests the construction; the infimum at 70 is $1/144$.

The [uniform estimate](uniform_rough_threshold.md) extends the sharp threshold to arbitrary rough multipliers, with an explicit decay exponent. The [first-crossing test](crossing.md) treats consecutive-prime products at the threshold. The [limit classification](spectrum.md) realizes the limiting index attached to every odd weird base, including a base with weird proper divisors.
