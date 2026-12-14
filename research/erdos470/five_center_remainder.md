# Finiteness for five affine center primes and one distant prime

Let $m$ be a covered 105 core of deficiency six, and suppose its completion has actual excess $e=m+x$. Take five distinct prime centers $x+c_i$ from the offsets $\{-14,-2,2,4,8,20\}$ and a sixth larger prime $q$. All tail exponents may vary. Under the bounded-diameter hypotheses of the five-layer fringe reduction, only finitely many growing centers can have an unrepresented actual excess in this allocation. The argument does not enumerate the finite remainder. [Fringe reduction](five_fringe_choices.md) · [Size and digit bounds](five_close_one_far.md) · [Exact checker](five_center_remainder.py)

Write $h=\prod_i(x+c_i)^{a_i}$, $S=\sigma(h)$, $N=\deg h$ when the exponent vector is fixed, and $k=hq^b$. The prefix $mh$ must be deficient, since otherwise the five-close theorem already supplies a representation. Its reciprocal bound gives $m\asymp x$, and the signed excess estimate gives $q=O(x^2)$. Also $m\equiv3\pmod{96}$ and $m+x\equiv6\pmod{12}$, so $x\equiv3\pmod{12}$.

## At least one near exponent exceeds one

If all five near exponents equal one, none of their successors may be divisible by 5 when $5\nmid x$, or by 7 when $7\nmid x$. Indeed $2(m-3)S\sigma(q^b)\equiv x$ modulo either prime. For modulus 5 the offsets are $1,3,2,4,3,0$, in order. Primality of five centers excludes $x\equiv2\pmod5$, the residue at which two centers would be divisible by 5. If $x\equiv0$, the center at offset 20 must be omitted. If $x\equiv1$, the offset 4 must be omitted for primality, but either offset −2 or 8 would give a successor divisible by 5. If $x\equiv3$, offsets 2 and 1 modulo 5 correspond to a forbidden center or a forbidden successor respectively. If $x\equiv4$, offsets 1 and 0 similarly conflict. Therefore $x\equiv0\pmod5$ and the omitted offset is 20.

For modulus 7 the surviving offsets $(-14,-2,2,4,8)$ give residues $(0,5,2,4,1)$. For every nonzero $x\bmod7$, one of these five residues makes a center or its successor divisible by 7. At $x\equiv0\pmod7$, the center at offset −14 itself is divisible by 7. This excludes the all-one vector at large $x$, and hence $N\ge6$.

## Uniform exponent budget

For any hypothetical growing sequence, the six actual prime powers have uniformly bounded exponents. To see this, freeze any subset of exponents at their actual values and bound the others by their saturated indices. Let $U/D$ denote the resulting rational upper index without cancellation. If a free prime power remains, let $v$ be the least actual free power. Each tail prime is $\gg x$ and at most $O(x^2)$, so the error between the upper index and the actual one is $O(1/(xv))$. Also $k\gg vx^5$. The positive integer
\[
 (2m-6)U-2mD
 =D\left(\frac ek+(2m-6)\left(\frac UD-\frac{\sigma(k)}k\right)\right)
\]
is therefore $O(D/v)$. Hence $v=O(D)$. Freezing this coordinate replaces $D$ by $Dv/(p-1)=O(D^2/x)$. The original denominator is $O(x^7)$, because the five near primes are $O(x)$ and $q=O(x^2)$. Applying this estimate six times bounds the powers by a fixed power of $x$, while their bases are $\gg x$. We may pass to fixed exponents and offsets on any growing sequence. [Related saturation argument](affine_exponent_budget.md)

## The scale $q\asymp x^2$

Put $A=(m-3)S$, $B_*=mh$, $\Delta=B_*-A>0$ and $Z=B_*-\Delta q$. The exact equations give
\[
 A\sigma(q^b)-B_*q^b=e/2,qquad
 Zq^b=A+(e/2)(q-1).
\]
In particular $q<B_*/\Delta$. If $q\asymp x^2$, then $\Delta/B_*=O(x^{-2})$. The leading expansion $S/h=1+5/x+O(x^{-2})$ implies $m=3x/5+O(1)$. After passing to a subsequence fix the integer $t=x-5m/3$. Denote the index coefficients after the leading coefficient 5 by $B,C,F,G$. The normalized deficiency at this line satisfies
\[
 \frac{\Delta}{B_*}=\frac d{x^2}+\frac f{x^3}+\frac g{x^4}+\frac j{x^5}+O(x^{-6}),
\]
where
\[
\begin{aligned}
 d&=25+5t-B, &f&=5t^2+25t+5B-C,\\
 g&=5t^3+25t^2+5Bt+5C-F, &j&=5t^4+25t^3+5Bt^2+5Ct+5F-G.
\end{aligned}
\]
These follow from $1-3/m=1-5/(x-t)$. In fact $d>0$. Negative $d$ contradicts deficiency. If $d=0$, the bracket $50m-6(25+5x-B)$ in the signed near-tail identity vanishes. The signed remainder is positive because $5C-B^2>0$ as checked below. This would make the prefix abundant.

For $d>0$, division gives $A/\Delta=P_2(x)+K/x+O(x^{-2})$ with $P_2\in\mathbb Q[x]$ quadratic and
\[
 K=\frac{-f^3+2dfg-d^2j}{d^4}.
\]
At $b=1$ we have $q=A/\Delta-e/(2\Delta)$, where the subtraction is $O(x^{2-N})=O(x^{-4})$. At $b\ge2$ we have $q-1=A/\Delta-Z/\Delta$, where the subtraction is $O(x^{2-2b})=O(x^{-2})$. The checker verifies that the numerator of $K$ has no integer zero $t$ with $d>0$ for all 18,744 near profiles, taking exponent buckets $1,2,3,4,\ge5$. Thus an integer $q$ cannot agree with the fixed rational polynomial up to a discrepancy tending to zero with a nonzero leading term. Since $q=O(x^2)$, excluding these subsequences gives $q=o(x^2)$.

## Two remainder identities and the fourth-power bound

Let $a=5$ and define $\delta=aC-B^2$ and
\[
 M=\det\begin{pmatrix}a&B&C\\ B&C&F\\ C&F&G\end{pmatrix}.
\]
The checker finds $\delta\ge1205$ and $M\ge8908724$ for all near profiles. Define
\[
 C_2=\delta x^2+(BC-aF)x+BF-C^2,\qquad
 C_3=\delta x^3+(BF-aG)x+BG-CF .
\]
For $D_i=C_iS\bmod h$, these choices cancel the first two inverse-power coefficients of $C_iS/h$, so $\deg D_i\le N-3$. The leading coefficient of $D_2$ in degree $N-3$ is $M$. The determinant identity is
\[
 C_3D_2-C_2D_3=\delta M h.
\]
It is divisible by $h$ by construction and has degree $N$ with the displayed leading coefficient. If $W=(m-3)q$, then $Z\equiv WS\pmod h$, so
\[
 (ZC_i-WD_i)/h\in\mathbb Z .
\]
Here $W=o(x^3)$ and $Z/h=O(x/q^b)$ by the last-prime equation. If $q^b/x^4$ tends to infinity, both quotients tend to zero, forcing $ZC_i=WD_i$ identically at those centers. Eliminating $Z$ contradicts the nonzero determinant and $W>0$. Therefore $q^b=O(x^4)$. [Related two-remainder proof](affine_pade_cubics.md)

## Reduction to a rational line

Take the rational inverse $R$ of $S$ modulo $h$ with $\deg R<N$, and write $SR=1+hT$. The inverse exists because at each root of $h$, every factor of $S$ is a nonzero geometric sum evaluated at an even integer. Set $Y=2(m-3)\sigma(q^b)$ and $r=[x^{N-1}]R$. The quotients
\[
 u=\frac{eR-Y}{h},\qquad v=\frac{e(xR\bmod h)-xY}{h}
\]
belong to a fixed rational lattice. Both are bounded because $Y=O(x^5)$, $e=O(x)$ and $N\ge6$. Fix their values on a subsequence. Since $xR\bmod h=xR-rh$, we have $re=xu-v$. If $r\ne0$, this makes $m$ rational affine in $x$.

If $r=0$, then $u\to0$, so $eR=Y$ eventually. Multiplication by $S$ gives $eT=2mq^b$. Choose a fixed integer $L>0$ clearing the denominators of $T$. Near deficiency gives $m\le3x/5+O(1)$, so $0<e<2q$ for large $x$. Also $e$ is even and $q$ is odd, so $q\nmid e$. Thus $LT/q^b$ is a positive integer bounded by $2L$, and fixing it forces a rational proportionality between $m$ and $x$.

## Affine lines are impossible

Suppose $m=\lambda x+\mu$ is a fixed rational affine line along a growing subsequence. Necessarily $0<\lambda\le3/5$. At $\lambda=3/5$, the fixed-shift calculation applies. In particular $d>0$, and the exact far-prime identities then give $q\asymp x^2$, already excluded. Otherwise $\Delta/B_*\sim(3/\lambda-5)/x$, giving
\[
 q=\rho x+\nu+O(1/x),\qquad \rho=\frac{\lambda}{3-5\lambda}\ge1
\]
with rational $\nu$. This follows by division of $A/\Delta$ and the exact far-prime formulas, with the extra constant one when $b\ge2$. Discreteness forces $q=\rho x+\nu$ exactly eventually.

Write $t=1/\rho\in(0,1]$, $z=\nu/\rho$, and let $I=\sigma(k)/k=1+a/x+b_0'/x^2+c_0'/x^3+O(x^{-4})$. With $h_i$ the indicator that the far exponent is at least $i$, we have
\[
\begin{aligned}
 a&=5+t,\\
 b_0'&=b_0-tz, &b_0&=B+5t+h_2t^2,\\
 c_0'&=c_0-(5t+2h_2t^2)z+tz^2, &c_0&=C+Bt+5h_2t^2+h_3t^3 .
\end{aligned}
\]
The coefficient of $z^2$ in $ac_0'-(b_0')^2$ is $5t$. Completing the square shows that twenty times this expression is bounded below by
\[
 20(ac_0-b_0^2)-t[-2b_0+a(5+2h_2t)]^2.
\]
The checker verifies positivity on $0<t\le1$ for all 4,374 exponent-bucket and offset profiles, by substituting $t=w/(1+w)$ and expanding with the denominator cleared. All coefficients are positive, with minimum 24,100. On the other hand the excess equation implies
\[
 m=\frac{3I}{I-1}+O(x^{-2})
  =\frac{3x}{a}+3-\frac{3b_0'}{a^2}
       +\frac{3((b_0')^2-ac_0')}{a^3x}+O(x^{-2}).
\]
The coefficient of $1/x$ is nonzero, contradicting the exact affine line. [Three-center antecedent](affine_gap_slopes.md)

Thus no unbounded sequence survives the stated five-center allocation. The obstruction is qualitative. The checker establishes the finite polynomial comparisons and root tests, with no bound or enumeration for the remaining centers.
