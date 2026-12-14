# Which larger bases lift a first three-prime tie?

Use H,T,I,D as in [the three-prime classification](three203.md).
A base is called gap-free here if H≤2 at all divisors. Suppose
X>1 is odd deficient and gap-free, with first nontrivial tie z
on three prime bases and X the lcm of its divisors through z.
Thus X=Vz, d=D(X)=D(V)≤5 and 10¹²<V<least prime of z.
No example of such an X is known.

Let C be any odd deficient gap-free multiple of X with the same
lcm through z. Let A be a fresh odd prime. The following conditions
are equivalent.

1. AC is deficient, the first strict crossing is at Az, and the
   lcm through Az is AC.
2. C=XU with U>1 coprime to X, D=D(C)<2z, and
   A=⌊2C/D⌋ with nonzero remainder e=2C−AD.

Moreover every prime of U exceeds 2X/d. In particular for U=B
a single prime it suffices to test

    2X/d < B < 2X/d + 2z/d − 1,
    D = d(B+1)−2X,     A = ⌊2XB/D⌋ prime,     D ∤ 2XB.

Indeed XB is automatically deficient and gap-free by the
[block bound](three203.md), and the proposed A>B. This is
a prime-pair test conditional on a tie, not a claim such pairs
exist or that AC itself is weird.

## No old exponent can grow

A higher exponent on a prime of V would introduce a power
≤V²<z. For t^a exactly dividing z put Y=X/t^a. The step at
V in Y has width d. Thus D(Y)≥d, and equality would give
a two-prime tie at z/t^a, [impossible](rank200.md). The relation
D(X)=d gives

    σ(Y)=(t−1)[D(Y)+(D(Y)−d)/(t^a−1)]>td.

Consequently D(Xt)=td−σ(Y)<0. Every fresh prime P in a
deficient multiple satisfies P>2X/d−1 and the floor exclusion
in the block bound gives P≥2X/d. Equality is impossible since
2X/d>1 would then be a prime dividing X but also fresh.
In particular all fresh primes are above 12z. The case C=X is
already excluded by that bound.

## Why the last prime has to be largest

Suppose condition 1 holds. Put k=Az and let P be the largest
prime of AC. Then P≥A>12z, hence P²>k and P occurs just once
by the lcm hypothesis. Let L=AC/P and n=L/k. We show n≤1.

For n>1 write L=XW. We have 1<n<W, since k>X (A>2X/d>V).
Every prime of W is at most P. Choose a product y|W just before
a running product of prime copies first reaches n. Then
1<n/y≤P. If n/y≤X, the X-divisors below n/y sum to at least
max(1,n/y−5)≥n/(6y) by the step bound at the next divisor.
Otherwise they sum to at least X. Scaling them by y shows

    J = ∑_{u|L, u<n} u ≥ n min(1/6,X/P).

Since 1≤k/P≤z, the truncation on L through k/P agrees with
that on X, and T_L(k/P)≤2−P/k by taking the last divisor.
Therefore

    2 < H_AC(k) = I(L)−J/L + T_L(k/P)/P + 1/k
                ≤ I(L)−J/L + 2/P.

This gives PJ<2L−P D(L)<D(L) by deficiency of AC, and
D(L)<2L/P=2kn/P≤2zn. But PJ≥n min(P/6,X)>2zn.
Thus n≤1. If P>A then k|L and L/k≥V, a contradiction.
Hence P=A and C<Az by coprimality. The strict inequality at
Az now reads I(C)+2/A>2. Deficiency gives 0<e<D and
D<2C/A<2z, proving condition 2.

## Why the proposed crossing is first

Assume condition 2. The floor is greater than VU=C/z,
and thus larger than any prime of U, since 2z−D≥1 and
VU/D>1 (U>2X/d). It is also greater than X. Hence C<Az,
A>e, and e/U<1. We have D(AC)=D−e>0 and
H_AC(Az)=I(C)+2/A>2. All full powers fit.

For an earlier divisor t<A use gap-freeness of C. For A≤t<Az
let y be the last divisor of C through t/A. Then y<z and

    H_AC(t) ≤ T_C(t)+H_C(y)/A

since t≥Ay. If y>1, firstness and the unchanged prefix give
H_C(y)≤2−1/X, sufficient since e/C<1/X. If y=1 and t<C,
the omitted C term costs 1/C>e/(AC). If t≥C and y=1,
then t=C or t=A by the divisor structure, and C>A.
Indeed the exceptional floor forces D≥7 by the block bound
on C. At t=C the slack 1/A−1/C exceeds e/(AC) because
C−A>e (use D≥7, e<2z and C=XU). This proves firstness.
