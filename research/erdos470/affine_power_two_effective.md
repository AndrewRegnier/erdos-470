# Effective exclusion on the exponent-two large-prime curves

Every candidate from a covered deficiency-six core in the three-center fringe with near degree three or four and far exponent two fails if it lies on the [large-prime cubic](affine_power_curve.md). The proof first reduces the 80 profiles to one using the core factors 5 and 7, then bounds its center by $130000^3$. The bounded core classification and two exact polynomial root checks exclude the final profile. This concerns solutions on that cubic, whose derivation uses the exact quadratic-remainder equality. [Exact checker](affine_power_two_effective.py)

Let $m=105u$ be the core, $x=m+s\ge1203$ the center, $h$ the near prime-power product, $S=\sigma(h)$, and $e=m+x$. Write $C$ for the monic quadratic from the two moment conditions and put $CS=hT+D$. Let $B=3T+x(T-C)$ and $F=6S+x$. The cubic at far exponent two is
\[
6Dq^3=Bq+CF.
\]
At an actual solution of the cubic and the excess equation one has $m((T-C)q+C)=3Tq$. In fact $C>0$ and $T-C>0$ for $x\ge1203$ in every profile, as verified by coefficient signs. Define $m_0=3Tq/((T-C)q+C)$. Reversing the derivation of the cubic, with this positive denominator, gives the exponent-two excess equation at $m_0$. That equation is linear in $m$, with nonzero coefficient at any actual solution because its right side in the cleared formula for $m$ is $6S(q^2+q+1)+x>0$. Thus $m_0=m$. In particular the modular argument applies even if one starts with an actual excess solution known only to lie on the plane cubic.

## Filtering the 80 profiles

Use the primitive integral multiple of $C$, and apply the same scaling to $T$ and $D$. The formula for $m$ then implies $T(x)\equiv0\pmod\ell$ at $\ell=5,7$ because $\ell\mid m$ and $q$ is a prime exceeding $m$. The exact excess equation also gives
\[
-6S(x)(q^2+q+1)\equiv x\pmod\ell.
\]
Every near prime and $q$ is a unit modulo both primes. The checker tests these conditions over the two fields, including when the leading coefficient of the primitive integral quadratic is divisible by the field characteristic. Only the squarefree near triple $(-2,8,20)$ survives. It requires $x\equiv3$ and $q\equiv2\pmod5$, and $x\equiv0\pmod7$.

## A center bound from the core identity

In the remaining profile the monic polynomials are
\[
C=x^2+\frac{12879x-1619}{722},\qquad
T=x^2+\frac{15045x+20412}{722},\qquad D=\frac{6837831}{722}.
\]
Write $T=x^2+t_1x+t_0$, $T-C=3x+s_0$, and $U=C(x)/q$. From $m((T-C)q+C)=3Tq$ we have $q\mid722C(x)$ since $q>m$, so $U\in(1/722)\mathbb Z$. Dividing the cubic by $q^3/C^2$ gives
\[
FU^3+BU^2=6DC^2.
\]
For $x\ge1203$, exact polynomial signs give $B,F>0$,
\[
63^3 F+63^2 B<6DC^2<22^3 xF.
\]
These are verified by shifting each polynomial to $x=1203+y$ and checking positivity of its constant term and nonnegativity of every other coefficient. Hence $63<U<22x^{1/3}$.

The core identity gives $m=3T/(3x+s_0+U)$. Subtract the linear part to get the exact rational remainder
\[
m-x-t_1+\frac{s_0+U}{3}
=\frac{3t_0-t_1(s_0+U)+(s_0+U)^2/3}{3x+s_0+U}.
\]
It belongs to $(1/(3\cdot722))\mathbb Z$. Its numerator is positive since $U>63$, $s_0>0$, $t_1<21$, and $t_0>0$. For $y=x^{1/3}\ge130000$, we have $s_0+U<23y$ and $3t_0<87\le y^2/3$, so the remainder is strictly below $530/(9y)<1/(3\cdot722)$. The lattice excludes such a remainder, proving $x<130000^3=2{,}197{,}000{,}000{,}000{,}000$.

## The bounded cores

Since $m<x$, the [bounded core classifier](bounded_unit_cores.py) leaves only $m=1155$ and $m=815634435$. Both cores contain 11, so the offset 20 would already give an excess representation: $14=11+3$ is attained in proper core digits, and its complement is $m-20=e-(x+20)$. The exact equation itself can also be ruled out. For each of these two values of $m$, substitute $q=mC/[3T-m(T-C)]$ in the cubic. The denominator cannot vanish at a solution because $mC>0$. Clearing it gives a degree-eleven polynomial in $x$, with no rational roots in either case by the exact checker.

Run `python affine_power_two_effective.py` in the existing python-flint environment. [Checker](affine_power_two_effective.py)
