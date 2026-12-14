# An affine choice of the core does not produce a moving-gap family

Write $x=m+s$ and take three primes at $x+c_i$, with distinct $c_i$ from $\{-14,-2,2,4,8,20\}$. Let the fourth prime $q$ exceed $x$ and allow all four exponents to vary. For each fixed rational line $m=\lambda x+\mu$, $0<\lambda<1$, only finitely many integer $x$ can satisfy the deficiency-six excess equation $\sigma(mk)=2mk+m+x$, where $\sigma(m)=2m-6$. The conclusion concerns this construction alone. Combined with the fixed-shift result it prevents a simple linear choice of the moving gap. [Integer coefficient checker](affine_gap_slopes.py) · [Fixed shift](affine_gap_asymptotic.md)

First the far prime would have to be affine as well. The near-prime power product $h$ has index $1+3/x+B/x^2+O(x^{-3})$, uniformly after specifying which exponents exceed one. Put $A=(m-3)\sigma(h)$ and $D=mh-A$. Then $A/D=\rho x+\nu_0+O(1/x)$ with rational $\rho=\lambda/[3(1-\lambda)]>0$ and rational $\nu_0$ determined by the finite exponent information and the line. The far-prime equation gives $q=A/D+O(1/x)$ at exponent one, or $q=1+A/D+O(1/x)$ at higher exponents; these estimates follow by the same exact geometric identity as in the fixed-shift proof, since $D$ is of order at least $x^3$. An infinite sequence therefore has a subsequence on which $q=\rho x+\nu$ exactly: the difference tends to zero on a fixed rational lattice. The assumption $q>x$ gives $\rho\ge1$.

Put $t=1/\rho$ and $z=\nu/\rho$. Expand the actual four-prime abundancy index $I=\sigma(k)/k$ as $1+a/x+b/x^2+c/x^3+O(x^{-4})$, uniformly on the exponent buckets $1,2,\ge3$. Since $k$ grows at least as $x^4$, the exact excess equation yields
\[
 m=\frac{6\sigma(k)+x}{2(\sigma(k)-k)-1}
   =\frac{3I}{I-1}+O(x^{-2})
   =\frac{3x}{a}+3-\frac{3b}{a^2}
       +\frac{3(b^2-ac)}{a^3x}+O(x^{-2}).
\]
The coefficient of $1/x$ is strictly negative for every real intercept $z$. To check this, write $B,C$ for the second and third inverse-power coefficients of the three-near-prime index. Let $h_2,h_3$ indicate that the far exponent is at least two or three, respectively. Then
\[
 a=3+t,\quad b=b_0-tz,\quad
 c=c_0-(3t+2h_2t^2)z+tz^2,\qquad
 b_0=B+3t+h_2t^2,\quad c_0=C+Bt+3h_2t^2+h_3t^3 .
\]
Completing the square in $z$ bounds $12(ac-b^2)$ below by $12(ac_0-b_0^2)-t[-2b_0+a(3+2h_2t)]^2$. The checker verifies this polynomial is positive on $0<t\le1$ for all 1,620 offset and exponent profiles. After substituting $t=w/(1+w)$ and clearing the denominator, every coefficient is positive, including the leading one for the endpoint $t=1$ (the sum of the original coefficients). The smallest coefficient is 224. An exact affine function cannot have this nonzero $1/x$ term along an unbounded sequence. This proves the obstruction even when the far prime and the exponents were initially left unrestricted.
