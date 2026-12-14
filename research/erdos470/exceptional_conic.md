# A finite cutoff for the three-center branch with $q=e-17$

In the affine fringe, let $x=e-m$ and assume $x/2\le m\le x$. Take three distinct offsets from $\{-14,-2,2,4,8,20\}$, center primes $x+c_i$, and last prime $q=m+x-17$. For every choice of positive tail exponents, the excess equation excludes $x\ge2{,}516{,}063{,}023$. Together with the bounded deficiency-six core classification, this eliminates the branch. [Exact conic checker](exceptional_conic.py) · [Branch and core conditions](exceptional_seventeen.md) · [Bounded core checker](bounded_unit_cores.py)

## A lattice for the limiting conic

Write $k$ for the product of the four tail prime powers. The core has $\sigma(m)=2m-6$, so the excess equation is
\[
\left(1-\frac3m\right)\frac{\sigma(k)}k-1-\frac{m+x}{2mk}=0.
\]
Set $y=1/x$, $z=m/x$, and $H=1+z$. If $h_r/H^r$ is the coefficient of $y^r$ in $\sigma(k)/k$, then multiplication of the equation by $zH/y$ gives
\[
0=P(z)+yG_1(z)+y^2G_2(z)+R(z,y),\qquad P(z)=3z^2+z-3,
\]
where
\[
G_i(z)=\frac{N_i(z)}{H^i},\qquad N_i(z)=zh_{i+1}(z)-3Hh_i(z)
\quad(i=1,2).
\]
Indeed, the four local first coefficients are $1,1,1,1/H$. At each center prime the coefficient at degree $r\ge1$ is
\[
\sum_{j=1}^{\min(a,r)}\binom{r-1}{j-1}(-c_i)^{r-j},
\]
where $a$ is its exponent. At the last prime the coefficient uses $c=-17$ and is divided by $H^r$. Multiplying the local series gives all $h_r$. The half-excess term starts at degree three after normalization.

In $\mathbb Q[z]/(P)$, $H^{-1}=3z-2$. Let $L$ be the degree-one or constant representative of $G_1$, and write $G_1=L+PQ$ with $Q=B/H$, where $B=(N_1-LH)/P$ is a polynomial. For integer $x,m$, the conic
\[
C=x^2P(m/x)+xL(m/x)=3m^2+mx-3x^2+xL(m/x)
\]
belongs to $\frac1d\mathbb Z$, where $d$ is the least common denominator of the coefficients of $L$. Let $\lambda=(\sqrt{37}-1)/6$, the root of $P$ in $[1/2,1]$. Then $C$ tends to
\[
K=(LQ-G_2)(\lambda).
\]
The exact identity giving this limit and the error estimate is
\[
C=LQ-G_2 + P Q^2 + yG_2Q+\frac{RQ}{y}-\frac{R}{y^2}.
\]

Only degrees through three in the local series enter $K$, so exponents fall into buckets $1,2,\ge3$. For each of the $20\cdot 3^4=1620$ profiles, the checker computes $K$ in the basis $1,\lambda$. Its $\lambda$ coefficient is always nonzero. To certify the distance from $K$ to its lattice, the checker brackets $\sqrt{37}$ between $w/s$ and $(w+1)/s$ for $s=10^{32}$ and $w=\lfloor\sqrt{37s^2}\rfloor$. It brackets $K$ by exact rational arithmetic and verifies that the bracket stays at distance greater than $1/2500$ from $\frac1d\mathbb Z$. The smallest certified distance is approximately $0.000402400245683442$.

## Uniform cutoff

For $x\ge1000$, each local coefficient of degree $r\ge1$ is bounded in absolute value by $21^{r-1}$. This follows from the binomial sum with $|c_i|\le20$ and from $H\ge1$ for the far factor. The product majorant is $(1+y/(1-21y))^4$, whose first four coefficients are $1,4,90,2020$. The checker evaluates the majorant at $y=1/1000$ to bound the series after degree three by $50000y^4$ on $[0,1/1000]$. Multiplication by $1-3y/z$ contributes an additional tail bounded by $6(2020+50000/1000)y^4$. Each prime is at least $0.98x$, so $k\ge(0.98x)^4$ and the half-excess term costs at most $2y^4$. Since $zH\le2$, the normalized remainder obeys $|R|\le125000y^3$.

For a polynomial $f$, use $\|f\|_1$ for the sum of the absolute values of its coefficients. On $[1/2,1]$, take
\[
g_i=\|N_i\|_1,\quad b=\|B\|_1,\quad
h=\|L'\|_1 b+\|L\|_1(\|B'\|_1+b)+\|N_2'\|_1+2g_2.
\]
These bound $|G_i|$, $|Q|$, and $|(LQ-G_2)'|$, respectively. The normalized equation gives $|P(z)|\le Ay$ for $A=g_1+g_2/1000+125000/1000^2$. Because $P'\ge4$ on the interval, $|z-\lambda|\le Ay/4$. The conic identity now gives
\[
|C-K|\le
\frac{Ab^2+g_2b+125000+125b+hA/4}{x}.
\]
The maximum of the numerator over the 1620 profiles is $36231307519/36000$. At $x\ge2{,}516{,}063{,}023$ the upper bound is at most $1/2500$, contradicting the lattice distance.

For smaller $x$, we have $m\le x<2{,}516{,}063{,}023$. The bounded core checker gives $m=1155$ and $815634435$. Both are divisible by $11$ and contain the divisors $11,5,1$, whose sum fills the required hole 17. [Bounded core checker](bounded_unit_cores.py)

## First-order term

The conic also has the expansion $C=K+J/x+O(x^{-2})$. For degree four in the product index, the exponent buckets are $1,2,3,\ge4$. At degree three of the normalized equation,
\[
G_3=\frac{zh_4-3Hh_3}{H^3}
-\frac{H}{2}\,\mathbf 1_{\text{all four exponents one}}.
\]
The subtraction accounts for the leading coefficient of the half-excess term when $k$ has degree four. Higher total exponent moves this term to a higher order. After $|z-\lambda|=O(y)$, the normalized equation gives $z=\lambda+\mu y+O(y^2)$ with $\mu=-L(\lambda)/P'(\lambda)$. Substituting in the conic identity yields
\[
J=\mu(LQ-G_2)'(\lambda)+G_2(\lambda)Q(\lambda)
-L(\lambda)Q(\lambda)^2-G_3(\lambda).
\]
The checker evaluates this expression for all $20\cdot 4^4=5120$ profiles and verifies $|J|<16644$. The largest certified upper bound is approximately $16643.1454581252$.
