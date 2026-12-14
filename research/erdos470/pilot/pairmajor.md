# Forced powers of three in the divisor sum of a rough weird integer

Let B grow, and let N be **any weird integer** with no prime factor
below B. Use natural logs and write e=σ(N)−2N. Define

    L=min(log N, log(N/e)),      α=0.55802.

Then L≥(2^α−o(1))B². In particular the coefficient exceeds 1.4722
eventually. More strongly,

    L + 6 log(B) v₃(σ(N)) ≥ (2^(α+1/2)−o(1))B².

Thus if either log N or log(N/e) is at most 2B² then eventually

    v₃(2N+e) ≥ 0.013 B²/log B.

In particular e≡N modulo 3 there. This concerns individual
candidates, with no assumption of primitivity, an absolute excess
ceiling or a bound on prime support.

For a fixed squarefree odd M coprime to σ(N), the following are
strict eventual lower bounds for L/B². A sufficient condition is
M dividing e, since B eventually exceeds M.

| M | lower bound |
|---:|---:|
| 1 | 1.4722 |
| 3 | 2.0820 |
| 5 | 1.5894 |
| 15 | 2.3122 |
| 21 | 2.4594 |
| 105 | 2.7693 |
| 1155 | 3.0510 |
| 15015 | 3.2807 |

These are asymptotic exclusions with no effective starting B.
They leave open small prime factors, or sufficiently large N with
sufficiently small relative excess. They rely on the earlier
[rough divisor reduction](roughglobal.md), and have no Lean or
independent mathematical verification.

## A lower bound within each fixed unit class

Fix a unit class a modulo M, 0<A<D≤1, and choose a prime s uniformly
in (AX,DX] in that class. With probability at least α for all large X,
s+1 has a prime divisor above √X. The same holds for any fixed positive
multiple of √X. Here is an improvement to [shiftpair](shiftpair.md)
using a small correction for two middle factors.

For each prime factor l of s+1, with multiplicity, put x=log l/log X.
Let Z be the sum of x≤1/4, and call x in (1/4,1/2] middle factors.
As in shiftpair, in the limit E Z=1/4, E Z²=3/32, and the mean sum
of f over middle factors is the integral of f(x)/x for continuous f.
These conclusions hold within the class. Indeed discard primes dividing
M in the moments, at cost o(1) by the prime-power bounds there and
O_M(1/log X) for first copies. For the remaining primes use the CRT
with s≡a mod M in the single and paired Bombieri–Vinogradov sums,
first restricting x≤1/4−η for Z and x≤1/2−η for the middle mean.
The extra fixed totient factor cancels on normalization. Brun–Titchmarsh
handles the strips as η tends to zero and fixed-factor cutoff changes.
The same prime-power bounds apply after restriction since the class
has fixed positive relative density. We may discard s+1>X, at most
one prime.

Let P(z)=a₀+bz+cz² and f be the positive linear interpolant specified
by [the checker](pairmajor.py) and [knots](pairknots.txt). Here c>0,
P≥0 and P(1)≥1. Set

    H(x,y) = max(0,1−P(1−x−y)−f(x)−f(y)).

The indicator of no prime factor above √X is bounded by

    P(Z) + Σ f(x) + Σ_{unordered middle pairs} H(x,y) + o(1).

In fact on that event Z plus the middle factors is 1+O(1/log X).
There are at most three middle factors. For none use P(1). For one
use f(x)≥1−P(1−x), secured by adding c/(4n²) to the required knot
heights for step 1/n. For two this is the definition of H. For three
use the affine minor requirement on f at each knot,

    f(x) ≥ (1−P(1/4))/3 + P′(1/4)(x−1/4).

Its sum is the tangent upper bound for 1−P(1−Σx) at Σx=3/4.
All terms are nonnegative even on the complementary event.

For the pair contribution the limiting upper bound is

    ∬ H(x,y) / [xy(1−x−y)] dx dy

over the middle square. On its support x+y is bounded away from one
as verified below. Discard repeated middle primes at o(1) cost.
Apply Brun–Titchmarsh on the interval with modulus M l₁ l₂, again
using CRT. Relative to the fixed class count the upper bound is
(2+o(1))/((l₁−1)(l₂−1)(1−x−y)), uniformly on the support.
The factor two cancels when passing to unordered pairs. Convergence
of the prime reciprocal measures to dx/x gives the stated integral.

## Exact upper sums

The mesh has n=640. Interpolating the two arguments independently
at neighboring knots, the expected quadratic P(1−x−y) increases
by at most c/(2n²), by summing the two variances. Thus H is bounded
above by the bilinear interpolation of the positive parts of the
knot residuals increased by c/(2n²) before taking positive parts.
The cell integral of this interpolant is its corner mean times area.
On every active cell the program checks the denominator stays positive
and bounds it below by the two left endpoints times one minus the
sum of the right endpoints. This also gives the support assertion.

The single integral is evaluated segment by segment using rational
bounds on the log series in (t−1)/(t+1). The quadratic expectation is
a₀+b/4+3c/32. The [exact total](pairmajor.log) is below 0.441977,
with strict slack for the claim. A numerical linear program suggested
the knots. The proof only uses their rational values after the checks.

## Applying the estimate to one N

Use the full-power divisor H₀ in the final case of roughglobal.
In the other cases that argument already gives log(N/e)≫B^(2+c₀)
for c₀=10⁻⁷, sufficient since e≥1. In the final case it gives

    I(H₀)≥2−o(1/log B),    ω(gcd(H₀,σ(H₀)))=O(1),
    log(N/e) ≥ log H₀ − O(log B).

Here I is σ divided by the argument. Crucially σ(H₀) divides σ(N)
because the construction uses entire prime powers. It suffices to
consider log H₀=O(B²) for any of the proposed fixed lower bounds.

For each unit class modulo M let u be the smallest positive exponent
and v the smallest positive **even** exponent with local geometric
sum coprime to M. Such exponents exist by taking the length one more
than the exponent to be a sufficiently large odd prime. Put

    K = exp(mean over classes of ((1−α)log u + α log v)).

Take X=K B². On each fixed subinterval (AX,DX] as above in each
class, a fraction at least α−o(1) of bases must be absent or have
even exponent in H₀. Indeed apply the shifted estimate with cutoff B.
Discard receivers above X^(1−δ) by the endpoint sieve in
[roughcost](roughcost.md) and then take δ down to zero. Its error
in any fixed class increases by at most a fixed factor φ(M).
Receivers between B and X^(1−δ) missing from H₀ have reciprocal
sum O(1/log B) by near-abundance and the size budget. Those shared
with σ(H₀) also have negligible reciprocal sum. Brun–Titchmarsh
therefore discards only o_δ(X/log X) sources for fixed δ. Any
remaining receiver divides H₀ but not σ(H₀), preventing odd
exponents at the source since then s+1 divides σ(H₀).

Assign cost u to all primes of a class and increase it to v for
these forced sources. When σ(N) is coprime to M the assigned cost
is a lower bound on any positive exponent. For λ=1/(X log X),
saturation bounds log I(H₀) by λ log H₀ plus the sum over primes
p≥B of the positive parts of log(p/(p−1))−λ cost(p) log p.
With unit costs the sum is

    log 2 + (log K−1+o(1))/log X.

Raising a cost to j subtracts (min(j−1,1/t−1)+o(1))/X on p=tX,
uniformly on compact subintervals of (0,1]. Its integral over
0<t≤1 in units of 1/X is log j. As in roughcost, lower Riemann
sums on fixed subintervals, then taking the left endpoint to zero,
give a subtraction at least (log K−o(1))/log X by the class
fractions. Hence log H₀≥(K−o(1))B². The checker compares the
geometric means to the table bounds by rational log enclosures.

Finally use M=3 allowing σ(N) divisible by 3. Classes 1 and 2 have
(u,v)=(1,4),(2,2) respectively, giving K=2^(α+1/2).
An occupied prime violating its cost must contribute a factor 3
to σ(H₀), since the evenness requirement still applies. There are
at most v₃(σ(N)) such primes. In the positive-part estimate primes
above X+1 require no correction since λ log p≥log(p/(p−1)).
For smaller ones the cost deficit is at most three, so adding
3λ log(X+1) v₃(σ(N)) suffices. This proves the stated valuation
inequality since log(X+1)=2 log B+O(1), taking the case of
v₃≫B²/log B with sufficiently large implied constant directly.

## Finite comparison

[Direct factorization and progression sieve](pairclass.py) agree on
the [six test cells](pairclass.log). For X=10⁶ in the upper half,
10157 of 18462 primes in class 2 modulo 3 have a factor of s+1 above
√X. This fraction is below α. The result only applies for sufficiently
large X and the finite observations do not establish its cutoff.
