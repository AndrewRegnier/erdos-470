# Prime squarefree part and a near-perfect square

Write I(n)=σ(n)/n. Suppose N=p^h m² is odd with p prime, h positive and odd, p∤m and σ(N)=2N+2. The squarefree part of N is p. Set D=2m²−σ(m²).

**Result.** For every fixed 0<ε<2/5, the number of distinct such primes p in [P,2P) with D≤p^(7/5−ε) is

    O_ε(P^(1−ε/2+o(1))).

Consequently their reciprocal sum over all scales converges. There is no restriction on h or the prime count of m. This complements the [composite squarefree part estimate](kernelmass.md). The remaining case for the prime squarefree part is large D. These are upper bounds on the number of possibilities, without an exclusion of individual solutions.

## Why the square must be close

We have m>1 by deficiency of prime powers. As I(p^h)≥1+1/p, I(m²)<2, and as I(p^h)<p/(p−1), I(m²)>2−2/p. Also gcd(σ(m²),m)=1 since σ(N)=2N+2 and N is odd. Writing s=σ(m²), multiplication gives

    Dp^h = s(1+p+…+p^(h−1))−2,
    (s−2)/D ≤ p < 2m²/D.

The upper bound follows also from I(m²)>2−2/p. The interval has length 1+2/D≤3, so each m contributes O(1) primes over all h. Moreover m²≤((p+1)D+2)/2, hence m≤X=C P^(6/5−ε/2) for a fixed sufficiently large C.

## Counting lemma

For P large and √P≤X≤C P^(6/5), the number of m≤X with

    gcd(m,σ(m²))=1,     0<2−I(m²)≤2/P

is at most

    P^o(1) (X P^(−1/5) + X^(5/3)/P + X²/P^(3/2)).

We prove this using three ways to separate the exact prime powers of m. If m=uV with gcd(u,V)=1, fixing u requires I(V²) to lie within 2/P of 2/I(u²). We have m≥√(P/2) by integrality. All dyadic choices and exponent choices below cost only powers of log P.

### One large power

Suppose q^a exactly divides m and q^a≥P^(1/5). Fix a, a dyadic interval [Q,2Q) for q, and u=m/q^a. For v>1 put F_a(v)=1+1/v+…+1/v^(2a). Its derivative is at most −1/v². Hence there are O(1+Q²/P) possibilities for q. The number of u is at most X/max(Q^a,P^(1/5)). Thus this range costs

    O(X P^(−1/5) + X Q/P).

To bound Q, note 1/u²≤2−I(u²)≤2/P+2/(q−1). If q≤P this gives q≪u²≤X²/q², so q≪X^(2/3). Otherwise u≫√P gives q≪X/√P. This yields the last two terms of the lemma.

### A factor of intermediate size

Suppose V is a product of full powers of m with P^(1/5)≤V≤P^(3/10). Put V in [Y,2Y). For fixed u the fractions n/V²=I(V²) are reduced, since σ(V²) divides σ(m²). We claim that the number of possible V is

    ≪ P^o(1) (1+Y²/√P+Y³/P).

In fact write θ=2/I(u²). Dirichlet approximation gives coprime c,r with 1≤r≤√P, δ=|rθ−c|≤2/√P. Set b=rn−cV². The case b=0 gives at most one V since the fraction is reduced. Otherwise

    0<|b|≤H=4Y²(δ+2r/P),    cV²≡−b modulo r.

For each b the number of square-root classes is at most 4^ω(r) √gcd(r,b). At prime powers this follows by taking out the common square power and using at most four unit roots, or counting the roots of zero directly. Summed over nonzero b in range this costs H P^o(1), by bounding √gcd(r,b) by the sum of √d over common divisors and using the standard divisor bound. The inequality

    |(rθ−c)V²−b| ≤ 8rY²/P

cuts V to an interval of length O(Y min(1,r/(Pδ))), using the first alternative at δ=0. Each residue class costs at most one plus this length divided by r. Multiplication gives the claim, since H≪Y²/√P and H·min(1,r/(Pδ))≪Y²r/P. Multiplying by X/Y possible u gives at most X P^(−1/5+o(1)) on these scales.

### Two powers and curvature

Assume no power reaches P^(1/5) and no intermediate V exists. Order the exact powers by size. If the second largest is below P^(1/10), start from the largest and append powers until first reaching P^(1/5), giving an intermediate V. Otherwise the two largest have product above P^(3/10), since their product is at least P^(1/5). Each is above P^(1/10).

Write these two powers as q^a,r^b with q<r, and dyadic bases q in [Q,2Q), r in [R,2R), Q≤R. Fix a,b,u=m/(q^a r^b). We show that only O(1+Q^(2/3)) pairs occur. For v≥3 put f_a(v)=log F_a(v). Uniformly in a≥1,

    −f_a'(v) ≍ v^(−2),     f_a''(v) ≍ v^(−3).

For example, give j=0,…,2a probabilities proportional to v^(−j). The negative derivative is the mean of j divided by v, the second derivative is (mean + variance)/v². The mean is comparable to 1/v and the second moment is O(1/v).

Every pair lies within O(1/P) in function value of

    f_b(x)+f_a(y)=log(2/I(u²)),     (x,y)=(r,q).

The bases tend to infinity if their exponents are bounded. For bounded Q there are O(1) pairs directly by fixing q and applying the derivative estimate to r, since R≤P^(1/5). Otherwise the exact graph y=y(x) exists near every eligible point with Q/2≤y≤3Q and vertical error O(Q²/P), by the first derivative bound. Its domain in [R,2R] with this y range is an interval by monotonicity. Implicit differentiation gives

    |y'| ≍ Q²/R²,      y'' ≍ Q²/R³,

because the two positive terms f_b'' and f_a''(y)(y')² add, and the latter is O(Q/R⁴). In particular the graph is strictly convex. The vertical tolerance is o(Q²/R³), so no three integer points in the strip can be collinear. Indeed three distinct integer abscissas have adjacent spacings at least one, and the middle graph value differs from chord interpolation by at least a constant times Q²/R³. There is at most one integer ordinate per abscissa.

On a subinterval of length L=cR/Q^(2/3), the area of a triangle of three points is O(L³Q²/R³ + LQ²/P), by subtracting the tangent line and using Taylor's theorem. For sufficiently small absolute c this is below 1/2, since R≤P^(1/5). Any noncollinear integer triangle has area at least 1/2. Thus each such subinterval contains at most two points, as claimed.

Set U=max(P^(3/10),Q^a R^b). There are at most X/U choices of u. Since Q²≤Q^a R^b, the total is O(X/U^(2/3))≤O(X P^(−1/5)). This finishes the lemma.

## Conclusion

Substituting X=C P^(6/5−ε/2) gives exponents 1−ε/2, 1−5ε/6, and 9/10−ε respectively. Each is at most 1−ε/2. Thus the result holds with exponent **1−ε/2+o(1)**. The dyadic reciprocal tail is O_ε(P^(−ε/2+o(1))). Combined with kernelmass.md, summing over distinct squarefree parts of excess-two solutions still converges when prime parts with D≤p^(7/5−ε) are added to all composite parts. This ordinary proof has no Lean verification.

The [exact unit-deficiency search](almosttight.md) separately excludes D=1 whenever m has at most nine distinct prime factors. The [finite checks](primewindow.py) exercise the three-way partition on a grid and check constants for the small ranks. They do not test the asymptotic argument. [Output](primewindow.log)
