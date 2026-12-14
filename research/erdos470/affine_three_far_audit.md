# Product filters for two center primes and three comparable far primes

Let $m$ be an odd deficiency-six core with $m\ge105$, let $x=m+s$ with $12\mid s$ and $s>0$, and take two distinct prime centers $p_i=x+c_i$ with $c_i\in\{-2,2,4,8\}$. All five tail exponents are one here. Put $e=m+x$, $t=e/2$, $A=(m-3)(p_1+1)(p_2+1)$ and $B=mp_1p_2$. If three distinct odd far primes $r_i$ lie in $[L,H]=[e+1,\lfloor5e/4\rfloor]$, their products $K=\prod_i r_i$ and $P=\prod_i(r_i+1)$ must satisfy
\[
 AP-BK=t.
\]
The product search can test each center pair in a bounded number of residues. There are also tighter interval bounds and local residue tests on those products. [Original product search](affine_three_far_product.py) · [Independent small-case audit](affine_three_far_audit.py)

## Number of product candidates per center pair

Let $g=\gcd(A,B)$. Since both near primes exceed $m$, neither divides $m-3$. They have difference at most 10. Each successor $p_j+1$ is less than either prime doubled, and an even successor cannot equal an odd prime. Thus neither near prime divides $A$, so $g\mid m$. The equation requires $g\mid t$, which forces $g\mid x$ as well. Reducing $A$ modulo $g$ gives
\[
 g\mid 3(c_1+1)(c_2+1).
\]
Therefore $g\le135$. When $m=105u$ and $\gcd(u,105)=1$, the bound improves to $g\le15$, since the displayed offset factors have no prime divisors outside 3 and 5.

After dividing by $g$, put $a=A/g$, $b=B/g$ and $t_0=t/g$. We have $P=(bK+t_0)/a$. Because all far primes are odd, $8\mid P$. Since $b$ is odd and coprime to $a$, the exact product progression is
\[
 K\equiv-t_0b^{-1}\pmod{8a}.
\]
The possible centers have $x\le2m$, by the abundance bound $2/(x-2)+3/(m+x)>3/m$. Write $z=x/m\in[1,2]$. The identity $8z^2-(1+z)^3=(z-1)(-z^2+4z+1)$ gives $e^3\le8mx^2$. Also $A\ge(m-3)(x-1)^2$. The length of the product interval divided by the progression step is bounded by
\[
 \frac{H^3-L^3}{8a}
 < \frac{61}{64}\frac{m}{m-3}\left(\frac{x}{x-1}\right)^2g
 \le\frac{61}{64}\frac{35}{34}\left(\frac{117}{116}\right)^2g
 <g.
\]
There are at most $g$ integer points in the progression, uniformly in $m$ and $x$.

## Interval and congruence filters before factoring

The two original endpoint tests are sound. After dividing the left side of $AP-BK=t$ by $K$, it lies between $A(1+1/H)^3-B$ and $A(1+1/L)^3-B$. A positive lower bound can be multiplied by $L^3$ to bound the absolute half-excess. The original reciprocal bounds on $D=P-K-1$ also follow from
\[
 D=\sum_i r_i+K\sum_i1/r_i.
\]
The pair-product sum has cube at least $27K^2$, while the single-prime sum is at least $3L$. The upper bound is $3H+\lfloor3K/L\rfloor$.

A tighter lower bound follows by applying arithmetic–geometric mean to both sums, giving $D\ge3(K^{1/3}+K^{2/3})$. This is an exact integer check
\[
 D\ge0,\qquad D^3\ge27K(K+1+D).
\]
The cubic on the left after subtraction has exactly one positive root, namely $3(K^{1/3}+K^{2/3})$.

A tighter upper bound uses the fixed product $K$. For $w_i=\log r_i$, the function $\log(1+e^{-w_i})$ is convex. Under fixed $\sum_i w_i$, it attains a maximum with at least two of the three coordinates at interval endpoints. This follows by varying two interior coordinates by opposite amounts and choosing an endpoint of that line segment. The pair of forced endpoint values $(u,v)$ is $(L,L)$ when $K\le L^2H$, $(L,H)$ when $L^2H\le K\le LH^2$, and $(H,H)$ for $K\ge LH^2$. The remaining value is $K/(uv)$. Consequently an exact upper gate is
\[
 uvP\le(u+1)(v+1)(K+uv).
\]

For a small odd modulus $M$ with prime divisors below $L$, precompute all pairs
\[
 \big(\prod_i r_i\bmod M,\ \prod_i(r_i+1)\bmod M\big)
\]
over triples of units. The actual $(K,P)$ must belong to the resulting table. Modulo 3, for example, $P\equiv2$ forces all three far primes to be 1 modulo 3 and hence forces $K\equiv1$. At two, write $r_i=2u_i-1$. Then $P/8=\prod_i u_i$ and one can similarly tabulate $(K\bmod32,P/8\bmod16)$ from all $u_i\bmod16$. Tables allow repeated residues because distinct primes need not have distinct residues.

## Audit results

The checker exhaustively enumerated 2,738 prime triples across small comparable intervals. It compared the original progression and exact criteria against brute force on 264 equations, including 132 deliberately planted hits using synthetic coefficients. All 132 passed both the original and tighter gates. The original filters admitted 153,363 product candidates, the tighter interval bounds reduced that to 41,519, and the modular tables at $9,5,7,11,13$ and the stated powers of two reduced it to 4,054. These counts describe the synthetic audit, including deliberately denser progressions to test rejection behavior.

An independent trial-division center generator also reproduced all 25 two-center supports for the small cores 315 and 1155. Eight passed the gcd condition, and each obeyed the progression-length bound. This verifies the filters and bounds for their stated scope. The numerical certificate does not depend on the large-core search. [Replay](affine_three_far_audit.py)
