# Which divisor gaps can survive near abundance?

For any proper divisor d of n, let L be the sum of divisors of n
strictly below d and put g=d−L. When positive this is the length
of a genuine step between attainable sums. The maximum of g is
the [maximum successive gap](../six_distinct.md) for proper digits.
Let D(n)=2n−σ(n), I(n)=σ(n)/n. Let ρ be the largest ratio of
consecutive divisors of **d**, including 1 and d (set ρ=1 for d=1).

For each prime p dividing n/d let b=v_p(d), P=p^(b+1).
Call it late if P>d, and let r count late primes.
If p≥2ρ for every nonlate prime, then

    g + Σ_{nonlate p} (p/ρ−2)d/P < D(n)σ(d)/σ(n) + 2r.    (1)

This holds also for abundant n. Thus for any positive step in
an abundant number, 2r must strictly exceed the entire left side.
In a deficient number with g≥D(n), necessarily r>0 and
2r>g(1−d/n) plus the sum on the left. The earlier
[reciprocal cutoff](gapcut.md) gives n/d>3000 for such an odd n.

For example, if ρ≤3 and all extra bases are at least 107, even
one fresh p≤d (b=0) forces r>0.15d whenever n is abundant and
g>0 or n is deficient with g≥D(n). This includes cuts at divisors
containing the exact 315 anchor with these ratio bounds. A very
large gap cannot be explained just by one unaccounted prime
of moderate size in that case.

## Proof

The ratio I(d)/I(n) is a product over p|n/d. Each local ratio is
strictly greater than 1−1/P by comparison with the infinite series.
Consequently

    D(d) = D(n)σ(d)/σ(n) + 2d(1−I(d)/I(n))
         < D(n)σ(d)/σ(n) + 2d Σ 1/P.

The difference D(d)−g is exactly the sum of the divisors of n
below d which are not divisors of d. For a nonlate p write u=d/p^b.
Then u>p by coprimality. The divisor ratios of u are at most
ρ p^b. Indeed for consecutive divisors x<y of u, no divisor of d
lies strictly between p^b x and y. Both endpoints divide d, so if
they are ordered this gives the bound, and otherwise it is immediate.

Let t be the first divisor of u above p. Then t≤ρ P, and dp/t is
an extra divisor below d of size at least dp/(ρ P). Different p
give distinct divisors since exactly that prime exceeds its exponent
in d. Subtract these weights and use 2d/P<2 for late primes to
obtain (1). In fact (1) holds without the condition p≥2ρ if the
negative terms are retained. The condition makes all charges
nonnegative. For the fresh prime example use 1/3−2/107>0.30.

## Turning a gap into an odd weird number

Suppose B is odd deficient with S=σ(B), D=D(B)>0 and a step at d
as above. Let q be a fresh odd prime, F=Dq−S>0. Test a second
fresh odd prime s>q. The excess of Bqs is E=S(q+1)−Fs. The exact
open interval

    (S(q+1)−dq)/F < s < (S(q+1)−Lq−S)/F

is equivalent to Lq+S<E<dq. If s>E this certifies weirdness:
no multiple of s can participate, the unscaled B digits total S
and the q-scaled digits below dq total Lq. This works for every
step, with no exact return or special anchor required.

Even with just s>E this test **requires g≥D**. Indeed
E>S, so Fs=S(q+1)−E<Sq. Since s>S we get F<q.
But gq>S and Dq=S+F<S+q, forcing D<g+1. At equality
g=D the interval has length one. Its unique possible integer is
floor((2B−d)q/F), excluded when the argument is integral
(use S(q+1)−dq=(2B−d)q−F). This generalizes the
[single-center construction](onecenter.md).

## Arbitrary blocks and a final prime power

More generally take odd pairwise coprime B,z,w with z,w>1,
write T=σ(z)−z, and require every prime of w to exceed the
positive excess E of Bzw. The interval

    L z + S T < E < d z

again suffices for weirdness. Divisors with nontrivial w part
are too large. All proper z layers together total S T, and the
layer at z contributes at most L z. This works with arbitrary
prime exponents. In this paragraph the assumptions on the interval
imply g z>S T.

If w is a power of a single prime s, one still needs g≥D.
Otherwise F=Dz−ST>z is an integer. Abundance and multiplicativity
give F<Sσ(z)(I(w)−1)<S(z+T)/(s−1). Because s>E>ST, this
last quantity is at most z/T+1≤z+1, impossible.

For general w and D>g the number k of distinct prime factors
of w must satisfy

    k > E F/(2Bz) > (L+g)(D−g)S/(2Bg).

Indeed F/(2Bz)<1−1/I(w)≤Σ_{p|w}1/p<k/E.
Use F>(D−g)z and E>Lz+ST>(L/g+1)ST with T≥1
for the final inequality (when L=0 the first strict inequality
already suffices). This limits a bypass of the single-prime
obstruction by adding many very large primes.

[Exact finite checks](gapcharge.py) · [Output](gapcharge.log).
All odd n through 100000 were scanned for positive steps. There
were 115019 tests satisfying the ratio condition and 7517 nonlate
replacement divisors. Another 4,148,255 integer parameter tests
check the interval arithmetic, without requiring that B and D
be realized together. This verifies the finite comparisons only.
The formula is an ordinary proof, not a Lean result. A missing
excess need not fall in a step detected by this construction.
