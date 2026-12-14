# Bounded-ratio curves at near exponent sum four and far exponent two

Consider an actual missing excess in the three-center affine fringe above a covered 105 core. As in the [fixed-exponent reduction](fixed_exponent_affine.md), write the excess as $e=m+x$, use three distinct offsets $c_i$ in $\{-14,-2,2,4,8,20\}$, put $s=x-m$, and let $q>x$ be the far prime. Fix a profile in which one near exponent is two, the other two near exponents are one, and the far exponent is two.

For each finite constant $M$ there are only finitely many admissible solutions with $q^2/x^3\le M$. Equivalently, this part of the fringe cannot supply an escaping sequence on which that ratio stays bounded. The proof uses the two exact Bézout identities and a rational series at infinity. The only profile checks are the two possible exceptional values of a fixed integer parameter. [Exact profile checker](affine_four_two_curve.py)

## The fixed quartic

Let $h$ and $S$ be the near product and its divisor sum as polynomials in $x$. Take integer polynomials $R,T$ and a positive integer $K$ satisfying $SR=K+hT$, $\deg R<4$. The profile checker gives $\deg R=3$ in all 60 cases. Let $a=[x^3]R=[x^3]T\ne0$. Put $\Sigma=q^2+q+1$ and $Y=2(m-3)\Sigma$. The two identities are
\[
KY=eR+jh,\qquad 2Km q^2=eT+jS,\qquad j\in\mathbb Z.
\]
Eliminating $m$ gives
\[
(2Kq^2-T)(xR+jh+6K\Sigma)-(2K\Sigma-R)(xT+jS)=0.
\]
After expansion, $SR-hT=K$ cancels the mixed terms. Dividing by $2K$ leaves
\[
F(x,q)=6Kq^2\Sigma+Aq^2-B\Sigma+j/2=0,
\qquad
A=xR+jh,\quad B=(x+3)T+jS.
\]
Write $C=B-A$. Then
\[
F=6Kq^4+6Kq^3+(6K-C)q^2-B(q+1)+j/2,
\qquad
[x^4]B=a+j,\qquad [x^3]C=3(2a+j).
\]
For the last identity, $T-R$ has degree two and leading coefficient $3a$, since $S/h-1=3/x+O(x^{-2})$.

Suppose an escaping sequence exists. Passing to a subsequence gives $x\to\infty$ and $s\to\infty$ by the [fixed-shift bound](affine_gap_asymptotic.md). The reciprocal abundance bound gives $m\gg x$. The hypothesis $q^2/x^3=O(1)$ gives $Y/h=O(1)$, while $eR/h=O(1)$. Therefore $j$ is bounded and can be fixed on a subsequence.

## Far prime of linear size

Write $A_*=(m-3)S$, $B_*=mh$ and $D=B_*-A_*$. The normalized deficiency satisfies
\[
D/B_*=\frac{3s}{mx}+O(x^{-2}).
\]
It is positive for large members of the sequence. For $E=e/2$, the exact exponent-two equation gives $A_*/D<q<A_*/D+1$. The first inequality follows from $E=(A_*-Dq)q+A_*<A_*$, and the second from $(B_*-Dq)q^2=A_*+E(q-1)>0$.

If $q/x$ is bounded on a subsequence, then $m/x$ has a subsequential limit $\lambda\in(0,1)$, as $\lambda=1$ would make $A_*/(Dx)$ diverge. On this subsequence $Y/h\to0$, so $j=-a(1+\lambda)$, making $\lambda$ rational. We also have $q/x\to\rho=\lambda/[3(1-\lambda)]$. Divide $h=(x/a+d)R+U$ over the rationals, with $\deg U\le2$. The first exact identity gives
\[
e+j(x/a+d)=\frac{KY-jU}{R}\ \longrightarrow\ \frac{2K\lambda\rho^2}{a}.
\]
The left side belongs to a fixed rational lattice, so it must equal this rational limit eventually. This puts $m$ on an exact rational affine line of slope $\lambda\in(0,1)$, excluded by the [affine-slope obstruction](affine_gap_slopes.md).

## The two possible larger branches

The remaining case has $q/x\to\infty$, and the bound on $A_*/D$ above forces $m/x\to1$. Since $eR/h\to2a$, the first identity gives
\[
q^2/x^3\ \longrightarrow\ (2a+j)/(2K).
\]
If the limit is positive, there are two high roots of $F$ with $q\sim\pm\sqrt{(2a+j)/(2K)}\,x^{3/2}$. This follows by rescaling $q=z x^{3/2}$ and dividing $F$ by $x^6$. The limiting polynomial has simple roots at the two nonzero values of $z$. If $a+j\ne0$, the two other roots are asymptotic to $-(a+j)x/[3(2a+j)]$ and to $-1$. They follow from the simple nonzero root after $q=zx$ and from the simple root after normalizing $F$ by $x^4$ with $q$ bounded. If $a+j=0$, the other two roots are bounded. Indeed, an unbounded root with $q=o(x^{3/2})$ would contradict $F/(x^3q^2)\to-3(2a+j)\ne0$, since $B$ then has degree at most three.

If the limit is zero, then $j=-2a$ and $\deg C\le2$. Divide by $x^4q$ on the escaping sequence to obtain
\[
q^3/x^4\ \longrightarrow\ -a/(6K).
\]
Consequently $a<0$. Rescaling $q=z x^{4/3}$ now gives three high roots, with leading values the three cube roots of $-a/(6K)$, and a remaining root tending to $-1$. The latter follows by normalizing $F$ by $x^4$ with $q$ bounded, which gives a simple root at $-1$.

## The larger roots cannot split off

Normalize $F$ by its constant leading coefficient $6K$ in $q$. Every factor can then be made monic in $q$, with polynomial coefficients in $x$. In the case of two high roots, a linear factor cannot contain one because its root would be a polynomial in $x$ with nonintegral growth exponent. A quadratic factor containing one must contain both, since summing one high root and one lower root would still have nonintegral growth exponent. Its complementary quadratic would have the form $q^2+L_1(x)q+L_0(x)$, and the high factor would be $q^2+(1-L_1)q+H_0(x)$ with $\deg H_0=3$.

When $a+j\ne0$, the low roots have linear and constant size, so both $L_0,L_1$ have degree at most one, with the same nonzero linear coefficient because the bounded root tends to $-1$. In the quartic, subtracting the coefficient of $q$ from the constant coefficient gives
\[
j/(12K)=(L_0-L_1)H_0-L_0(1-L_1).
\]
The cubic term forces $L_0=L_1$, and then the right side is $L_1(L_1-1)$, which cannot be constant. When $j=-a$, both low roots are bounded, so $L_0,L_1$ are constants and the same equation forces equality $L_0=L_1=u$. Comparing the coefficient of $x^3$ in the quartic gives $u=[x^3]B/(3a)$. Such a factor would require $12Ku(u-1)=-a$. The checker excludes this for all five profiles with $a>0$, which are the only profiles where $j=-a$ gives this high branch.

In the case of three high roots, no factor of degree at most two can contain one. The sum of any one or two high roots has a nonzero leading coefficient at the fractional exponent $4/3$, since two distinct cube roots of the same nonzero number cannot be opposite. A cubic factor containing a high root would therefore leave the low root as a linear factor, necessarily $q+1$. But $F(x,-1)=6K-C+j/2$, and the checker verifies that $C$ has degree two for every profile with $a<0$ and $j=-2a$. Thus the larger branches have no factor of $q$-degree at most two in the first case or at most three in the second case. These arguments apply to factorizations over $\mathbb C$.

## A rational polynomial tending to zero

The following argument gives the required finiteness directly. Let $t=x/q$. In the case of two high roots put $x=w/t^2$, $q=w/t^3$. Multiplying the quartic by $t^{12}$ makes it polynomial in $t,w$. At $t=0$ this equation is $6Kw^4-C_3w^5=0$, where $C_3=[x^3]C>0$. Along the high sequence $w\to6K/C_3$, its simple positive root. In the case of three high roots put $x=w/t^3$, $q=w/t^4$ and multiply by $t^{16}$. At $t=0$ the equation is $6Kw^4-B_4w^5=0$, where $B_4=[x^4]B=-a>0$. Again $w$ tends to its simple positive root $6K/B_4$.

In either case, the analytic implicit function theorem gives a convergent Taylor expansion for $w(t)$ with rational coefficients. The coefficients are rational by solving successively after the rational simple root. In the first case use all monomials $x^i q^k$ with $k\le2$ and $2i+3k\le8$. There are ten monomials and only nine Laurent coefficients of degrees $-8$ through zero to cancel. In the second case use $k\le3$ and $3i+4k\le21$. There are 23 monomials and only 22 such coefficients. In either case one can therefore choose a nonzero rational linear combination $G(x,q)$ whose value tends to zero along the specified branch.

Clearing denominators makes $G$ integer-valued at integer points. It must vanish eventually on the escaping sequence. Infinitely many common points of $F$ and $G$ with unbounded $x$ would require a common irreducible factor containing a high branch. This is impossible by the preceding factor bounds and the degree of $G$ in $q$. The contradiction proves the claimed finiteness in the bounded-ratio regime.

## Three exact quotient values are impossible

For a covered 105 core the values $j=-2a,-a,0$ are excluded at every center, including isolated points. This eliminates the exact quartic with three high roots and the exceptional two-high-root quartic $j=-a$. Other quotients retain the finiteness conclusion above.

Use $m=105u$, $\gcd(105,u)=1$, and $2m-6=192\sigma(u)$, so $105\mid m$ and $m\equiv3\pmod{96}$. The shift $x-m$ is divisible by 12. For each of the 60 choices of offsets and doubled prime, calculate the same $K,R,T,a$ as above. At each modulus $l=3,5,7,8$ require $q$ and all three $x+c_i$ to be units. Enumerate the allowed $m,x,q$ modulo $l$ and test the excess equation and both integer Bézout identities simultaneously. Working with integer polynomials also at divisors of $K$ preserves every actual solution.

| Quotient | First exclusion at 3 | At 5 | At 7 | At 8 |
| --- | ---: | ---: | ---: | ---: |
| $-2a$ | 44 | 12 | 4 | 0 |
| $-a$ | 44 | 13 | 3 | 0 |
| $0$ | 0 | 49 | 2 | 9 |

Each row covers all profiles, without a bound on $m,x,q$. A sequence whose ratio $q^2/x^3$ tends to zero with $q/x\to\infty$ would eventually have $j=-2a$ by the earlier argument, which the local tests exclude. [Exact replay](affine_four_two_residues.py)
