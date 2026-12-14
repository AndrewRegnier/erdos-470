# The fourth-power quartic

The integer solutions of \(2x^2=p^4+p^3+p^2-2p+1\) are \((p,x)=(1,\pm1)\). In particular, the equation has no prime \(p\). The proof uses the Mordell–Weil basis in the Cremona database and David's explicit lower bound for elliptic logarithms. The companion checker verifies the numerical inequalities using Arb ball arithmetic and the final finite checks using exact integers and rationals. [Checker](fourth_power_quartic.py)

## Elliptic curve and the two tails

Set \(u=p-1\), \(v=2x\) and \(Q(u)=2u^4+10u^3+20u^2+14u+4\), so \(v^2=Q(u)\). For \(u\ne0\), put

\[
 X=\frac{4v+14u+8}{u^2},\qquad
 z=X+7,\qquad y=\frac{(X^2-32)u-14X-80}{4}.
\]

Substituting for \(v\) in the quartic and cancelling \(u^2\) gives

\[
 (X^2-32)u^2-(28X+160)u-(16X+124)=0.
\]

The discriminant of this quadratic in \(u\) is \(64(X^3+20X^2+108X+152)\). Thus \(P=(z,y)\) belongs to \(E:y^2=z^3-z^2-25z+33\). For every rational image the recovery formula is

\[
 u=\frac{4y+14X+80}{X^2-32},\qquad X=z-7.
\]

The denominator is nonzero for rational \(X\). The Cremona database entry `48704 d 1 [0,-1,0,-25,33] 1 [] [-6:57:8]` gives \(E(\mathbb Q)=\mathbb ZG\) with \(G=(-3/4,57/8)\) and trivial torsion. Write \(P=mG\) and \(M=|m|\). [Cremona allgens data](https://raw.githubusercontent.com/JohnCremona/ecdata/6fedd3ab463a70e52061ebc0b04832ad19fd2e01/allgens/allgens.40000-49999)

In the short coordinate \(\xi=z-1/3=X+20/3\), define \(q(\xi)=\xi^3-(76/3)\xi+664/27\). It has three real roots \(e_1>e_2>e_3\) with \(e_1<5\). For real \(|u|\ge20\) we have \(u^4<Q(u)<4u^4\), by bounding \(10/|u|+20/u^2+14/|u|^3+4/u^4<1\). Because the two signs of \(x\) are equivalent for finding \(p\), take \(v=\sqrt{Q(u)}\) on both tails. Then \(X>4-14/20\), so \(\xi>e_1\). As \(u\to\pm\infty\), \(X\to4\sqrt2\) and the quadratic relation gives

\[
 (\xi,y)\longrightarrow P_0=(20/3+4\sqrt2,\ 20+14\sqrt2).
\]

The coordinate \(y\) is continuous and nonzero on each tail because \(\xi>e_1\), and its limit is positive. Differentiating \(X=(4v+14u+8)/u^2\), using \(2vv'=Q'(u)\) and the quadratic relation, gives \(vX'=-y\) on both tails.

Define \(I(a)=\int_a^\infty dt/\sqrt{q(t)}\) for \(a>e_1\) and \(\omega=2I(e_1)\) by the convergent integral at the endpoint. On the positive ordinate part of the identity component, the normalized real logarithm is \(\phi(P)=I(\xi(P))/\omega\). It extends as a group map to \(\mathbb R/\mathbb Z\), with the choice of sign that gives positive values on this branch. Both \(P\) and \(P_0\) lie on that branch. So does \(2G\), which has \((z,y)=(251761/51984,17023393/11852352)\). Put \(\alpha=\phi(2G)\) and \(\beta=2\phi(P_0)\). The derivative of \(I(\xi(P))/\omega\) with respect to \(u\) equals \(1/(\omega v)\). Integrating to the corresponding infinite endpoint, and using \(2P=m(2G)\), gives some integer \(n\) such that

\[
 0<|m\alpha-\beta-n|=2|\phi(P)-\phi(P_0)|
 \le \frac{2}{\omega |u|}.
\]

Both integrals are strictly positive in absolute value because the path has positive length and \(v\) is positive. The identity component and the quadratic points at infinity are treated by the same elliptic-logarithm method in Tzanakis. [Tzanakis, Acta Arithmetica 75 (1996), §§2–4](https://doi.org/10.4064/aa-75-2-165-190)

## Height bounds

Use the canonical height normalized by \(\hat h(P)=\tfrac12\lim_{j\to\infty}4^{-j}h(z(2^jP))\), where \(h(a/b)=\log\max(|a|,|b|)\) for a reduced fraction. The duplication coordinate is \(z(2P)=F(z(P))/H(z(P))\), with

\[
 F(Z)=Z^4+50Z^2-264Z+757,\qquad H(Z)=4Z^3-4Z^2-100Z+132.
\]

These polynomials have no common root because \(H=4f\) and \(F=f'^2+(1-2Z)H\), where \(f=Z^3-Z^2-25Z+33\) is separable. Let \(R\) be the absolute value of their resultant. The rows of its \(7\)-by-\(7\) Sylvester matrix have Euclidean norm less than \(2^{12}\), so \(1\le R<2^{128}\) by Hadamard's inequality.

For coprime integers \(a,b\) with \(b>0\), the gcd of \(b^4F(a/b)\) and \(b^4H(a/b)\) divides \(R\). Indeed it is coprime to \(b\), since \(b^4F(a/b)\equiv a^4\pmod b\), and the resultant Bézout identity gives divisibility by \(b^kR\) after clearing denominators for a suitable \(k\). Also,

\[
 b^4F(a/b)=a^4+b^2(50a^2-264ab+757b^2)\ge\max(|a|,b)^4,
\]

since completing the square in the parentheses leaves a multiple of \(b^2\) with coefficient \(757-264^2/200>1\). Therefore \(h(z(2P))\ge4h(z(P))-128\log2\) over \(\mathbb Q\). Iteration gives

\[
 \hat h(P)\ge\tfrac12h(z(P))-\frac{128\log2}{6}.
\]

The exact numerator of \(z(8G)\) has 292 bits, yielding
\(\hat h(G)\ge(291-128/3)\log2/128>1\). For a point from \(|u|\ge20\) the denominator of \(z\) divides \(u^2\), and the displayed formula for \(z\) and \(v<2u^2\) bound the unreduced numerator in absolute value by \(16u^2\). Hence

\[
 M^2\le\hat h(P)<\log|u|+17,\qquad
 0<|m\alpha-\beta-n|<20\exp(17-M^2),
\]

where the second inequality uses \(\omega>1/10\), verified by the checker.

The coefficient sum of the homogenized \(F\) is \(1072\) in absolute value and that of the homogenized \(H\) is smaller. The local height inequality therefore gives \(h(z(2P))\le4h(z(P))+\log1072\) over any number field. At archimedean places this uses the coefficient sum and at nonarchimedean places it uses integral coefficients. Thus \(\hat h(P)\le\tfrac12h(z(P))+\log1072/6\). Here \(h(z(2G))=\log251761\) and \(h(z(P_0))<\log13\), because \(z(P_0)=7+4\sqrt2\) is integral and both conjugates have magnitude below \(13\).

## The initial bound for the multiplier

Apply David's Theorem 2.1 over \(\mathbb Q(\sqrt2)\), with \(D=2\) and \(k=3\). Its Weierstrass model uses \((\xi,2y)\), with invariants \(g_2=304/3\), \(g_3=-2656/27\) and \(j=1755904/761\). The parameter \(h=\max\{1,h(1,g_2,g_3),h(j)\}\) is less than \(15\). Write \(\Omega=\omega/2\) for the full positive real period in this convention. Use the three logarithms \(\Omega\), \(\Omega\alpha\) and \(\Omega\beta/2\), so the linear form is \(L=\Omega(m\alpha-\beta-n)\). Their algebraic points are the identity and the negatives of \(2G\) and \(P_0\) in the Weierstrass uniformization. The sign leaves the heights unchanged. The canonical height for David's plane embedding is \(3\hat h\), by the pole divisor \(3[O]\) of the Weierstrass embedding. The preceding bounds make all three heights less than \(100\). [David, Mémoires de la S. M. F. 62 (1995), §2](https://www.numdam.org/item/MSMF_1995_2_62__1_0/)

Let \(s=e_1-e_3\), \(t_0=(e_2-e_3)/s\) and let \(K\) denote the complete elliptic integral with parameter \(t_0\), with \(K'=K(1-t_0)\) denoting its complement. The two periods have lengths \(2K/\sqrt{s}\) and \(2K'/\sqrt{s}\), one real and one purely imaginary. If necessary swap them with a sign to put \(\tau\) in the fundamental domain. The invariant area \(|\omega_1|^2\operatorname{Im}\tau\) is \(4KK'/s\), so the analytic term in David's condition (3) is at most \(3\pi K/(2K')<100\) for each of the three logarithms. The checker verifies this inequality directly. We may take \(\log V_i=100\) for all three parameters and \(\mathcal E=e\) in condition (4).

Suppose \(M\ge10^{200}\) and take \(B=2M+2\). The elementary bound \(|m\alpha-\beta-n|<1\) for \(|u|\ge20\) and \(0<\alpha<1/2\), \(0<\beta<1\) gives \(|n|\le M+2\). Hence \(B\) bounds the integer coefficients in absolute value and satisfies conditions (1) and (2). Since \(L\ne0\), David then gives

\[
 \log|L|>-10^{100}(\log B+\log(2e))(\log\log B+h+\log(2e))^4.
\]

Here the theorem's constant, including \(D^8\prod_i\log V_i\), is \(2.9\cdot10^{24}4^{18}4^{57.3}2^8 100^3<10^{100}\). The tail integral gives \(0<|L|\le1/|u|<\exp(17-M^2)\). Write \(T=\log M\). For \(M\ge10^{200}\), the first logarithmic factor is less than \(2T\) and the second is less than \(T\), from \(\log B<T+2\) and \(h<15\). The combined inequality \(M^2<17+2\cdot10^{100}T^5\) fails at \(M=10^{200}\), where \(T<500\), and continues to fail because \(e^{2T}/T^5\) increases for \(T>5/2\). Therefore \(M<10^{200}\).

## Continued fractions and finite verification

For a convergent \(a/b\) to \(\alpha\) and any preexisting bound \(M\le B_0\), the triangle inequality gives

\[
 b|m\alpha-\beta-n|\ge\|b\beta\|-B_0|b\alpha-a|,
\]

where \(\|\cdot\|\) is the distance to the nearest integer. In the two successive reductions the checker finds convergents satisfying

\[
 \|b\beta\|-B_0|b\alpha-a|>1/100,
 \qquad 20b\exp(17-J^2)<1/100.
\]

Thus \(M<J\). It first uses \((B_0,J)=(10^{200},24)\) and then \((24,6)\), with second denominator \(b=2556\). For interval evaluation the checker uses

\[
 \phi(P)=\frac{t R_F(1-t^2,1-t_0t^2,1)}{2K},
 \qquad t=\sqrt{\frac{s}{\xi(P)-e_3}},
\]

where \(R_F\) is Carlson's symmetric elliptic integral. This is the substitution \(t=\sqrt{s/(\xi-e_3)}\) in \(I(\xi(P))\). All radical arguments are positive on the branches used. Python-flint computes these quantities as Arb ball enclosures at 2048 bits, and the checker requires each comparison and integer rounding to be unambiguous.

The rational images from \(|u|\ge20\) are finite points of \(E\), so \(m=0\) is excluded there. Now only \(m=\pm1,\ldots,\pm5\) remain. The checker substitutes their exact coordinates into the recovery formula and finds no integral \(u\) with \(|u|\ge20\). Checking the 39 remaining integers \(-19\le u\le19\) gives only \(u=0\), \(v=\pm2\), hence \((p,x)=(1,\pm1)\).

Run `python3 research/erdos470/fourth_power_quartic.py` with `python-flint` installed. The checker was verified with Python 3.12 and python-flint 0.6.0.
