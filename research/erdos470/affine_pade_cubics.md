# Two small polynomial remainders at the near primes

Consider three distinct offsets from $\{-14,-2,2,4,8,20\}$, with tail factors $(x+c_i)^{a_i}$ of positive exponents and a last prime power $q^b$. Let $m<x$ be a deficiency-six core, $e=m+x$, and $q>x+20$. Put $h=\prod_i(x+c_i)^{a_i}$, $S=\sigma(h)$ and $N=\deg h=\sum a_i$. On an unbounded sequence with $q=o(x^2)$, these remainders imply $b\le3$ eventually if $N\ge5$. For $b=3$ they rule out comparable $q$ and $x$ and require $q=\Theta(x^{5/4})$ when the truncated near profile is fixed. At $N=3,b=2$ they rule out an unbounded sequence with comparable $q$ and $x$ by a separate quartic argument. [Coefficient and factorization checker](affine_pade_cubics.py) · [Affine-line exclusion](affine_gap_slopes.md)

Write $A=(m-3)S$, $B=mh$, and $E=e/2$. The last-prime equation $A\sigma(q^b)-Bq^b=E$ gives
\[
Z=Aq-B(q-1)>0,\qquad Zq^b=A+E(q-1),\qquad q\nmid Z.
\]
The last property follows from $Z\equiv B\pmod q$, since $q>x+20$ exceeds every prime dividing $h$ and exceeds $m$. For any integral polynomial $C$, let $D=CS\bmod h$ be its remainder. This is an integral polynomial because $h$ is monic. In particular $ZC\equiv(m-3)qD\pmod h$ at the actual center.

## The small remainders

Put $A_j=[x^{-j}](S/h)$. The degree-one polynomial $C_1=A_1x-A_2$ has remainder $D_1/h=\delta/x^2+O(x^{-3})$, where $\delta=A_1A_3-A_2^2$. For $j=2,3$, put
\[
C_j=\delta x^j+(A_2 A_{j+1}-A_1 A_{j+2})x+(A_2 A_{j+2}-A_3 A_{j+1}).
\]
This cancels the $x^{-1}$ and $x^{-2}$ coefficients of $C_jS/h$, hence $\deg D_j\le N-3$. Also $D_2/h=T/x^3+O(x^{-4})$, where $T$ is the determinant of the matrix with rows $(A_1,A_2,A_3)$, $(A_2,A_3,A_4)$, $(A_3,A_4,A_5)$. If $T\ne0$ then
\[
C_2D_3-C_3D_2=-\delta T h.
\]
Indeed the left-hand polynomial is divisible by $h$ and has degree $N$ with the stated leading coefficient.

The coefficients $A_1,\ldots,A_5$ depend only on $\min(a_i,5)$. The contribution of $(x+c_i)^{-j}$ to $[x^{-k}](S/h)$ before multiplying the local factors is $\binom{k-1}{j-1}(-c_i)^{k-j}$ for $1\le j\le k$. For all 2,420 truncated profiles with $N\ge5$, the checker verifies $\delta\ne0$. In 2,412 profiles $T\ne0$. The other eight have $C_2=\delta(x+d_1)(x+d_2)$ with $|d_i|\le20$. These eight are the cases where the cubic and quadratic share a factor: if $T=0$, then $xC_2$ satisfies the two cancellation conditions, so $C_3-xC_2$ is a scalar multiple of $C_2$. In the split cases $q\nmid C_2(x)$ for sufficiently large $x$, since $q>x+20$ and $\delta$ is fixed by the profile.

All the remainder estimates are uniform in the near exponents. Each local geometric ratio has a uniform expansion through $x^{-5}$, including its remainder, by truncating the geometric sum and expanding $(x+c_i)^{-j}$ at infinity. Its polynomial part is exactly the Euclidean quotient after multiplication by $C_j$. Also $Z/h=O(x/q^b)$ uniformly for $N\ge5$, since $S/h=1+O(x^{-1})$ and $E(q-1)/h=O(x^3/(x-20)^5)$. If $q^b/x^4\to\infty$, each of $ZC_j$ and $(m-3)qD_j$ is $o(h)$ for $j=2,3$, so their congruences become equalities. For $T\ne0$ these two equalities contradict the determinant identity. For $T=0$ even the quadratic equality would force $q\mid C_2(x)$. This already excludes $b\ge5$, and $b=4$ when $q/x\to\infty$.

## Comparable last primes

Assume $q=\Theta(x)$ along a subsequence. The excess equation and the leading expansion $S/h=1+3/x+O(x^{-2})$ give, with $\rho_x=q/x$ and $\lambda_x=m/x$,
\[
\lambda_x=\frac{3\rho_x}{1+3\rho_x}+O(x^{-1}).
\]
To see this, abundance keeps $m/x$ away from zero and $Z=B-(B-A)q$ implies $1/q=3/m-3/x+O(x^{-2})$. On a further subsequence $\rho_x\to\rho>0$, so $\lambda_x\to\lambda\in(0,1)$.

For $b=4$ the quadratic congruence is already an equality because $ZC_2/h=O(x^{-1})$. Substituting $Zq^4=A+E(q-1)$ into it forces $\rho_x^5=\delta/T+O(x^{-1})$. If $T=0$ the dominant coefficient $\delta$ would have to vanish. The integer quotient $J_3=(ZC_3-(m-3)qD_3)/h$ tends to $\delta\lambda/\rho^4$, so its limit $j_3$ is a nonzero integer. Therefore $\rho^5\in\mathbb Q$ and $\rho^3+3\rho^4=3\delta/j_3\in\mathbb Q$. If a positive real fifth root of a rational is irrational, it has degree five over $\mathbb Q$: its conjugates are itself times fifth roots of unity, so a lower degree $d$ would force its $d$th power to be rational by taking the absolute value of the constant coefficient of its minimal polynomial. This contradicts the equation of degree four. Thus $\rho$ and $\lambda$ are rational.

For $b=3$ the integer quotients $J_1,J_2$ instead tend to $j_1=-\delta\lambda\rho$ and $j_2=\delta\lambda/\rho^3$, respectively. Each limit is nonzero. Their quotient gives $\rho^4=-j_1/j_2\in\mathbb Q$ and $\rho^2+3\rho^3=3\delta/j_2\in\mathbb Q$. The latter equation forces degree at most three. Degree three is impossible by the same constant-coefficient argument because $\gcd(3,4)=1$. At degree two it forces $\rho^2\in\mathbb Q$, and then the cubic equation forces $\rho\in\mathbb Q$ as well. Also $-J_1/J_2=\rho_x^4+O(x^{-1})$.

In both cases the quantitative equation gives $\rho_x=\rho+O(x^{-1})$, so $m=\lambda x+O(1)$. The bounded intercept lies in a fixed rational lattice, reducing an infinite subsequence to one affine line. The affine-line exclusion then gives a contradiction.

## The remaining scale at exponent three

When $b=3$ and $q/x\to\infty$, the quadratic congruence is exact because $ZC_2/h=O(x^3/q^3)=o(1)$. The eight split cases remain impossible by $q\mid C_2(x)$. For the other profiles substitute $Zq^3=A+E(q-1)$ into the equality and divide by $(m-3)h x^2$ to obtain $q^4/x^5\to\delta/T>0$. In particular $q=\Theta(x^{5/4})$. If $s=x-m$, the leading index then gives $1/q\sim 3s/(mx)$, so $s=\Theta(x^{3/4})$.

## Squarefree near tail with a comparable prime at exponent two

Suppose $N=3$, $b=2$, and $q=\Theta(x)$ along an unbounded sequence. The parameters $\rho_x=q/x$ and $\lambda_x=m/x$ still satisfy the displayed leading relation. Pass to a subsequence with $\rho_x\to\rho\ge1$ and $\lambda_x\to\lambda>0$. Here $C=C_1=3x-A_2$ and $D=CS\bmod h$ is linear with leading coefficient $\delta>3$. As the polynomial quotient $(CS-D)/h$ is $C+9$, the integer quotient
\[
J_1=\frac{CZ-(m-3)qD}{h}=(m-3)q(C+9)-m(q-1)C
\]
tends to $\lambda(3/\rho^2-\delta\rho)<0$. It is eventually a fixed negative integer $j$. Hence $m(C+9q)=j+3q(C+9)$. Eliminating $m$ from the exponent-two equation gives the quartic
\[
F_j(x,q)=6Dq^3+2j(S-h)q^2+(2jS-3(C+9)-9x)q+2jS-6CS-j-xC=0.
\]
Its leading homogeneous part is $2x(3\delta q^3+3j xq^2+jx^2q-9x^3)$. Define $P_j(r)=3\delta r^3+3jr^2+jr-9$.

For $j\ne0$, the coefficients of $F_j$ as a polynomial in $q$ have no common nonconstant factor in $\mathbb Q[x]$. A common zero would give $D=S-h=0$, hence $h=S=0$ from $D=C(S-h)-9h$. The squarefree polynomials $S$ and $h$ have disjoint roots. If $F_j$ is reducible over $\mathbb Q(x)$, it has a rational-function root in $q$ because it is cubic in $q$. Comparing degrees at $x=\infty$ forces that root to have a finite nonzero rational limit after division by $x$. A lower growth order leaves the quartic constant term uncancelled, and a larger order leaves the cubic-in-$q$ term uncancelled. Thus $P_j$ would have a rational root.

For a rational root $a/b$ in lowest terms with $b>0$, the numerator divides 9 and the denominator divides $3\delta$. The value $-1/3$ is never a root. Substituting gives $j=(9b^3-3\delta a^3)/(ab(b+3a))$. This leaves only 24 negative integer parameter rows over the 20 offset triples. Exact polynomial factorization verifies that each of their quartics is irreducible and each $P_j$ has simple roots. For every other $j<0$, the cubic $P_j$ is irreducible, hence has simple roots, and the rational-root argument proves that $F_j$ is irreducible. Run `python affine_pade_cubics.py` in the python-flint environment to check both calculations. [Exact checker](affine_pade_cubics.py)

For completeness the resulting finiteness follows directly by the Runge argument. Put $u=1/x$ and $r=q/x$. Then $u^4F_j(1/u,r/u)$ specializes to $2P_j(r)$ at $u=0$. The three simple roots give convergent power-series branches there. Their expansions can be computed simultaneously over the three-dimensional rational algebra $\mathbb Q[t]/(P_j(t))$, starting with $r(0)=t$, since the derivative is invertible in that algebra. For a polynomial $G(x,q)$ of total degree at most four, requiring all four negative Laurent coefficients of $G(1/u,r(u)/u)$ to vanish imposes at most twelve rational linear conditions in its fifteen coefficients. The solution space therefore has dimension at least three. It contains $1$ and $F_j$, so choose $G$ outside their span. Along our sequence $G(x,q)$ is bounded, and its values lie in a fixed rational lattice because $x,q$ are integral. Some value $g$ therefore repeats on an unbounded subsequence. But $F_j$ and $G-g$ have no common factor, by irreducibility and the choice of $G$. Their resultant in $q$ is a nonzero polynomial in $x$, so they cannot vanish together at infinitely many $x$. This excludes the comparable sequence.
