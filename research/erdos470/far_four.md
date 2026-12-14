# Three near primes and a distant fourth prime above a covered 105 core

Let $m=105u$ be a covered deficient core in the sense of the three-tail theorem. Let $P<p_2<L<q$ be four fresh odd primes, let $h=P^a p_2^b L^c$, and suppose $n=mhq^j$ is abundant, with all four exponents positive. Write $T=\sigma(m)-m$. For $m\ge1155$, the case $P\le T-35$ closes by lifting the first prime power into the prefix and applying the three-tail theorem. In the late case $P>T-35$, abundance forces $2m-\sigma(m)=6$. The reciprocal bound is $P(2m-\sigma(m))<8m$, whereas a deficiency of at least 18 would give $P(2m-\sigma(m))>18(T-35)>8m$. Here $T\ge29m/35$ and the positive deficiency is 6 modulo 12. The seed $m=105$ is handled below. [Prefix lift and three-tail closure](anchor105_three_audit.md) · [Late four-prime reduction](anchor105_four_excess.md)

Assume $L\le5P/4$. The completion is pseudoperfect if $L-P>40$, with no lower cutoff on $m$. When $L-P\le40$, any unresolved completion must have $m\ge10^8$ and its actual excess lies in the existing three-center affine fringe. Both conclusions are uniform over all four exponents and over the last prime. The close-four theorem handles the case $q\le5P/4$ independently. [Four close terminal primes](close_four_tail.md)

## A bound on the final prime

If $mh$ is nondeficient, the three-tail theorem represents it, and that representation scales to $n$. Assume $mh$ is deficient. Set $I_0=\sigma(mh)/(2mh)$. Abundance and the saturated index of the last prime give $1-I_0<1/q$.

To bound $1-I_0$ below, write the three near primes as $m+c_i$, where $c_i\ge-40$ by the failed lifting width. If the largest $c_i$ is at least 240, upper-bound the three indices by the saturated indices at $m-40,m-40,m+240$. The product of those bounds times $1-3/m$ is $1-163/m^2+O(m^{-3})$.

Otherwise the offsets belong to a fixed finite set. Write $b_i=\mathbf 1_{a_i\ge2}$, $g_i=\mathbf 1_{a_i\ge3}$, and $x_i=b_i-c_i$. The geometric tail gives an error uniform over the exponents in
\[
I_0=1-\frac{d}{m^2}
 +\frac{\sum_i(x_i^2+g_i-b_i)-\sum_i x_i-8}{m^3}
 +O(m^{-4}),
 \qquad d=6-\sum_i x_i.
\]
Deficiency excludes $d<0$ for $m\ge10^8$. If $d=0$, the distinct integers $x_i$ sum to 6. They are distinct because two offsets with the same $b_i$ differ, and offsets with different $b_i$ have different parity. The only distinct triple of sum 6 with square sum at most 16 is $\{1,2,3\}$, as seen by subtracting 2 from each entry. The entry 1 would require $b_i=1,c_i=0$, which is impossible for a fresh prime. Hence the square sum is at least 18, and the cubic coefficient is at least $18-3-6-8=1$. This again contradicts deficiency for $m\ge10^8$. Thus in all cases $1-I_0\ge1/(2m^2)$ for $m\ge10^8$, giving $q<2m^2$.

For the explicit cutoff, put $y=1/m$ and take $U\ge41$ with all $|c_i|<U$. When $m\ge2U$, each local factor through degree three has coefficient magnitudes bounded by $1,1,U,U^2$ and error at most $3U^3y^4$. Indeed, expanding the inverse powers of $m+c_i$ gives respective fourth-order error bounds $2|c_i|^3y^4$, $16c_i^2y^4$, and $48|c_i|y^4$. The geometric tail starting at the fourth inverse power adds at most $17y^4$. With $w=Uy$, a coefficient majorant for the product is
\[
(1+(w+w^2+w^3+3w^4)/U)^3(1+3w/U).
\]
Its tail of degree at least four is bounded by $30w^4/U$, since $(1+6z)^3(1+3z)-1\le30z$ for $0\le z\le1/41$, by bounding its derivative. The product error is therefore at most $30U^3/m^4$. With $d\le0$ the other two offsets being at least $-40$ forces each offset to be at most 77, so $U=81$ suffices and $30U^3<10^8$. The cubic coefficient has absolute value at most $3U^2+3U+11$, so the sign is that of $-d$ if $d<0$ and that of the positive cubic coefficient if $d=0$. For $d\ge1$, use $U=241$ and the same error and cubic bounds to get the lower deficiency estimate. These bounds also apply to the comparison triple at offsets $-40,-40,240$.

## An interval from the three near prime powers

Write $H=L-P$, $W=T-36$, and
\[
J=\left\lceil\frac{\max(0,P-W-1)}{H}\right\rceil,
\qquad
R=18(1+P+L)+PJ.
\]
The proper core digits contain $[18,T-18]$ and have consecutive gaps at most 2. Saturation of the four terminal indices gives $3/m<2/P+2/L\le3/P+1/L$, so
\[
m>\frac{3PL}{3L+P}\ge\frac34P.
\]
In particular $W\ge H-1$ and $J<W$ for $P\ge10^7$. For the scales $1,P,L$, first use unshifted digits $[0,W]$ and group the two scaled digits $v,w$ by their sum $r=v+w$. For $0\le r\le W$, the row consists of $[Pr,Lr+W]$, since its shifts differ by $H\le W+1$. Consecutive rows join from $r=J$ onwards. Reflection by $z\mapsto W(1+P+L)-z$ covers the opposite side. Translating to digits $[18,T-18]$ proves coverage of $[R,T(1+P+L)-R]$. The minimum spread of three odd primes greater than 3 is 6. Thus $R\le P^2/24+45P\le P^2/16$ for $P\ge10^7$. When $H>40$, the sharper $R\le P^2/164+43P\le P^2/150$ holds for $P\ge10^7$.

Add the scale $p_2$ and then all higher-degree divisors $t$ of $h$ in increasing order. If $S$ is the sum of the earlier scales, the interval extends across $t$ provided $TS-2R+1\ge2t$, since the proper core digit gaps are at most 2. The condition holds at $p_2$ since the three initial scales contribute $T(1+P+L)$. For degree at least two, if a prime absent from $t$ is smaller than an included prime, replace one included factor by that absent prime. This produces an allowed earlier scale at least $4t/5$, so the condition holds for $P\ge10^7$.

Otherwise the support of $t$ is an initial segment of the three near primes. For support size one, remove two copies of $P$ and multiply by each of the three primes, giving $S/t\ge3/P$. For size two, remove one copy of $P$ and $p_2$ and multiply by each of the three primes, giving $S/t\ge(P+p_2+L)/(Pp_2)$. For size three, delete each prime once, giving $S/t\ge1/P+2/L$. All new exponents lie within the exact powers defining $h$. With $x=L/P\le5/4$, the lower bound on $m$ gives respective lower bounds on $TS/t$ of
\[
\frac94-O(P^{-1}),\qquad
\frac{3(1+2x)}{3x+1}-O(P^{-1}),\qquad
\frac{3(x+2)}{3x+1}-O(P^{-1}).
\]
The latter two leading terms are at least $42/19$ and $39/19$, and each error is at most $18/P$. These bounds exceed $2+2R/t$ for $P\ge10^7$ when $H>40$, since $t\ge P^2$. If $H\le40$, the third limit improves to $9/4-O(P^{-1})$, and $2R/t\le1/8$ suffices.

The resulting subset sums cover $[R,T\sigma(h)-R]$. They have consecutive gaps at most $2L$. Indeed, for finite integer sets of subset sums $A,B$ with consecutive gaps bounded by $g_A,g_B$, the successive translates of $A$ by $B$ give a gap bound of $\max(g_A,g_B)$ for $A+B$. This applies from the first three layers. Each later interval extension preserves the fringe gap bound because the old subsets are still available, and reflection in the new total supplies the opposite fringe. Add the omitted proper weights $mu$ for $u\mid h$, $u<h$, to obtain every proper divisor of $mh$. Those weights are each at most $mh/P$, smaller than the current interval length for $m\ge10^8$, so they preserve both the interval with the updated total and the same fringe gap bound.

## The final prime power

Put $N=mh$ and $U=\sigma(N)-N$. The preceding construction gives $[R,U-R]$ among the proper subset sums of $N$, with consecutive gaps at most $2L$. Since $N\ge mP^3$, $q<2m^2$ and $L\le5P/4$, for $m\ge10^8$ we have $U-2R+1\ge2Lq$. At scale $q^i$, the previous scales have total at least $Uq^{i-1}$, so the corresponding interval length plus one is at least $2Lq^i$. This joins every $q$-adic layer of the proper divisors of $N$, yielding $[R,U\sigma(q^j)-R]$. Add the remaining proper weights $Nq^i$ for $0\le i<j$. Every such weight is smaller than the current interval length, since it is at most $Nq^{j-1}$ and $U\sigma(q^j)-2R\ge Uq^j-2R$. The final interval is $[R,\sigma(n)-n-R]$.

For the actual excess $e=\sigma(n)-2n$, the upper endpoint condition follows from $n>R$. An excess in this interval is a proper-divisor subset sum, whose complement represents $n$.

## A low-excess obstruction at bounded near spread

A missing actual excess must satisfy $2m\le e<R$, since the full core digits attain every positive $e<2m$ congruent to 6 modulo 12. They also contain $[18,2m-24]$ except possibly within $[m-23,m+17]$. [Core digit calculation](anchor105_four_fringe.md)

First suppose $H>40$. Set
\[
c_0=18+L-p_2,\qquad t=\lfloor(e-c_0)/p_2\rfloor,\qquad s=e-tp_2.
\]
For sufficiently large $P$, $c_0+p_2<2m$ and $1\le t\le R/p_2<T-18$. If $t-1$ is a proper core digit, use it at scale $p_2$ and use the digit 1 at either $P$ or $L$. The resulting residuals differ by $H$ and both lie in $[18,17+L+H]\subseteq[18,2m-24]$. The inclusion follows from $L+H\le1.4P$ for $H\le P/5$, and from $L+H\le1.5P$ and $2m>36P/23$ for $H>P/5$. One residual avoids the possible hole interval of diameter 40.

Otherwise $t-1$ is 2, 14 or 17. Both $t$ and $t-3$ are proper core digits. Use $t$ at scale $p_2$, giving residual $s\in[18,17+L]$. If it is missing, it lies in $[m-23,m+17]$. Instead use $t-3$ at scale $p_2$ and digit 3 at whichever endpoint is farther from $p_2$. The residual moves by at least $3H/2>40$ and at most $3H$. It stays in $[18,2m-24]$ for $P\ge10^7$ because $m-3H>(3/76)P$. This last inequality follows from the lower bound on $m$ by minimizing $3(1+y)/(4+3y)-3y$ on $0\le y=H/P\le1/4$. The moved residual therefore belongs to the full core digits. In either construction the chosen layers are disjoint and all weights used are proper in $n$.

If $H\le40$, take $t=\lfloor(e-m/2)/P\rfloor$ instead. Then $1\le t\le R/P<T$. If $t$ is a proper digit, place it at either endpoint. Otherwise $t-1$ is a proper digit, and can be placed at either endpoint with digit 1 at $p_2$. Both residuals lie in $[m/2-tH,m/2+P]\subseteq[18,2m-24]$ for $P\ge10^7$. In fact
\[
tH\le (37+18H/P+18/P)H+P/4+41,
\]
while $m>3P/4$. If both residuals are missing, their separation is at most 40. Their separation is at least $(t-1)H$, so $t\le7$ since $H\ge6$. The smaller of the two shifts is either $tP$ or $tP+(p_2-P)$. A missing excess is consequently confined to
\[
e=m+tP+s,
\qquad 1\le t\le7,\qquad -23\le s\le17+H,
\qquad H\le40.
\]
In fact only $t=1$ survives. The possible holes in the residual window, measured from $m$, lie in
\[
E=\{-20,-8,-4,-2,2,14\},\qquad O=\{-23,-5,-3,-1,17\},
\]
with $E$ used for odd $t$ and $O$ for even $t$, since $e$ is even and the primes are odd. Every $t$ between 1 and 7 except 2 is a proper digit. For each attained $t$, the endpoint allocations give residuals separated by $tH$. If $t=7$ the separation exceeds 40. If $t=5$ or $6$, no pair in the respective hole list has difference $tH$ for even $H\ge6$. For $t=4$ the only possible pair is $-23,17$ at $H=10$. Placing the digit at $p_2$ produces an intermediate remainder, and its shift from the upper hole is a positive multiple of 8, unlike the differences 18, 20 and 22 to the possible interior holes. For $t=3$, the only possibilities are $H=6$ with hole pair $-20,-2$ or $-4,14$. Using digit 1 at all three primes shifts the upper residual by $(p_2-P)+H\in\{8,10\}$, giving an attained residual in each case.

For $t=2$, the three sums of two distinct near primes leave three residuals in the correct interval. If they all miss, write their offsets from $m$ as $s_1<s_2<s_3$ in $O$. Then $p_2-P=s_2-s_1$, $H=s_3-s_1$, and $e=m+2P+s_2-s_1+s_3$. Since $e\equiv6\pmod{12}$ and $m\equiv3\pmod{12}$, we must have $2P+s_2-s_1+s_3\equiv3\pmod{12}$. The following finite check excludes these configurations using only that the three primes are coprime to 3.

```python
from itertools import combinations

for s1, s2, s3 in combinations((-23, -5, -3, -1, 17), 3):
    middle, spread = s2 - s1, s3 - s1
    if spread < 6:
        continue
    for residue in (1, 5):
        assert ((2 * residue + middle + s3 - 3) % 12
                or (residue + middle) % 3 == 0
                or (residue + spread) % 3 == 0)
```

Thus any missing actual excess in this family has $e=m+P+s$ with $s\in E$. Its three near primes are center primes $e-m-s_i$ with distinct $s_i\in E$. It lies in the existing affine fringe $2m\le e\le3m-121$ for $m\ge10^8$, since $P<4m/3$. In the distant case $q>5P/4$, the fourth prime is either above $e$ or equals $e-17$ when 17 is an actual low hole. It cannot be another center prime because every center prime is within 34 of $P$. The unresolved identity is
\[
A\sigma(q^j)-Bq^j=e/2,\qquad
A=(m-3)\sigma(h),\quad B=mh.
\]
The existing lattice analysis bounds $m$ at each fixed shift $e-2m=P-m+s$. The above argument does not bound that shift as $m$ varies. [Exact affine fringe](anchor105_four_fringe.md) · [Fixed-shift lattice audit](affine_gap_resonance_audit.md)

## The seed $m=105$

The reciprocal bound gives $18P<840$, so $P<47$. If $P\le29$ the first prime power is a seed and the three-tail theorem applies. For $P=31$ there is no three-prime support with $L\le5P/4$. For $P=37,41,43$ the only such triples are respectively $(37,41,43)$, $(41,43,47)$ and $(43,47,53)$. The saturated index excludes the latter two even at their first possible fourth primes, 53 and 59. For $(37,41,43)$, the saturated normalized index of the prefix is $65231/66150$, giving $q<66150/919<72$. This leaves $q=47,53,59,61,67,71$.

The same interval construction applies with $T=87$, $W=51$, $J=0$ and $R=1458$. For the single scale 41, the previous interval has length $87(1+37+43)-2R>82$. At higher scales, the replacement by a smaller absent prime still works. In the initial-segment cases the earlier-scale sum divided by the new scale is at least $3/43$, and $87(3/43)>2+2R/37^2$. The omitted weights in the base and final layers fit because $N\ge105\cdot37\cdot41\cdot43$, $U\ge(29/35)N$ and $q\le71$. In particular $U-2R>2Lq$, so the final interval covers all actual excesses at least $R$. The exact exponent-box check of the six supports yields eight nondeficient corners, seven deficient leaves and nine splits. Its smallest positive corner excess is $337386>R$. Each nondeficient corner therefore represents the target, and that representation scales throughout its box. [Exact seed checker](far_four_seed.py)

## The remaining small deficiency-six core

At a failed first width and below $10^8$, the exact divisor-sum sieve for $35u-32\sigma(u)=1$ gives only $m=1155$. Its bounds are $1115\le P<1540$ and $L\le5P/4$. Here $W=1113$ and $J\le(P-1114)/6+1$. It follows that
\[
R\le18+(83/2)P+P(P-1114)/6<0.084P^2<200000.
\]
The first three layers and scale $p_2$ join as before. The higher-degree scale bounds above hold with errors at most $18/P$. For supports of size one or two, the inequality follows from $42/19-18/P>2+2R/P^2$. For support size three, use $t\ge P^3$ and $39/19-18/P>2+2R/P^3$. Replacement by a smaller absent prime also fits. Thus the same base interval and gap bound hold throughout the small-core range.

The exact near-triple exponent boxes either have a nondeficient lower corner or have saturated index strictly below 2. Nondeficient lower corners are handled by the three-tail theorem. On each deficient box the saturated index gives an integer upper bound on $q$, at most $14385837$ among all boxes. Now $N\ge1155P^3$, $U\ge(1149/1155)N$ and $L\le1925$, so $U-2R>2Lq$ throughout. The omitted base and final weights also fit in the recurring interval, since $N/P$ and $Nq^{j-1}$ are smaller than the respective interval lengths. The resulting interval represents every actual excess at least $200000$.

For a single near-triple box with lower corner $h_0$, put $A_0=1152\sigma(h_0)$ and $D_0=1155h_0-A_0$. At exponent one on $q$, the excess is exactly $2(A_0-D_0q)$. This closes all smaller $q$ for which it is at least $200000$ in one step, since the resulting representations scale throughout the exponent boxes. The remaining $q$ are checked by successive exponent splits. The least positive excess at the individual corners was $112147602$, so every positive corner excess lies in the certified interval. [Exact small-core checker](far_four_small.py) · [Earlier small-prefix sieve](anchor105_three_audit.md)

The [conic obstruction](exceptional_conic.md) now eliminates the exceptional last prime equal to $e-17$. See the [combined case map](four_tail_cases.md) for all four prime configurations.
