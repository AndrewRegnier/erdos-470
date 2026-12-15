# Run 227 — Smooth divisors with arbitrary exponents

Write P for the least prime of an odd abundant N and a(q) for the
exponent of a support prime q. Let W be the largest odd √P-smooth
divisor of σ(N). As P tends to infinity, for each fixed C>0,

    log N ≤ C P²   implies   log W ≫_C P².

There is no rank or exponent cap. When E=σ(N)−2N=2, W divides N+1.
Thus at the natural lower scale log N=O(P²) a positive fraction
of the log size of N+1 must come from odd primes below √P. The
argument also works with the smoothness cutoff P^γ for any fixed
0<γ<1/2, with a constant depending on γ.

## Finding bounded exponents

Assume log N≤CP². Then ∑ a(q)≤CP²/log P. Abundance gives
∑ 1/q≥log 2−O(1/P), while by Mertens with the prime number
theorem error the contribution from q<P²/4 is at most

    log 2 − (log 2)/log P + O(1/log² P).

The contribution above K P² is at most C/(K log P). Take K large
in terms of C. The interval J=[P²/4,K P²] therefore contains
≫_C P²/log P support primes. By the bound on ∑ a(q), at least
half of this guaranteed count have a(q) bounded in terms of C.
Pigeonhole a prime d dividing a(q)+1 to get a subset S of these
primes with a common d=O_C(1) and |S|≥c P²/log P for c=c(C)>0.

## A valuation bound in one progression

Fix γ as above. Let H consist of the odd primes ℓ≤P^γ congruent
to 1 modulo d for which

    v_ℓ(σ(N)) < (c/2) P²/(ℓ log P).

Put λ=(d−1)∑_{ℓ∈H} 1/(ℓ−1), and let Z(q) count ℓ∈H for which q
has order d modulo ℓ. For q∈S each such ℓ divides Φ_d(q) and
hence σ(q^a(q)). Consequently

    ∑_{q∈S} Z(q) ≤ (c/2) λ P²/log P ≤ λ |S|/2.

Over all primes in J, Bombieri–Vinogradov gives

    ∑_{q∈J prime} (Z(q)−λ)² ≪_C (λ+o(1)) P²/log P.

Indeed each order condition consists of d−1 reduced classes and
two distinct conditions give (d−1)² classes by CRT. The main term
is the sum of Bernoulli variances times the logarithmic integral
over J. Product moduli are ≤P^(2γ), below the level of distribution
at both endpoints. Each product occurs at most twice, singleton
coefficients are O_C(1+λ), and λ=O_C(log log P), so the total
error has arbitrary logarithmic saving. Cauchy on S now gives
λ=O_C(1). Mertens in the fixed progression 1 modulo d shows that
for sufficiently small fixed η>0 the primes outside H in that
progression in [P^η,P^γ] have reciprocal mass at least one.
Summing their valuation bounds times log ℓ proves the claim.

## When the full Run 226 scale transfers

More generally, fix b>1, A>b, μ>0 and a finite list of prime
labels. Suppose the support in (P^b log³ P,P^A] with a label d
dividing a(q)+1 has reciprocal mass ≥μ. Then log W ≫ P^b log P,
with constants depending on these data. Pick one d carrying a
fixed positive share and take 0<γ≤1/2 with 4γ<b. Use the preceding
H with threshold P^b/ℓ. The weighted sum ∑_{q∈S} Z(q)/q is at
most λ/log³ P. The weighted variance over all primes in the
interval is O_A(λ)+o(1) by partial summation exactly as in
[Run 226](run226.md), with the same bounded CRT multiplicities
as above. Weighted Cauchy again bounds λ, and summing the good
valuations proves the assertion. In particular b=161/80 allows
γ=1/2. For bounded exponents and polynomial rank one always gets
the hypothesis for each fixed 1<b<2 by Mertens, taking A larger
than the rank exponent. The stronger b=161/80 needs extra input
about the location and labels of the prime mass.

## Why the rank bound alone does not supply labels

Take P tending to infinity through primes 1 modulo 4, and every
prime in [P,2P²] as support. Use exponent one at P and a second
prime q≡1 mod 4 in (P,3P/2), and exponent d−1 elsewhere for a prime
d>P⁴. Such q exist by the prime number theorem in progressions.
The logarithmic index is log 2 + (log 2)/(2 log P) + O(1/log² P),
so N is abundant. Every prime factor of Φ_d(t) is d or 1 modulo
d, and every prime factor of (P+1)(q+1) is below P since q≤2P−3.
Thus gcd(N,σ(N))=1, v₂(σ(N))=2=1+v₂(N+1), and log W=O(log P).
One may extend the upper endpoint to P³ to exceed even the
superquadratic rank threshold, retaining abundance and the same
valuation conclusions. These examples do not have E=2. They show
why abundance, coprimality, matching 2-adic valuations and
polynomial rank alone cannot force the smooth divisor. The exact
tiny-excess equation at unrestricted size remains open.
