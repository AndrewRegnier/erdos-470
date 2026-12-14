# Finiteness for four affine center primes and one distant prime

Let $m$ be an odd deficiency-six core and $e=m+x$ the actual positive excess. Suppose four fresh near primes are $x+c_i$ at distinct offsets in $\{-14,-2,2,4,8,20\}$ and one further prime $q$ exceeds all four. Assume the near completion is deficient. For arbitrary positive exponents, the exact excess equation has only finitely many centers in this allocation. The proof gives finiteness and leaves the finite candidates unenumerated. The large-far branch at squarefree near support uses Siegel's theorem. [Exact certificates](four_center_remainder.py)

Write $h=\prod_i(x+c_i)^{a_i}$, $S=\sigma(h)$, $N=\sum_i a_i$, $k=h q^b$, and
\[
 A=(m-3)S,\qquad B_*=mh,\qquad \Delta=B_*-A>0,\qquad
 W=(m-3)q,\qquad Z=B_*-\Delta q.
\]
The exact identities are
\[
 A\sigma(q^b)-B_*q^b=e/2,\qquad
 Zq^b=A+(e/2)(q-1),\qquad Z=WS-m(q-1)h.
\]
In particular $q<B_*/\Delta$. Abundance and near deficiency imply $m\asymp x$ and $m\le(3/4)x+O(1)$ by the reciprocal bound and $S/h=1+4/x+O(x^{-2})$.

Write $J=S/h-1$, with first five coefficients $4,B,C,F,G$ in $1/x$. The near variance satisfies $\delta=4C-B^2>0$ on each exponent bucket. With $A_0=4x-B$ we have $E_0=A_0J-16=\delta/x^2+O(x^{-3})$. The signed identity
\[
 16(-2\Delta)=[32m-6(16+A_0)]hJ+6hE_0
\]
forces the integral bracket to be at most $-1$, since the left side is negative and $E_0>0$. For large $x$ we have $6E_0<J/2$, hence $\Delta/h\gg 1/x$ and $q=O(x^2)$. This is the signed four-prime estimate applied at the center $x$. [Short-residue identity](ClosePrimeSpread.lean)

Along an unbounded sequence, the five exponents are bounded uniformly. Freeze any subset at their actual exponents and saturate the others to get an uncancelled index $U/D$. For the least free prime power $v$, the saturation error is $O(1/(xv))$, and $e/k=O(1/(x^3v))$. The positive integer $(2m-6)U-2mD$ is therefore $O(D/v)$. Freezing this coordinate gives $v=O(D)$ and replaces $D$ by $O(D^2/x)$. The original denominator is $O(x^6)$, so five iterations bound every prime power by a fixed power of $x$. All prime bases are $\gg x$. We may henceforth fix the offsets and exponents on any unbounded sequence. [Uniform saturation argument](affine_exponent_budget.md)

## Excluding the quadratic far-prime scale and all affine lines

If $q\asymp x^2$, the bound $q<B_*/\Delta$ gives $\Delta/B_*=O(x^{-2})$. Thus $m=3x/4+O(1)$ and $t=x-4m/3$ can be fixed in $\frac13\mathbb Z$ along a subsequence. For any such fixed $t$ the normalized deficiency has expansion
\[
 \Delta/B_*=d/x^2+f/x^3+g/x^4+j/x^5+O(x^{-6}),
\]
where
\[
\begin{aligned}
 d&=16+4t-B,& f&=4t^2+16t+4B-C,\\
 g&=4t^3+16t^2+4Bt+4C-F,&
 j&=4t^4+16t^3+4Bt^2+4Ct+4F-G .
\end{aligned}
\]
These follow by multiplying $S/h$ by $1-4/(x-t)$. Deficiency requires $d>0$. Negative $d$ is impossible, and for $d=0$ the integral bracket in the signed identity is $-6d=0$, again impossible. Division gives $A/\Delta=P_2(x)+K/x+O(x^{-2})$ for a rational quadratic $P_2$, with
\[
 K=(-f^3+2dfg-d^2j)/d^4 .
\]
At $b=1$, $q=A/\Delta-e/(2\Delta)$, and the last term is $O(x^{2-N})=O(x^{-2})$. At $b\ge2$, $q-1=A/\Delta-Z/\Delta$ with subtraction $O(x^{2-2b})=O(x^{-2})$. The checker verifies $K\ne0$ for each positive $d$ on the lattice $t\in\frac13\mathbb Z$, using all 9,375 offset and exponent buckets. The integer $q$ or $q-1$ cannot approach the fixed rational lattice of values of $P_2$ with a nonzero discrepancy tending to zero. This excludes fixed $t$ and in particular gives $q=o(x^2)$.

On any rational affine core line $m=\lambda x+\mu$ with $0<\lambda<3/4$, the exact last-prime identities give $q=\rho x+\nu+O(x^{-1})$ for rational $\nu$, with $\rho=\lambda/(3-4\lambda)\ge1$. For $b\ge2$ use $A/\Delta<q<A/\Delta+1$ and the exact formula for $q-1$ above. The lower inequality follows since $q\le A/\Delta$ would give $A\sigma(q^b)-B_*q^b\ge A>e/2$. Discreteness forces exact equality $q=\rho x+\nu$ eventually.

As in the [three-center affine obstruction](affine_gap_slopes.md), let $t'=1/\rho\in(0,1]$, $z=\nu/\rho$, and write the full index as $1+a/x+b'/x^2+c'/x^3+O(x^{-4})$. Put $a=4+t'$, $h_i=\mathbf 1_{b\ge i}$, $b_0=B+4t'+h_2(t')^2$, and $c_0=C+Bt'+4h_2(t')^2+h_3(t')^3$. Then $b'=b_0-t'z$ and $c'=c_0-(4t'+2h_2(t')^2)z+t'z^2$. The checker certifies positivity of
\[
 16(ac_0-b_0^2)-t'[-2b_0+a(4+2h_2t')]^2
\]
on $0<t'\le1$ by the coefficient substitution $t'=w/(1+w)$ for all 3,645 buckets. Completing the square gives $ac'-(b')^2>0$. The excess equation implies
\[
 m=3x/a+3-3b'/a^2+3((b')^2-ac')/(a^3x)+O(x^{-2}),
\]
which contradicts exact affinity. The slope $\lambda=3/4$ was already excluded by the fixed-$t$ calculation.

## Small remainders and the cases $N\ge5$

Use $a=4$ and the moments
\[
 \delta=aC-B^2,\qquad
 M=\det\begin{pmatrix}a&B&C\\B&C&F\\C&F&G\end{pmatrix}.
\]
The exact checker finds $\delta\ge136$ and $M\ge22577$ across all 9,375 profiles. Define
\[
 C_1=ax-B,\quad C_2=\delta x^2+(BC-aF)x+BF-C^2,\quad
 C_3=\delta x^3+(BF-aG)x+BG-CF,
\]
and $D_i=C_iS\bmod h$. Then $D_1/h=\delta/x^2+O(x^{-3})$, $\deg D_2,\deg D_3\le N-3$, and $D_2/h=M/x^3+O(x^{-4})$. The determinant $C_3D_2-C_2D_3=\delta M h$ follows by divisibility by $h$ and leading coefficients. Also $(ZC_i-WD_i)/h$ is integral. Here $W=o(x^3)$ and $Z/h=O(x/q^b)$ since $q=o(x^2)$. If $q^b/x^4\to\infty$, both quotients for $i=2,3$ vanish, contradicting the determinant. Thus $q^b=O(x^4)$.

The case $q^b/x^4\to c>0$ uses the [conjugate-sign argument](affine_pade_low.md) since it depends on these two quotients and the last-prime identity, independently of the leading near coefficient. The quadratic quotient is zero and the cubic quotient eventually fixed, giving $W=v C_2$, $Z=v D_2$, and $m(q-1)=v T_2$ for constant rational $v\ne0$ and $T_2=(C_2S-D_2)/h$. Thus $q\asymp x$, $b=4$, and $m=3q+v(C_2-T_2)$. The resulting quadratic $3q^2+[v(C_2-T_2)-3]q-vC_2=0$ either gives an affine line, or forces the last-prime equation at the negative conjugate root. At that root $(m'-3)S$ is negative of order $x^{N+1}$, while $Z(q')^4>0$. Both cases are impossible. Hence $q^b=o(x^4)$ and $b\le3$ eventually.

Let $R=S^{-1}\bmod h$ over $\mathbb Q[x]$, $SR=1+hT$, $r=[x^{N-1}]R$, and $Y=2(m-3)\sigma(q^b)$. The quotients
\[
 u=(eR-Y)/h,\qquad v=(e(xR\bmod h)-xY)/h
\]
are in a fixed rational lattice. They are bounded at $N\ge6$ since $Y=O(x^5)$. Fix both to get $re=xu-v$. If $r\ne0$, this gives an affine core line. If $r=0$, then $u\to0$ and $eR=Y$ eventually, giving $eT=2mq^b$. Since $e<2q$ for large $x$ and $e$ is even, $q\nmid e$. Clearing a fixed denominator of $T$ and using divisibility by $q^b$ forces $m/x$ to take one of finitely many rational values. Either conclusion contradicts the affine obstruction.

For $N=5$, each of the 60 profiles has $r\ne0$. If $q^b=O(x^3)$, both inverse quotients are bounded and the same argument applies. Otherwise pass to $q^b/x^3\to\infty$, with $q^b=o(x^4)$. Then $b\in\{2,3\}$, $q/x\to\infty$ and $s=x-4m/3=o(x)$ tends to infinity. The normalized deficiency gives $q\sim x^2/(4s)$. We have $u\to7r/4$, so exactly $Y=eR-(7r/4)h=-3r s x^4/4+O(x^4)$. Consequently $q^b\asymp sx^3$ and $q\asymp x^{5/(b+1)}$. Now $Z,W=o(x^3)$, so $C_2Z=D_2W$ exactly. As $Z\equiv mh\not\equiv0\pmod q$, this gives $q\mid C_2(x)$.

Reducing the excess equation and $eR-Y=(7r/4)h$ modulo $q$ gives $(m-3)(2S-1)\equiv x+3$ and $7r/4\equiv2(m-3)T$, after omitting primes dividing the fixed rational denominators. Hence $q$ divides $(7r/4)(2S-1)-2(x+3)T$ as well. The checker verifies coprimality with $C_2$ in all 60 profiles, so $q$ must divide a fixed nonzero integer. This closes degree five.

## Squarefree near support

The remaining case $N=4$ has all near exponents one. Its inverse coefficient $r>0$, by Lagrange interpolation of $R$ at the roots of $h$. Each summand in the leading coefficient is the reciprocal of a product of positive factors $(c_j-c_i)(1+c_j-c_i)$.

If $q=O(x)$ and $b\le2$, the two inverse quotients are bounded and give a rational affine line. If $q/x\to\infty$ and $q^b=o(x^3)$, then $u\to7r/4$ and $Y=eR-(7r/4)h=-3r s x^3/4+O(x^3)<0$ since $s=x-4m/3\to\infty$. This contradicts $Y>0$. It handles the remaining $b=1$ sequence because $q=o(x^2)$.

If $b=3$ and $q=O(x)$, write $q/x\to\rho>0$ and $m/x\to\lambda=3\rho/(1+4\rho)$ on a subsequence. The integral quotients for $C_1,C_2$ converge to $-\delta\lambda\rho$ and $\delta\lambda/\rho^3$ respectively. Both are nonzero, and the errors relative to their expressions at $\rho_x=q/x,\lambda_x=m/x$ are $O(1/x)$. The first two limits give $\rho^4$ and $\rho^2+4\rho^3$ rational. If $\rho$ were irrational, its degree is at most three, and its conjugates all have magnitude $\rho$ since $\rho^4$ is rational. The absolute constant term of its minimal polynomial gives $\rho^d$ rational at degree $d$. Degree three is impossible because $\gcd(3,4)=1$, and at degree two the second rational expression then forces $\rho^3$ rational. Thus $\rho$ is rational, the ratio of the two quotients gives $\rho_x=\rho+O(1/x)$, and $m=\lambda x+O(1)$ with rational $\lambda$. Passing to an exact intercept again contradicts the affine obstruction.

If $q^b/x^3\to\infty$, necessarily $b=2$ or $3$. Now $Z=o(x^2)$ and $W=o(x^3)$, so the quadratic quotient is zero. Eliminating $m,Z$ from $C_2Z=D_2W$ and the exact last-prime identity gives the [same positive-genus curve](affine_power_curve.md)
\[
 6D_2 q^{b+1}=[3T_2+x(T_2-C_2)]q+6C_2S+xC_2 .
\]
The coefficients have degrees $1,\le2,6$. The single Newton slope $5/(b+1)$ is reduced, so the nonvertical component is geometrically irreducible and totally ramified over infinity. The checker finds at least 13 simple finite ramification points for $b=2$ and 19 for $b=3$, avoiding zeros of the three coefficients. The proof of the branch count and genus lower bound is the one in the linked curve argument. Siegel's theorem gives finiteness here.

## The squarefree boundary $b=2$, $q^2\asymp x^3$

Pass to $q^2/x^3\to c>0$. The first inverse quotient fixes $j=-u$ along a subsequence. Eliminating $m$ as in the [bounded-ratio quartic](affine_four_two_curve.md) gives
\[
 6q^4+6q^3+(6-G_0)q^2-B_0(q+1)+j/2=0,
 \quad B_0=(x+3)T+jS,\quad G_0=B_0-xR-jh.
\]
Here $[x^4]B_0=r+j$, and $[x^3]G_0=7r+4j=6c>0$. In the latter identity use $[x^2](T-R)=4r$ and $Y/h\to3c/2$. Two high roots have leading terms $\pm\sqrt{c}\,x^{3/2}$. If $r+j\ne0$, the other two roots have linear and constant size, with the constant root tending to $-1$. If $r+j=0$, both are bounded. These claims follow by the dominant balances at $q\asymp x^{3/2}$, $q\asymp x$, and bounded $q$, or by dividing by $x^3q^2$ when a lower root is unbounded and $r+j=0$.

A factor of $q$-degree at most two containing a high root must contain both high roots, since a monic factor has coefficients polynomial in $x$ and the fractional leading term cannot occur in its sum of roots. Write the low complementary factor as $q^2+L_1q+L_0$ and the high factor as $q^2+(1-L_1)q+H_0$, with $\deg H_0=3$ and $\deg L_i\le1$. Comparing the constant and linear coefficients after division by 6 gives
\[
 j/12=(L_0-L_1)H_0-L_0(1-L_1).
\]
The cubic term forces $L_0=L_1$, impossible when they grow linearly. If both are constant, then $j=-r$, and comparing the cubic coefficients in $x$ gives $L_0=L_1=[x^3]B_0/(3r)$. The exact checker excludes $12L_1(L_1-1)=-r$ at every offset set. Thus no factor of $q$-degree at most two contains a high root.

For completeness the [rational Laurent-series argument](affine_four_two_curve.md) applies directly. Put $t=x/q$, $x=w/t^2$, $q=w/t^3$. After multiplying the quartic by $t^{12}$, the specialization at $t=0$ is $6w^4-(7r+4j)w^5$. The high branch has $w(0)=6/(7r+4j)$, a simple rational root, and therefore has a convergent rational Taylor series. There are ten monomials $x^i q^k$ with $k\le2$ and $2i+3k\le8$, so some nonzero rational linear combination makes all nine Laurent coefficients from $-8$ through zero vanish. Its value tends to zero and is in a fixed rational lattice at integer points, hence equals zero eventually. An unbounded common zero sequence would force a common factor containing the high branch, which the factor check excludes. This closes the last degree-four case. [Exact certificates](four_center_remainder.py)
