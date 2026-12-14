# The fifth cyclotomic polynomial is five times a square only at one

The rational solutions of $p^4+p^3+p^2+p+1=5y^2$ are $p=1$, $y=\pm1$. In particular a local length-five divisor sum at a prime base cannot equal $5q^{2h}$.

For $p\ne1$ set $u=(p+1)/(p-1)$ and $v=5(u-1)^2y$. Substituting $p=(u+1)/(u-1)$ and clearing denominators yields

\[
v^2=25u^4+50u^2+5.
\]

Consequently $(X,Y)=(25u^2,25uv)$ lies on the elliptic curve

\[
E\colon Y^2=X(X^2+50X+125).
\]

We compute $E(\mathbf Q)=\{O,(0,0)\}$. The substitution would then give $u=0$, hence $v^2=5$, which is impossible over $\mathbf Q$.

## The two-isogeny descent

For a curve $Y^2=X(X^2+AX+B)$, with $B\ne0$ and $A^2-4B\ne0$, the square-class homomorphism $\alpha$ takes $(X,Y)$ with $X\ne0$ to $[X]$ in $\mathbf Q^\times/\mathbf Q^{\times 2}$, takes $O$ to 1, and takes $(0,0)$ to $[B]$. Its kernel is the image of the dual two-isogeny from the curve with coefficients $-2A,A^2-4B$. For the square-class homomorphism on the latter curve the kernel is the image of the forward isogeny. These assertions are the usual two-isogeny descent. For example, the forward map has first coordinate $X+A+B/X=(Y/X)^2$. Conversely, if the target first coordinate $X'$ is a nonzero rational square, recovering $X$ requires solving $X^2+(A-X')X+B=0$, whose discriminant is $(Y')^2/X'$. The target point $(0,0)$ lifts precisely when $A^2-4B$ is a square. The homomorphism follows by taking the product of first coordinates of the three intersections with a line, using $[B]$ when one intersection is $(0,0)$.

Only primes dividing $B$ can occur in the square class of $X$. At any prime where $X$ has negative valuation, the cubic term dominates and $3v(X)=2v(Y)$, so $v(X)$ is even. At a prime not dividing $B$ where $X$ has positive valuation, $X^2+AX+B$ is a unit and $v(X)=2v(Y)$ is again even.

For $E$, the possible classes are $1,5,-1,-5$. The first two occur at $O$ and $(0,0)$. If $X$ has class $-1$, write $X=-a^2/b^2$ with coprime integers $a,b$. Substituting gives

\[
w^2=-a^4+50a^2b^2-125b^4
\]

for an integer $w$, since the right side is an integer and is a rational square. Modulo 8 the right side is 7 if $a$ is odd and $b$ even, and 3 if $a$ is even and $b$ odd. Thus both are odd. Write $a^2=1+8s$ and $b^2=1+8t$. Modulo 32 the right side becomes

\[
-(1+16s)+18(1+8s+8t)+3(1+16t)\equiv20\pmod{32},
\]

which is not a square. Class $-5$ is also excluded, since multiplying by the class of $(0,0)$ would give $-1$.

The isogenous curve has coefficients $-100,2000$. Rescale its coordinates by $X'=4Z$ and $Y'=8W$ to write it as

\[
W^2=Z(Z^2-25Z+125).
\]

The rescaling is by a square in the first coordinate and preserves its class. The valuation argument now applies with the odd coefficient $125$, excluding the classes containing 2. The quadratic factor is positive when $Z<0$, which excludes a negative first coordinate. The image on this curve is also exactly $\{1,5\}$.

For the resulting index calculation, let $\phi\colon E\to E'$ and $\psi\colon E'\to E$ be the forward and dual isogenies, with $\psi\phi=[2]$. Both descent images have order two. The kernel point $(0,0)$ of $\psi$ has nontrivial square class on $E'$, so it does not belong to $\phi(E(\mathbf Q))$. It follows that

\[
[\psi(E'(\mathbf Q)):2E(\mathbf Q)]=[E'(\mathbf Q):\phi(E(\mathbf Q))]/2=1,
\qquad [E(\mathbf Q):2E(\mathbf Q)]=2.
\]

The rational two-torsion of $E$ consists of $O$ and $(0,0)$, since the other roots would have discriminant $50^2-4\cdot125=2000$, a nonsquare. The index and the Mordell–Weil theorem give rank zero.

## Torsion

The discriminant $16\cdot125^2\cdot2000$ shows good reduction at 3 and 11. Over $\mathbf F_3$, only $X=0$ contributes an affine point, so the group has order two. Over $\mathbf F_{11}$, the first coordinates $0,1,4$ each contribute one point and $3,5,6,7,8,10$ each contribute two, giving group order 16 including infinity. Reduction at 3 bounds the rational prime-to-3 torsion by two, and reduction at 11 excludes 3-primary torsion. Thus $E(\mathbf Q)$ has order two, as claimed.
