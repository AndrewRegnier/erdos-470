# Audit of the fixed-shift four-prime bound

For every fixed $s\ge48$ divisible by 12, a missing actual excess $2m+s$ in the late four-prime sector above a covered 105 prefix requires bounded $m$. The checked bound grows at most as $O((1+s)^{79})$, with an absolute implied constant. This audit verifies the reciprocal expansion, the computed interval endpoints and the coefficient estimate. [Checker](affine_gap_resonance.py) · [Four-prime fringe reduction](anchor105_four_fringe.md)

For $m\ge1155$ in the late sector the reciprocal bound forces $\sigma(m)=2m-6$. The initial cutoff $m>s+121$ puts $2m+s$ in the affine fringe range. If it is missing, every terminal prime is either a center prime $m+s+c$ with $c\in\{-14,-2,2,4,8,20\}$, the possible exceptional prime $2m+s-17$, or above $2m+s$. With at most two center primes, the saturated index is bounded termwise by the same strictly deficient product for $(m-2,m+4,2m-17,2m+1)$ that handles $s=0$. With four center primes, their exponent-one index and $n\ge m(m-40)^4$ give the lower bound on the actual excess used in `cutoff`. After clearing the positive denominator, the comparison polynomial is

\[
(m-40)^4\big((2m-6)(m+s+21)^4-2m(m+s+20)^4\big)
-(2m+s)(m+s+20)^4.
\]

Its leading term in $m$ is $2m^8$, so it is ultimately positive for every $s$. The remaining case has three center primes and a fourth fresh prime power. [At-most-two-center bound](anchor105_four_excess.md)

## Reciprocal coefficient and endpoint arithmetic

Write $h$ for the product of the three center powers, $A=(m-3)\sigma(h)$, $B=mh$, $D=B-A$, and $t=m+s/2$. The last power $q^a$ must satisfy $A\sigma(q^a)-Bq^a=t$. Put $y=1/m$. For a center offset $k=s+c$, the local factor is $\sum_{j=0}^{a_i}(y/(1+ky))^j$. Its coefficient of $y^r$ for $r\ge1$ is

\[
\sum_{j=1}^{\min(a_i,r)}(-k)^{r-j}{r-1\choose j-1},
\]

including the same first five coefficients at every exponent at least five or at saturation. Multiplying the three factors by $1-3y$ gives $I=A/B$. The linear coefficient vanishes. If $1-I=d y^2+e y^3+f y^4+g y^5+O(y^6)$ then

\[
\frac{A}{D}=P(m)+\frac{K}{m}+O_s(m^{-2}),\qquad
P(m)=\frac{m^2}{d}-\frac{em}{d^2}+\frac{e^2}{d^3}-\frac{f}{d^2}-1,
\qquad K=\frac{-e^3+2def-d^2g}{d^4}.
\]

Here $d=3s+\sum_i c_i+6-\#\{i:a_i\ge2\}>0$. The two endpoint ratios on a bucket with saturated upper indices agree through the coefficient $K$, so the bounds are uniform over all exact exponents in the bucket. Polynomial division of the lower endpoint computes precisely $P$.

In the checker notation, the endpoint odds are $L=\mathtt{na}/\mathtt{da}$ and $U=\mathtt{nu}/\mathtt{du}$, where `da=ba-na` and `du=bu-nu`. The exact deficiency satisfies $D\ge D_{\min}=\mathtt{ba}\,\mathtt{du}/\mathtt{bu}$. In the case $a=1$, the last prime is $q=A/D-t/D$. When all three center exponents equal 1, the code takes the exact singleton endpoint. Its first coefficient is $K-1/d$ since $D=d m^2+O_s(m)$. Otherwise $D_{\min}$ grows at least as $m^3$, so the interval $[L-t/D_{\min},U]$ keeps first coefficient $K$. The numerator computed by the code for this lower endpoint is exactly the result of clearing its positive denominators.

For $a\ge2$, $q>A/D$ because otherwise $A\sigma(q^a)-Bq^a=(A-Dq)q^{a-1}+A\sum_{j=0}^{a-2}q^j\ge A>t$. Also $(B-Dq)q^a=A+t(q-1)$, hence

\[
q-1=\frac A D-\frac{A+t(q-1)}{Dq^a}
\in\left[L-\frac{U}{L^2}-\frac{t}{D_{\min}L},\ U\right].
\]

The denominator of the computed lower endpoint is `da*du*na**2*ba`. Its three numerator terms correspond exactly to $L$, $-U/L^2$ and $-t/(D_{\min}L)$. The total correction is $O_s(m^{-2})$, leaving first coefficient $K$.

The root check covers $\binom63\cdot5^3=2500$ numerators for $K$ and 20 numerators for $K-1/d$. A nonzero polynomial has an integer root only through its linear factor at that root. Exact factorization finds no root $s\ge48$ with $12\mid s$ and no identically zero polynomial. Thus every interval approaches $P$ from one strict side, and eventually lies strictly within one lattice interval of width $1/h_0$, where $h_0$ clears the coefficients of $P$. When the lower difference has positive leading coefficient, the code checks that lower endpoint is above $P$ and the upper endpoint is below $P+1/h_0$. Otherwise it verifies the two inequalities below $P$. The checker takes this branch before translating, so the selected inequalities have positive leading coefficients for each admissible $s$. [Exact root and interval checks](affine_gap_resonance.py)

## Why exponent 79 suffices

The coefficients in $m$ of `na, ba, nu, bu, da, du` are integer polynomials of degree at most 15 in $s$. There are at most three local factors of degree at most five, and the extra factors $m$ or $m-3$ do not involve $s$. The largest products in an endpoint numerator or denominator have five such factors. Their coefficients therefore have height $O((1+s)^{75})$ for each fixed integer $s$. Terms involving $t$ have at most four such factors, and multiplication by $t$ adds at most one to their growth degree.

The common denominator $h_0$ divides $d^3$ at each integer $s$, so it is $O((1+s)^3)$. From the displayed formula for $P$, the coefficients of $d^3 P$ have degree at most four in $s$. The coefficients of $h_0P$ are therefore integral of height $O((1+s)^4)$. All polynomial sign comparisons used by the cutoff have integer coefficients of height $O((1+s)^{79})$ and bounded degree in $m$. This includes the combinations $h_0(l-Pv)$ and $h_0(u-Pw)$ and the terms used to compare them with one lattice step. The initial four-center comparison and the sign checks on the deficiencies have smaller heights.

For a positive-leading polynomial with integer coefficients and bounded degree, every nonconstant derivative has leading coefficient at least one, with coefficient height bounded by a fixed multiple of the original height. The Cauchy root bound puts every real root of the polynomial and its derivatives below $1+O((1+s)^{79})$. Beyond that point their values are all positive, so the polynomial translated there has positive constant term and nonnegative higher coefficients. A power-of-two cutoff loses at most a factor of two. There are finitely many offset and exponent buckets independent of $s$, which makes the implied constant uniform.

With assertions enabled, I reran the 2,520-polynomial root test and the cutoffs for $s=48,60,72,444,1000008$. The returned cutoffs were respectively $2^{28},2^{28},2^{30},2^{37},2^{71}$. These runs check the finite arithmetic and examples of the exact interval routine. The uniform growth statement uses the coefficient argument above. [Reproduction script](affine_gap_resonance.py)
