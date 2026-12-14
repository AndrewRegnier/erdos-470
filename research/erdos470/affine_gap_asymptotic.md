# A moving excess is necessary at four late primes

Let $m=105u$ be a covered prefix in the late four-prime sector, with all four final primes greater than $T(m)-35$. If its completion is weird with excess $e=2m+s$, then $s$ must grow with $m$. More precisely, an absolute constant $C$ exists such that $m\le C(1+s)^{79}$. For any fixed $s$ the argument computes a threshold in $m$. This is an ordinary proof using a finite check of integer polynomials. The other families of odd integers are unrestricted by it. [Resonance and threshold checker](affine_gap_resonance.py)

The previous reductions give deficiency six, $m\equiv3\bmod96$, $12\mid s$, and $s\ge48$. The inequality is immediate when $s>m-121$, so assume $s\le m-121$. A missing excess requires every tail prime to belong to the close triples $m+s+c$ with $c\in\{-14,-2,2,4,8,20\}$, or to equal $2m+s-17$, or to exceed $2m+s$. With at most two close primes the reciprocal sum is less than $3/m$ because $s\ge48$. Four close primes already have excess greater than the target for large enough $m$ at fixed $s$: the squarefree lower index uses four factors at $m+s+20$ and the full number is at least $m(m-40)^4$. The checker tests this polynomial comparison as well. [Fringe classification](anchor105_four_fringe.md)

For three near primes let $h$ be their product with their actual exponents. The fourth prime power $q^a$ must satisfy $A\sigma(q^a)=Bq^a+t$, with $A=(m-3)\sigma(h)$, $B=mh$ and $t=m+s/2$. Write $y=1/m$. At the near primes truncate each exponent after five for the expansion through degree five. Both setting that exponent to five and saturating it give the same coefficients through this degree. The expansion of the index is
\[
 I=\frac AB=(1-3y)\prod_c \sum_{j=0}^{a_c}
       \left(\frac{y}{1+(s+c)y}\right)^j
    =1-dy^2-by^3-fy^4-gy^5+O_s(y^6).
\]
The coefficient $d$ has leading term $3s$ and is positive for $s\ge48$ in these patterns. Set
\[
 P(m)=\frac{m^2}{d}-\frac{bm}{d^2}+
       \frac{b^2}{d^3}-\frac f{d^2}-1,\qquad
 K=\frac{-b^3+2dbf-d^2g}{d^4}.
\]
Then $A/(B-A)=P(m)+K/m+O_s(m^{-2})$. This estimate is uniform in the near exponents for each of the finitely many buckets, by the lower and saturated upper bounds.

For $a=1$ the integer $q$ equals $A/(B-A)-t/(B-A)$. The correction is $O_s(m^{-2})$ unless all three near exponents are one, when its leading term is $1/(dm)$. For $a\ge2$, the integer $q-1$ is $A/(B-A)$ up to $O_s(m^{-2})$ by the geometric equation in [the zero-shift proof](anchor105_four_excess.md). Each integer would approach the rational polynomial $P(m)$ at a distance tending to zero. Since $d^3P(m)$ is integral, it must eventually equal $P(m)$. The nonzero first-order coefficient rules out this equality. The checker factors 2,520 integer polynomials over the 20 offset triples, 125 exponent buckets per triple, plus the special all-one correction. Neither the numerator of $K$, nor where required that of $K-1/d$, vanishes for a multiple of 12 at least 48. No primality distribution assumption enters.

For an effective threshold use the lower and upper odds $L=N_l/D_l,\ U=N_u/D_u$ formed by freezing or saturating the high exponents. If $B_l,B_u$ are the two index denominators before conversion to odds, put $D_{\min}=B_lD_u/B_u$. The interval for $q-1$ has lower endpoint $L-U/L^2-t/(D_{\min}L)$ and upper endpoint $U$. For $q$ use $L-t/D_{\min}$, or the exact shifted rational function in the all-one case. Strict sign comparisons put each interval between adjacent multiples of $1/d^3$. The executable may use a smaller denominator of $P$. It checks the signs by translation to $m=M+x$, doubling $M$ until the coefficient tests pass. For $s=48,60$ it gives $M=268435456$. For $s=444$ it gives $M=137438953472$.

For uniformity in $s$, the coefficients in $m$ of each of $N_l,D_l,N_u,D_u,B_l,B_u$ have degree at most 15 in $s$. The common denominator for the longer lower endpoint is $D_lD_uN_l^2B_l$. Its numerator has at most five factors of the degree-15 inputs in each term and the term with $t$ has only four of them. Thus both have coefficient degree at most 75. Comparing with $P$ or $P\pm1/d^3$ adds at most four degrees, since the coefficients of $d^3P$ have degree at most four. All coefficients are integral after clearing 2. For each fixed integer $s$, the highest nonzero coefficient in $m$ of a sign polynomial has absolute value at least one. The Cauchy root bound therefore bounds all its real roots by $C(1+s)^{79}$ for an absolute $C$ over the finite collection. The eventual signs are exactly those established above. This proves the claimed growth condition. It leaves shifts that grow with the base, a genuine obstruction to a disproof by this argument alone.
