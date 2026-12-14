# Exact prime powers in an odd number of excess two

Write an odd integer as $n=mp^a$ with $p$ prime and coprime to $m$. Let $S=1+p+\cdots+p^a$. If $\sigma(n)=2n+e$, then
$$
 S\mid 2m+ep.
$$
Indeed, $S\mid 2mp^a+e$, and $p^{a+1}\equiv1\pmod S$. This divisibility holds for any nonnegative excess. [Lean, localPowerDividesCofactor](SquareSuccessorSemiprime.lean)

Assume $e=2$ and $p^a>m$. For $a=1$ and $m>1$, multiplicativity gives
$$
 (p+1)(2m-\sigma(m))=2m-2.
$$
The positive quotient is less than two. Hence $p=2m-3$ and $\sigma(m)=2m-1$. Conversely, any odd almost-perfect $m>3$ with $2m-3$ prime gives an odd weird number $m(2m-3)$. An odd integer of excess two is weird because its proper divisors cannot represent 2. [Lean, both implications](Excess.lean)

For $a\ge2$, $S\ge p^a+p+1$, so the positive multiple $2m+2p$ lies strictly below $2S$. Therefore
$$
 S=2(m+p),\qquad \sigma(m)=p^a-2p+2.
$$
The second identity follows by multiplying it by $S$ and using $(p-1)S=p^{a+1}-1$. Since $S$ is even, $a$ is odd. The divisor sum of $m$ is odd, so its odd divisors pair by complementation except for a square root. Thus $m=x^2$. Writing $a=2k+1$ gives
$$
 (p^{k+1})^2-2(p-1)x^2=2p(p-1)+1.
$$
If $p=2t^2+1$, the left side is the difference of two integer squares. Put $Q=p^{k+1}\ge p^2$. Its least possible positive difference from a smaller square is $2Q-1\ge2p^2-1>2p(p-1)+1$. This excludes this entire family of primes at odd exponents at least three. [Lean, noDominantPowerTwoSquarePlusOne](SquareSuccessorSemiprime.lean)

## The exact cube and five elliptic curves

A stronger restriction holds for $a=3$ whenever the cofactor $m=x^2$ is square. Drop the assumption that the cube exceeds its cofactor. Define
$$
 j=\frac{2(m+p)}{1+p+p^2+p^3},\quad t=(p+1)/2,\quad z=(x-1)/2.
$$
Multiplicativity gives $\sigma(m)=jp^3-2(p-1)$, so $j$ is a positive odd integer. Substitution yields
$$
 z^2+z=jt^3-jt^2+(j-1)t/2.
$$
In particular $j=1$ gives $z^2+z=t^3-t^2$, the curve 11.a3. Its integral points have first coordinate 0 or 1, whereas $t\ge2$. The reduction to the point is kernel-checked. The point classification uses the published elliptic curve data. [Lean, dominantCubeGivesCurvePoint](SquareSuccessorSemiprime.lean) · [LMFDB 11.a3](https://www.lmfdb.org/EllipticCurve/Q/11/a/3)

For the other small odd values, write $U=jt,V=jz$. Then
$$
 V^2+jV=U^3-jU^2+j(j-1)U/2.
$$
The following changes $U=X+r,V=Y+(1-j)/2$ give the indicated integral minimal models. These are integer translations in both directions, so the published integral points cover every solution. The final column lists every integral $X$ on the minimal model.

| $j$ | Cremona label | $r$ | Minimal model $Y^2+Y$ | Integral $X$ |
|---:|---|---:|---|---|
| 1 | 11a3 | 0 | $X^3-X^2$ | 0, 1 |
| 3 | 1521a1 | 1 | $X^3+3$ | −1, 3 |
| 5 | 16175e1 | 2 | $X^3+X^2+2X+14$ | −2, −1, 2, 3, 7, 38, 163 |
| 7 | 80213d1 | 2 | $X^3-X^2+5X+34$ | −2, 14 |
| 9 | 29979c1 | 3 | $X^3+9X+74$ | −3, 22 |

The only integral $t=(X+r)/j\ge2$ in the table are 8 and 33, both at $j=5$. They give composite $2t-1$. Hence $j\ge11$ and
$$
 m\ge\tfrac{11}{2}(1+p+p^2+p^3)-p>5p^3.
$$
The table calculation is an ordinary mathematical exclusion. It imposes no upper bound on the cube or its cofactor. [Cremona data, pinned revision](https://github.com/JohnCremona/ecdata/tree/6fedd3ab463a70e52061ebc0b04832ad19fd2e01/intpts)
