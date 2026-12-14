# Finiteness for successor exponents in a strip

Fix a width $T$. There are only finitely many odd $n$ of excess two with $\operatorname{oddpart}(n+1)=q^h$ a prime power such that the following condition holds. For each prime of exact exponent one, write $p+1=2^a q^b$. All points $(a,b)$ lie at distance at most $T$ from one line through the origin. The line may depend on $n$. This is an ineffective finiteness theorem. In any unbounded sequence in this sector the least such width must tend to infinity.

The shared-prime bound gives a finite set of $q$. For each $q$, the product $H$ of all full prime powers of exponent at least two comes from an effectively finite set. We may therefore fix $q,H$. The argument below permits arbitrary numbers of exponent-one primes, including Mersenne primes, and arbitrary positive multiplicity $h$. [Shared-prime and higher-power bounds](length_leaders.md)

## Two congruences at a single prime

Write $n+1=2^B q^h$. For an exponent-one prime set $x=2^a q^b=p+1$, $v=(a,b)$, and $W=(B,h)$. Both $x$ and $2^Bq^h$ are one modulo $p$. The prime $p$ is outside $S=\{2,q\}$, since $q\mid n+1$. If $v,W$ are linearly independent and $L=\|v\|_\infty$, then at most finitely many such $v$ can satisfy
\[
                  |\det(W,v)|\le K L^2
\]
for fixed $K$ and fixed $q$, regardless of $H$. Indeed, take the coordinate of $v$ equal to $L$ and subtract $k v$ from $W$, choosing the integer $k$ by division in this coordinate. One resulting coordinate is in $[0,L)$ and the determinant identity bounds the other in absolute value by $(K+1)L$. If the resulting vector is $(m,s)$, put $y=2^m q^s$. Then $x,y$ are multiplicatively independent rational $S$-units, $y\equiv1\pmod p$, and their rational logarithmic heights satisfy $h(y)\le(K+1)L(\log 2+\log q)$, $h(x)\ge L\log2$. Here $h(\cdot)$ denotes height rather than the exponent in $n+1$.

Corvaja–Zannier, Proposition 2, bounds the logarithmic gcd of $x-1$ and $y-1$ by $\epsilon\max(h(x),h(y))$ outside finitely many points and a finite union of proper algebraic subgroups. Multiplicative independence excludes these subgroups. The single prime $p=x-1$ contributes at least $\log(x-1)$ to that gcd because $p$ divides the numerator of $y-1$ in lowest terms. Take $\epsilon$ small enough in terms of $K,q$ to give a contradiction for unbounded $x$. This uses the proposition about the gcd of the two binomials, whose exceptional families satisfy genuine multiplicative relations. Finiteness here does not furnish a numerical stopping bound. [Proposition 2, equation (2.8)](https://arxiv.org/abs/math/0311030) · [Published paper](https://doi.org/10.1007/s00605-004-0273-0)

## Applying the congruences to all factors

Let $C=(v_2(\sigma(H))-1,v_q(\sigma(H)))$, allowing a first coordinate of $-1$. Multiplicativity gives the exact equality $W=C+\sum v$. A vector parallel to $W$ must have $b>0$, since $h>0$. Then $\gcd(a,b)=1$: a common divisor greater than one would write $p+1$ as a proper power of an integer greater than two, making $p$ composite. Hence at most one vector is parallel, and $W=dv$ at that vector for an integer $d\ge2$. Indeed $d=1$ gives $n=p$. Remove this vector when present. In that case $C+\sum_{\rm remaining}v=(1-1/d)W$; otherwise it equals $W$.

Choose a remaining vector of largest sup norm $L$. The remaining vectors are distinct lattice points in $[0,L]^2$. At most $O_T(L+1)$ points in this square can lie in the stipulated strip, uniformly in its direction. To see this, surround each lattice point by its unit square with disjoint interior. These squares fit in a strip of bounded width and a disk of radius $O(L+1)$. For two vectors in the strip, resolve both parallel and perpendicular to its central line. Their determinant has absolute value at most $2\sqrt2 LT$. Therefore
\[
 |\det(W,v)|\le 2\left(|\det(C,v)|+
             \sum_{\rm remaining}|\det(v_i,v)|\right)=O_{C,T}(L^2).
\]
The preceding gcd argument makes $L$ bounded. This leaves finitely many possible sets of remaining exponent-one primes. If a vector was removed, $(d-1)v=C+\sum_{\rm remaining}v$ bounds that vector as well, including when the remaining set is empty. This proves the claim.

At fixed $T$ the theorem includes horizontal and vertical strips and strips of irrational slope. It leaves open sequences whose successor exponents spread increasingly far from every line through the origin. It also leaves the possibility of a finite witness inside a strip.

## Effective bounds for small dyadic exponents

There is an elementary effective result in the horizontal-coordinate restriction $a\le A$, even though the $b$ can vary freely. Absorb all $b=0$ primes into $H$ to form $H_0$; these add only a finite choice since $a\le A$. Write $D=v_2(\sigma(H_0))$, $c=v_q(\sigma(H_0))$. Of the remaining vectors remove the single possible parallel vector as above. If none remain, its size, when present, is bounded by the fixed core. Otherwise take a vector with largest remaining $b$. There are at most $A$ regular vectors in each positive column, so
\[
 B\le D+A+bA(A+1)/2,\qquad h\le2c+A b(b+1).
\]
In the second inequality the removed vector accounts for at most $h/2$. At the selected nonparallel vector the rotation lemma gives $2^a q^b\le 2^{B+a\lfloor h/b\rfloor}$. This yields
\[
 b\,[\log_2 q-A(A+1)/2-A^2]\le D+A+2Ac+A^2 .
\]
For $A=31$ the bracket exceeds 11, since $q>10^{442}>2^{1468}$. This explicitly bounds $b$ for the regular vectors. The removed vector is bounded by the sum of these and the fixed core. The finite sets of $q,H_0$ from the earlier bounds are effective. Thus this restricted sector has an effective finite search, though its domain is too large for enumeration with the stated constants. [Kernel-checked rotation](PrimeColumnRotation.lean)

The [fixed-support extension](fixed_sigma_support.md) allows arbitrary fixed excess and any fixed finite set of divisor-sum primes. A sharper [effective bounded-row estimate](column_extension.md) reaches $a\le90$ with the stated Mersenne allowance.
