# A curve of positive genus for a large last prime

Fix one of the twenty center triples and its three exponents with total $N=3$ or $4$. Write $h$ for the polynomial giving the product of the near powers, $S$ for its divisor sum, and $b\in\{2,3\}$ for the exponent of the last prime $q>e$. There is no unbounded sequence of missing actual excesses with $q^b/x^3\to\infty$. This is a finiteness proof using Siegel's theorem on integral points, without a bound on the remaining finite centers.

On an unbounded sequence, a fixed shift gives bounded cores, so pass to $s=x-m\to\infty$. The near index expansion and exact last-prime equation give $q=O(x^2/s)=o(x^2)$. Put $Z=mh-\big(mh-(m-3)S\big)q>0$. The identity $Zq^b=(m-3)S+(m+x)(q-1)/2$ gives $Z=O(x^{N+1}/q^b)$. Take the monic quadratic $C$ for which $CS=hT+D$, $\deg D\le N-3$, as in the [two moment conditions](affine_pade_cubics.md). Existence, $\deg D=N-3$, and the bounds below are also checked independently in the [curve certificate](affine_power_curve.py).

The integer congruence after clearing the fixed rational denominators is $ZC\equiv(m-3)qD\pmod h$. Each side is $o(h)$ under the assumed limits. Thus $ZC=(m-3)qD$ exactly at all sufficiently large centers. Substitution into $Z=(m-3)Sq-mh(q-1)$ gives $ZT=m(q-1)D$. The rational polynomial $D$ is nonzero for all sufficiently large $x$. Eliminate $m,Z$ from these two identities and the equation for $Zq^b$. The resulting plane equation is
\[
 6D(x)q^{b+1}=\big(3T(x)+x(T(x)-C(x))\big)q+6C(x)S(x)+xC(x).
\]
For instance $m=3Tq/((T-C)q+C)$ and $Z=3Dq(q-1)/((T-C)q+C)$ give this identity directly. The denominator here cannot vanish at a large solution since $T$ is monic of degree two.

Write this equation as $a(x)y^d-B(x)y-A(x)=0$, with $d=b+1$. We have $\deg A-\deg a=5$ and $\deg B\le2$. Over the Laurent series field at infinity every root has pole order $5/d$ relative to $x$. Indeed in the nonarchimedean valuation the leading term and constant term must balance; the middle term is strictly smaller at this slope and cannot be a maximal term at any other slope. As $\gcd(5,d)=1$, every irreducible local factor has ramification index divisible by $d$. There is a single factor of degree $d$, so the curve is geometrically irreducible and its map to the $x$-line has total ramification $d-1$ over infinity.

At a finite $x$ avoiding $aBA=0$, the only possible repeated root is $-dA/((d-1)B)$. The discriminant, up to factors invertible there, equals
\[
 G=d a(-dA)^{d-1}-(d-1)^{d-1}B^d .
\]
Each simple zero of $G$ there contributes one unit of ramification: the double root has nonzero second derivative and the discriminant has valuation one. The certificate uses exact polynomial gcds over the rationals to count simple zeros after excluding all repeated factors and factors of $aBA$. At least 10, 15, 13 and 19 remain respectively for $(N,d)=(3,3),(3,4),(4,3),(4,4)$. In every case the Riemann–Hurwitz formula gives $2g-2\ge-2d+(d-1)+(d+1)=0$. Siegel's theorem now gives only finitely many integer pairs $(x,q)$ on this positive-genus affine curve.

At $b=3$ the large-ratio case here is exactly $q/x\to\infty$. The comparable-$q$ case is finite by the cubic moment and rational-slope argument. Thus $b=3$ cannot occur at unbounded centers in the remaining four-tail family, after also applying the [near-degree-five-and-above result](affine_pade_low.md). At $b=2$ the argument leaves $q^2=O(x^3)$ as the range of interest.

The [effective exponent-two calculation](affine_power_two_effective.md) eliminates every arithmetical solution that actually satisfies the displayed curve, including finite exceptions. At $b=3$ all 80 profiles also fail modulo 5 or 7. Scale $C$ to primitive integral coefficients, so $T$ is integral. The identity $m((T-C)q+C)=3Tq$ forces $T(x)=0$ at both primes. The checker tests the near-prime units and $-6S(x)(1+q+q^2+q^3)=x$ there. No profile passes both tests. These checks give an independent replacement for the positive-genus finiteness step once the quadratic moment equality holds.
