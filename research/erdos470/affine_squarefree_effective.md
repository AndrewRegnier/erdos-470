# Eliminating the exponent-one three-center affine branch

There is no missing actual excess in the three-center affine fringe above a covered 105 core when all four tail exponents are one. The proof covers every three-element selection from the six possible center offsets. In particular it covers the four intrinsic triples that apply when the core contains 11. The large-center calculation has $43\,145$ offset and congruence classes and uses exact rational operations. The bounded-core calculation requires only the two known deficiency-six cores. [Quadratic and bounded-root checker](affine_squarefree_effective.py) · [Affine fringe](anchor105_four_fringe.md)

## Quadratic elimination

Let $x=m+s$, $e=m+x$, and $h=\prod_i(x+c_i)$ for the three center primes, with $S=\prod_i(x+c_i+1)$. The previous fringe bounds give $s\ge48$, $12\mid s$, and $m\ge1155$. In addition $m\equiv3\bmod96$ and $105\mid m$, so $m\equiv1155\bmod3360$ and $x\equiv3\bmod12$. Let $q$ be the fourth prime.

Use $R,T,K$ with $SR=K+hT$, $\deg R=2$, and $K>0$ as in the [fixed-exponent identities](fixed_exponent_affine.md). For squarefree centers the coefficients of $R/K$ are obtained directly from Lagrange interpolation at the three roots of $h$. Set $a=[x^2]R>0$ and $Y=2(m-3)(q+1)$. The two equations with integer $j$ are
\[
KY=eR+jh,\qquad 2Km q=eT+jS.
\]
Eliminating $q$ gives the equation $F_j(x,m)=0$, where
\[
F_j(x,m)
  =(2K+T-R)m^2
  +[-6K+x(T-R)-3T+j(S-h)]m
  -3xT-3jS.
\]
Its leading coefficient as a polynomial in $m$ is positive in the range of interest. Its discriminant in $m$ is a quartic in $x$ with leading coefficient $9(j+2a)^2$. The checker brackets its two real roots by rational affine lines through direct sign tests on $F_j$. This uses the congruence lattice of $m$, which can give a larger separation from the line than an unrestricted discriminant-square test.

## Bounding the congruence classes

Put $W=S-h$ and $D=3S-(x-s)W$. This $D$ is the half-deficiency of $mh$. The exact exponent-one equation gives
\[
q+1=\frac{mh-e/2}{D}.
\]
For all 20 triples and $x\ge1203$, the checker certifies $R>0$, $(2x-48)R<2ah$, and $D>(14/5)sx^2$. The last check uses $D=3S-xW+sW$, testing the desired inequality at $s=48$ and testing that its coefficient of $s$ is positive. These comparisons are certified by expansion about $x=1203$. As $m\le x$ and $s\ge48$, they give
\[
-2a<j,\qquad
j<\frac{5K}{7s}\le\frac{5K}{336}.
\]
The expression $j=2mqR-TY$ is a multiple of 6 because $3\mid m$ and $3\mid m-3$. Also, for $d=\gcd(K,105)$, reduction of $KY=eR+jh$ gives $j\equiv-xR h^{-1}\bmod d$. The near primes are coprime to 105, so the inverse exists. For every $j$ in its bounded range, these conditions determine the permitted list of classes $x\bmod420$.

For $K=315$ the stronger bound $j<0$ follows from $xR/h>9$, as $e\ge x$ and $5K/336<9$. In the triples $(-2,2,4)$ and $(2,4,8)$ we have $a=10$, so $j$ would have to be $-18,-12$, or $-6$. The reduction modulo 105 excludes all three values for each triple.

## Certifying the center cutoffs

The coefficient of $x^3$ in $F_j(x,\lambda x+\mu)$ is $3(\lambda-1)(a\lambda+a+j)$. Therefore the two asymptotic slopes are $1$ and $-1-j/a$. They are distinct since $j>-2a$. For each slope $\lambda$, choose the rational intercept $\mu$ making the coefficient of $x^2$ vanish.

For a permitted residue $r\bmod420$, the differences between $m$ and the line $L(x)=\lambda x+\mu$ lie in the coset
\[
1155-\lambda r-\mu+\big(3360\mathbb Z+420\lambda\mathbb Z\big).
\]
The checker chooses a radius strictly smaller than the least absolute nonzero element across these finitely many cosets. For both slopes it verifies that $F_j(x,L(x)-\text{radius})$ and $F_j(x,L(x)+\text{radius})$ have opposite signs beyond the stated cutoff. It also verifies that the two intervals are disjoint and that $F_j(x,L(x))$ is nonzero there. Since the quadratic has exactly two roots, both lie in the bracketed intervals, and neither interval contains a possible integer root on the indicated lattice. These polynomial sign checks expand each polynomial at the cutoff and certify that its constant term is strictly signed and every other coefficient has the same weak sign.

The direct bracketing cutoff $x<10^{16}$ passes outside positive-$j$ classes of $(-14,2,20)$. The bound $j<5K/(7s)$ and $12\mid s$, $s\ge48$ reduce each remaining class to $s=48$. With a fixed shift the exact value of $q$ is a rational function of $x$. Polynomial division gives a rational polynomial plus a nonzero proper rational remainder. The checker verifies, beyond $10^{16}$, that the magnitude of the remainder is smaller than the reciprocal of the common denominator of the polynomial coefficients. The remainder then prevents $q$ from being integral on the polynomial's rational lattice.

The two intrinsic triples surviving the congruence test have the smaller bounds below.

| Center offsets | Compatible $j$ values | Strict upper bound for $x$ |
| --- | ---: | ---: |
| $(-2,2,8)$ | 61 | $39\,419\,904$ |
| $(-2,4,8)$ | 61 | $10\,091\,495\,424$ |

## Closing the bounded cores

The [bounded deficiency-six classifier](bounded_unit_cores.py) returns exactly $1155$ and $815634435$ through $10^{16}$, after $5\,020\,318$ prefix checks. Since $m\le x$, this suffices for every offset triple not already excluded. Both cores contain 11, so the values $14=3+11$ and $17=1+5+11$ are represented in the low proper-divisor digits. The only possible center offsets are therefore the four intrinsic ones.

The two remaining intrinsic triples can be checked without using the earlier all-powers searches. For each remaining $j$ and either fixed $m$, $F_j(x,m)$ is an integer cubic in $x$. The checker starts from the allowed classes modulo 420 and combines them with the exact root classes of the cubic modulo small primes. The reciprocal abundance bound $3/m<4/(x-14)$ gives $x<4m/3+14$. The combined modulus exceeds the length of the resulting finite interval, so each surviving residue determines at most one integer candidate, which is tested by exact substitution. No admissible root survives. This closes all four intrinsic triples and therefore all 20 offset patterns. [Quadratic and bounded-root checker](affine_squarefree_effective.py)

Run `python3 affine_squarefree_effective.py --all-offsets` for the large-center and bounded-root certificates. Omitting the flag checks the intrinsic triples and reproduces their smaller center cutoffs.
