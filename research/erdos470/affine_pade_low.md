# Polynomial remainders at low degrees in the three-center fringe

Consider a putative unbounded sequence in the three-center branch with $q>e$. Fix the near offsets and exponents, and write $h$ for the monic near-power product, $S$ for its divisor-sum polynomial, $N=\deg h$, $e=m+x$, and $s=x-m$. The fixed-shift bound lets us pass to $s\to\infty$. The reciprocal bound gives $m\asymp x$, while the near deficiency gives $q=O(x^2/s)=o(x^2)$. Use the notation
\[
 A=(m-3)S,\quad B=mh,\quad \Delta=B-A,\quad
 Y=2(m-3)\sigma(q^b),\quad W=(m-3)q,\quad Z=B-\Delta q.
\]
The exact equations give
\[
 e=YS-2mhq^b,\qquad
 Zq^b=A+(e/2)(q-1),\qquad
 Z=WS-m(q-1)h .
\]
The second identity uses the geometric-series formula and shows $Z>0$. [Fixed-profile estimates](fixed_exponent_affine.md) · [Exact low-degree checks](affine_pade_low.py)

## Borderline fourth-power growth

Choose rational polynomials $C_2,C_3$ of degrees two and three, and let $D_i=C_iS\bmod h$, with $\deg D_i\le N-3$. Assume their determinant satisfies $D_2 C_3-D_3 C_2=\ell h$ with constant $\ell\ne0$. The quotients
\[
 j_i=(C_i Z-D_i W)/h
\]
lie in a fixed discrete rational lattice. If $q^b/x^4\to\infty$, then $Z=o(x^{N-3})$ and $W=o(x^3)$, so both quotients tend to zero and vanish eventually. The nonzero determinant then forces $W=0$, a contradiction. This gives $q^b=O(x^4)$.

Suppose $q^b/x^4\to c\in(0,\infty)$. Then $Z\asymp x^{N-3}$ and $W=o(x^3)$, so $j_2=o(1)$ and $j_3=O(1)$. Along a subsequence $j_2=0$ and $j_3=j$ is fixed. Eliminating $Z$ and $W$ gives
\[
 W=tC_2,\qquad Z=tD_2,\qquad m(q-1)=tT_2,\qquad
 t=j/\ell,\quad T_2=(C_2S-D_2)/h.
\]
Here the last identity follows from $Z=WS-m(q-1)h$. Positivity of $W$ gives $t\ne0$. Since $m\asymp x$, this forces $q\asymp x$, so $b=4$. The polynomial $T_2$ has the same quadratic leading coefficient as $C_2$ because $S,h$ are both monic of degree $N$.

Subtracting the two equations for $W$ and $m(q-1)$ gives $m=3q+t(C_2-T_2)$. Therefore $q$ satisfies
\[
 3q^2+[t(C_2-T_2)-3]q-tC_2=0.
\]
If this quadratic is irreducible over $\mathbb Q(x)$, it divides the polynomial in $q$ from $Zq^4=A+(e/2)(q-1)$ after substituting $m=3q+t(C_2-T_2)$ and $Z=tD_2$. Otherwise a nonzero resultant would preclude infinitely many shared solutions. The quadratic also has a negative root $q'$ of magnitude $\asymp x$ for all sufficiently large $x$ in the sequence. At this root the substituted $m'$ satisfies $m'-3=tC_2/q'<0$ with magnitude $\asymp x$. The right side of the excess equation is negative since $(m'-3)S$ has magnitude $\asymp x^{N+1}$ and $(e'/2)(q'-1)=O(x^2)$. Its left side $Z(q')^4$ is positive. Thus the quadratic is reducible over $\mathbb Q(x)$. Its roots belong to $\mathbb Q[x]$ by the rational-root property for a monic polynomial over $\mathbb Q[x]$. Any root taken along the sequence has degree one, since $q\asymp x$. Fixing one of these roots forces $m$ to be rational affine in $x$, excluded by the affine-slope and fixed-shift theorems. [Affine slopes](affine_gap_slopes.md) · [Fixed shifts](affine_gap_resonance_audit.md)

This proves $q^b=o(x^4)$ for every profile with such a nonzero determinant. The low-degree checker verifies it for all 20 profiles at $N=3$, all 60 at $N=4$, and all 120 at $N=5$. To see the constructions, let $R=S^{-1}\bmod h$. For $N=3$ take $(C_2,D_2)=(R,1)$ and $(C_3,D_3)=(h,0)$. For $N=4$ start from $(xR\bmod h,x)$ and subtract a multiple of $(R,1)$ to cancel the cubic term. Use $(C_3,D_3)=(R,1)$. For $N=5$ cancel the top two remainder coefficients using linear combinations of the remainders for $1,x,x^2,x^3$. The checker verifies the nonzero two-by-two minor and the determinant identity. At higher degrees the moment certificate finds eight truncated profiles with zero determinant. In each of these, $C_2$ splits into factors $x+d_i$ with $|d_i|\le20$. In both growth regimes $j_2=0$ forces $q\mid C_2(x)$ after clearing fixed denominators, since $Z\equiv mh\not\equiv0\pmod q$. This is impossible when $q>e>x+20$ and $x$ is sufficiently large. [Low-degree constructions](affine_pade_low.py) · [Moment certificate](affine_pade_cubics.md)

## Bounded quotients for $N\ge6$

Let $R=S^{-1}\bmod h$ and $r=[x^{N-1}]R$. Use two congruences arising from $e\equiv YS\pmod h$, with pairs $(R,1)$ and $(xR\bmod h,x)$. Their quotients
\[
 u=(eR-Y)/h,\qquad v=(e(xR\bmod h)-xY)/h
\]
are bounded for $N\ge6$, since $Y=O(x^5)$ and each first polynomial has degree at most $N-1$. They lie in a fixed rational lattice and hence can be fixed simultaneously on a subsequence. As $xR\bmod h=xR-rh$, they give $re=xu-v$. For $r\ne0$ this forces a fixed rational affine line.

If $r=0$ and $N\ge6$, the first quotient tends to zero, giving $eR=Y$ eventually. Write $SR=1+hT$ and clear a fixed denominator $K$ of $R$ and $T$. The excess identity gives $e(KT)=2Km q^b$. Since $q>e>0$, the integer $KT$ is divisible by $q^b$. The quotient is $2Km/e\in(0,K]$. Fixing its integer value forces a fixed rational slope for $m/x$. In both cases the affine-slope and fixed-shift theorems exclude an unbounded sequence. [Affine slopes](affine_gap_slopes.md) · [Fixed shifts](affine_gap_resonance_audit.md)

## The remaining growth range at $N=5$

The checker gives $r\ne0$ for all degree-five profiles. When $q^b=O(x^3)$, the quotients $u,v$ above are both bounded already at $N=5$, so the same affine-line argument applies. Otherwise pass to $q^b/x^3\to\infty$ and use the borderline result $q^b=o(x^4)$. Since $x<q=o(x^2)$, we must have $b\in\{2,3\}$ and $q/x\to\infty$. The bound $q=O(x^2/s)$ forces $s=o(x)$. Consequently $u\to2r$ and hence $u=2r$ eventually. As $R=r x^4+O(x^3)$ and $h=x^5+O(x^4)$,
\[
Y=eR-2rh=-r s x^4+O(x^4).
\]
Positivity of $Y$ and $s\to\infty$ imply $r<0$ and $q^b\asymp s x^3$. Since $b\ge2$, the exact last-power equation gives $A/\Delta<q<B/\Delta$, and the deficiency expansion gives $q\sim x^2/(3s)$. Thus $q\asymp x^{5/(b+1)}$. Now both $W$ and $Z$ are $O(x^{1+5/(b+1)})=o(x^3)$, using $Zq^b=A+(e/2)(q-1)$. The quadratic pair $(C_2,D_2)$ therefore gives
\[
(C_2Z-D_2W)/h=o(1).
\]
This quotient belongs to a fixed rational lattice, so $C_2Z=D_2W$ exactly for sufficiently large members of the sequence. After clearing fixed denominators, reduction modulo $q$ gives $q\mid C_2(x)$, since $Z\equiv mh\not\equiv0\pmod q$.

From $e=YS-2mhq^b$ we also get $(m-3)(2S-1)\equiv x+3\pmod q$. The equation $eR-Y=2rh$ and $SR=1+hT$ give $2r\equiv 2(m-3)T\pmod q$. These congruences hold after excluding primes dividing fixed denominators. Eliminating $m-3$ yields
\[
F=2r(2S-1)-2(x+3)T\equiv0\pmod q.
\]
For all 120 degree-five profiles the checker verifies $\gcd(C_2,F)=1$ over $\mathbb Q[x]$. An integral Bezout combination after clearing denominators then forces $q$ to divide a fixed nonzero integer. This contradicts $q>x\to\infty$ and proves finiteness throughout $N=5$. [Coprimality checks](affine_pade_low.py)

### Independent check on the diagonal $b=N\ge5$

For an alternative proof on this diagonal, the [finite-field inverse check](affine_inverse_degrees.py) covers 44,420 near profiles. In an escaping sequence the last power is largest, so the earlier [exponent budget](affine_exponent_budget.md) bounds the sorted near exponents by $5,9,17$. Over $\mathbb F_{1000000007}$ the checker verifies that the inverse of $S$ modulo $h$ has its maximal possible degree $N-1$ and that the remainder of $h$ on division by that inverse has degree at least three. The coprime specializations and nonzero leading coefficients make these lower bounds valid over the rationals.

Write the rational inverse as $R/K$ with $R$ integral. The integer $I=(K(m-3)q-RZ)/h$ is bounded since $q^N\ge x^N$, $Z=O(x^{N+1}/q^N)$, and $q=o(x^2)$. Fix $I$ on a subsequence. Then $Z+I\operatorname{quot}(h,R)=(K(m-3)q-I\operatorname{rem}(h,R))/R\to0$. The left side is on a fixed rational lattice, giving $K(m-3)q=I\operatorname{rem}(h,R)$ exactly. This contradicts $0<(m-3)q=o(x^3)$ and the certified degree of the remainder, including the case $I=0$.

## Squarefree near tail when $q^2\asymp x^3$

Let $N=3$, $b=2$, and pass to a subsequence with $q^2/x^3\to c>0$. Use $C=R=S^{-1}\bmod h$ and $T=(CS-1)/h$. The leading coefficient $r$ of $C$ is positive, and the quadratic quotient
\[
 j=(CZ-W)/h
\]
tends to $r/c$ because $q\asymp x^{3/2}$, $m/x\to1$, $Z\sim x/c$ and $W/h\to0$. Its values lie in a fixed rational lattice, so $j$ is eventually a fixed positive rational. Put $L=(T-C)q+C$. From $Z=WS-m(q-1)h$ we get
\[
 mL=3Tq+j,\qquad
 (m-3)L=3C(q-1)+j,\qquad
 ZL=3q(q-1)+j\big(q(S-h)+h\big).
\]
Inserting these into $Zq^2=(m-3)S+(e/2)(q-1)$ and cancelling $q-1$ gives the cubic
\[
 F_j(x,q)=
 6q^3+2j(S-h)q^2+
 [2jS-3T-x(T-C)]q+2jS-6CS-j-xC=0.
\]
The cancellation uses $(q(S-h)+h)q^2-S=(q-1)((S-h)q^2+S(q+1))$.

A rational-function root of $F_j$ in $q$ must be a polynomial in $x$ since the leading coefficient in $q$ is 6. Its degree must be two, with leading coefficient $-j$. Indeed $S-h$ has degree two with leading coefficient 3, the coefficient of $q$ has degree at most three, and the constant term has degree five with leading coefficient $-6r$. At integral degrees below two the constant term dominates, and above two the term $6q^3$ dominates. At degree two the coefficients of $x^5$ and $x^4$ then determine the remaining two coefficients of the candidate root. The checker constructs this candidate symbolically for all $j\ne0$. After clearing the powers of $6j^2$ in its denominator, the gcd of the resulting coefficients of $F_j$ in $\mathbb Q[j]$ is $j^9$ for each of the 20 triples. Thus the cubic has no rational-function root and is irreducible over $\mathbb Q(x)$. [Symbolic irreducibility checks](affine_pade_low.py)

To obtain finiteness directly, put $t=x^{-1/2}$ and $u=t^3 q$. At $t=0$, the polynomial $t^{10}F_j(t^{-2},t^{-3}u)$ specializes to $6ju^2-6r$, whose roots are simple. The positive branch is analytic at $t=0$ and starts at $u(0)=\sqrt{r/j}$. Compute its series over $\mathcal A=\mathbb Q[\eta]/(\eta^2-r/j)$ with constant term $\eta$. Sending $\eta$ to $-\eta$ sends this branch $u(t)$ to $-u(-t)$, since both solve the transformed equation and have the same constant term. Thus for a rational polynomial $G(x,q)$, the coefficient of $t^k$ in $G(t^{-2},t^{-3}u(t))$ belongs to the one-dimensional eigenspace of $\mathcal A$ with sign $(-1)^k$.

There are ten monomials $x^a q^b$ with $b\le2$ and $2a+3b\le8$. Making their rational linear combination $G$ bounded on the branch imposes at most eight rational linear conditions, one for each negative power of $t$. Choose a nonconstant such $G$. On the integer solutions in the sequence, $G(x,q)$ is bounded and lies in a fixed rational lattice. Fixing its value on an unbounded subsequence makes $G(x,q)-g$ and the irreducible $F_j$ vanish together. Their resultant is nonzero because $G-g$ is nonzero and has degree at most two in $q$. This is impossible for infinitely many $x$, proving finiteness in the critical range.
