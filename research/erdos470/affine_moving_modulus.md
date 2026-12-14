# A simultaneous modulus for the moving affine gap

For the intrinsic offsets $\{-2,2,4,8\}$, there are only finitely many solutions with three near prime powers, all three near exponents at most twelve, and a far prime $q>m+x$ at exponent one. The center is $x=m+s$, the target excess is $e=m+x$, and the odd core has $\sigma(m)=2m-6$ and $s>4$. The finiteness is uniform over shifts and core supports. It combines the simultaneous congruence at the three near prime powers with the known exclusion along fixed affine lines. The argument does not enumerate the remaining finite solutions. [Affine-line exclusion](affine_gap_slopes.md) · [Exact inverse and shift checks](affine_moving_modulus.py)

## A shift filter at the core modulus

Reduction of the excess equation modulo $M=m-3$ gives $-6h q^a\equiv s+6\pmod M$ at any far exponent $a$. All tail primes exceed $m$, so the tail is coprime to $M$. It follows that
\[
\gcd(m-3,s+6)=\gcd(m-3,6).
\]
In particular, when $3\mid m$, the necessary condition is $\gcd((m-3)/6,1+s/6)=1$. More generally, set $g=\gcd(M,6)$. At exponent one, each near product $h$ fixes the far prime to a single class modulo $M/g$:
\[
q\equiv-\frac{s+6}{g}\left(\frac6g h\right)^{-1}\pmod{M/g}.
\]
The inverse exists by coprimality. The class gives a direct filter to intersect with a numerical far-prime interval.

## A simultaneous near-prime modulus

Fix an offset triple $(c_1,c_2,c_3)$ and its exponent vector $(a_1,a_2,a_3)$. Write
\[
h(x)=\prod_i(x+c_i)^{a_i},\qquad
S(x)=\prod_i\sum_{j=0}^{a_i}(x+c_i)^j,\qquad N=\deg h.
\]
The exact equation is $SY=2mhq+e$ with $Y=2(m-3)(q+1)$. The simultaneous modulus $h$ eliminates $q$ from the right-hand side. The polynomials $S$ and $h$ are coprime over $\mathbb Q$ because at each root $x=-c_i$, the corresponding factor of $S$ equals one and the other factors are geometric sums evaluated at nonzero even integers. Those sums are nonzero. Choose integral polynomials $R,U$ and a positive integer $K$ such that
\[
SR=K+Uh,\qquad \deg R<N.
\]
Every solution then has an integer
\[
j=\frac{KY-eR}{h}.
\]
With $\Delta=mh-(m-3)S$, the two identities also give the polynomial equality
\[
j\Delta=2K m(m-3)+e\bigl((m-3)U-mR\bigr).
\]
Indeed $Y=(m-3)(2mh-e)/\Delta$. Substituting this into the congruence quotient cancels the factor $h$ using $SR-K=Uh$.

## Unbounded shifts

Let $P=\min_i(x+c_i)$. Saturating the three near-prime factors and using $\prod_i(1-1/(x+c_i))\ge1-3/P$ gives
\[
1-\frac{(m-3)S}{mh}\ge\frac3m-\frac3P>0.
\]
The exponent-one equation gives $q=((m-3)S-e/2)/\Delta$, so $q=O(x^2/s)$ and $Y=O(x^3/s)$, since $P-m\ge s-2$ and $4\mid s$. The divisibility $4\mid s$ follows because $4\mid\sigma(m)$, the completed integer is odd, and $e=2m+s$. Abundance and $q>m+x$ also give $3/m<3/(x-2)+1/x$, which keeps $m/x$ bounded away from zero. The constants in these estimates can be taken independently of the exponents.

For a fixed polynomial inverse of degree $N-1$, put $r=[x^{N-1}]R\ne0$. Then
\[
\frac{R}{h}=\frac r x+O(x^{-2}),\qquad
j=-r(2-s/x)+O(1/x)+O(x^{3-N}/s).
\]
Suppose there is a sequence of solutions with $s\to\infty$. If $s/x$ has a positive limiting value on a subsequence, the error is $O(1/x)$. The integers $j$ converge, so they are eventually constant. Therefore $m=\lambda x+O(1)$ with the fixed rational $\lambda=-1-j/r\in(0,1)$. The intercepts $m-\lambda x$ lie in a fixed discrete lattice and are bounded, so one intercept occurs on an unbounded subsequence. This contradicts the affine-line exclusion.

Otherwise $s/x\to0$ and $j=-2r$ eventually. The exact quotient now gives
\[
K Y/h=-r s/x+O(1/x).
\]
For $N\ge4$, multiplying by $x$ gives a left-hand side of size $O(x^{4-N}/s)$ and a right-hand side unbounded in absolute value. For $N=3$ the four least-denominator inverses all have $r>0$, making the right-hand side negative for unbounded $s$. Thus an unbounded sequence of centers must have a subsequence with fixed shift.

| Offsets | $K$ at $N=3$ | $R$ at $N=3$ |
| --- | ---: | --- |
| $(-2,2,4)$ | 315 | $10x^2+11x-53$ |
| $(-2,2,8)$ | 51,975 | $146x^2+855x-1349$ |
| $(-2,4,8)$ | 51,975 | $146x^2+751x-1411$ |
| $(2,4,8)$ | 315 | $10x^2+99x+173$ |

## Fixed shifts

Put $r_1=[x^{N-2}]R-r[x^{N-1}]h$, so $R/h=r/x+r_1/x^2+O(x^{-3})$. For fixed $s$, the same geometric expansion gives $q\sim x^2/d$ with $d=3s+6+\sum_i(c_i-1_{a_i\ge2})>0$. In detail, $S/h=1+3/x+(3+\sum_i(1_{a_i\ge2}-c_i))/x^2+O(x^{-3})$, and multiplying by $1-3/(x-s)$ gives $1-d/x^2+O(x^{-3})$. The excess contributes just $e/(2mh)=O(x^{-N})$ to the numerator of the expression for $q$ after division by $mh$. Consequently $KY/h\sim(2K/d)x^{3-N}$.

- At $N=3$, the limit $2K/d-2r$ of $j$ must be integral, so $d\mid2K$. The checker tests every such multiple-of-four shift $s>4$ against the exact polynomial equality for $j$.
- At $N=4$, $j=-2r$ eventually and comparison at order $1/x$ requires $(2r_1-rs)d=2K$. This is a quadratic equation in $s$.
- At $N\ge5$, the same comparison requires $rs=2r_1$.

The checker verifies that all 6,912 profiles through exponent twelve have $\deg R=N-1$. Only five fixed shifts survive the displayed coefficient conditions, all at $N=3$. At each one the polynomial equality for $j$ becomes a nonzero univariate polynomial after substituting $m=x-s$, so it can hold at only finitely many centers. Run `python affine_moving_modulus.py 12` in the existing python-flint environment. [Exact checker](affine_moving_modulus.py)

The argument for a fixed profile needs only its inverse degree and the fixed-shift checks. Arbitrarily growing exponents change both the inverse polynomial and the denominator $K$, so the fixed-profile bounds on $j$ and the intercept lattice do not give uniform control as the exponent profile varies. This is the remaining limitation of the simultaneous modulus argument.
