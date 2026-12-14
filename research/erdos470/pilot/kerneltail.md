# A summable exceptional set without a squarefree-part ceiling

Write sf for the squarefree part, so n/sf(n) is square. There is an
absolute c>0 with the following property. Take all odd positive N
of excess E=σ(N)−2N twice a positive square, including E=2. Let B
be the least prime of N. Retain N with B sufficiently large and

    log N ≤ c B² √(log B log log B).

The **distinct** K=sf(N) of all these retained numbers satisfy

    #{K in [X,2X)} ≪ X exp(−(log log X)²).

In particular the sum of 1/K converges. The bound includes prime K
and has no independent size ceiling on K. It holds in particular
for every fixed log-size coefficient C in log N≤CB², for sufficiently
large B depending on C. The [bounded list](kernelzero.md) remains
stronger for polynomial K. Compared with [residualkernel](residualkernel.md),
outside a reciprocal-summable set, the remaining prime kernels p
of excess two must also violate the displayed size condition or
have bounded least prime. No exclusion of individual exceptional
kernels follows. This is an unconditional analytic draft for review.

More generally for arbitrary positive E the same count applies to
distinct d=sf(2KE) satisfying d≥B. For E twice a square d=K, and
K≥B since σ(N) is even and N is odd, so N is nonsquare.

## Test every exponent, including odd ones

Round B down to a dyadic value, still called B, allowing a fixed
factor in c. Write L=log B, W=log L, and χ_d(r)=(−d/r) at odd
primes, including zero at divisors of d. If q^a exactly divides N
and ℓ is **any** prime dividing a+1, take primes r<B with r≡1 mod ℓ.
Whenever χ_d(r)≠1, all ℓ−1 nonidentity ℓth roots modulo r are
forbidden for q. Otherwise r divides σ(q^a) and hence σ(N).
Writing N=Km² gives −2KE≡(2Km)² mod r, a nonzero square as r<B.
Removing square factors gives χ_d(r)=1. This covers ℓ=2 via
the residue −1 and also rules out ramified testers. In particular
the frequent-exponent proof in kernelzero can use all exponents
here, with ℓ=2 allowed, without its restriction on log K.

## Most d pass a uniform character estimate

Fix X≤d<2X. Since E≤N² and d≤2NE, for large B

    L/2 ≤ log X ≤ B³.

Use primes ℓ≤√(LW)+1, h=ℓ−1, and let D≥100 be a sufficiently
large absolute constant. Split (L^D,B^.01] into consecutive blocks
(R,min(R²,B^.01)] by repeated squaring. Also split at exp(√L)
if needed. There are O(W) blocks. For each block put

    Z(d) = ∑_{r in block, r prime, r≡1 mod ℓ} (h/r) χ_d(r).

Except for ≪ X exp(−c₁ min(log X,L³)) integers d in [X,2X), every
one of these sums has absolute value ≤W^(−2), for an absolute c₁>0.

To prove this take j=min(floor(L³),floor(log X/(16 log R))).
Here j≥1 since log R≤.01L. Expand the 2j-th moment over all integers
in [X,2X), dropping squarefreeness. For an ordered tuple of primes
with nonsquare product the character product has mean zero over a
period equal to their radical by CRT. The incomplete sum is bounded
by that radical, at most their product, which cancels the reciprocal
weights. For a square product pair up equal primes, overcounting by
summing over all pairings. The moment is therefore at most

    2X (2j ∑_r h²/r²)^j + (h R²)^(2j)
    ≤ 2X (4j h²/R)^j + X^(3/8).

Here h≤R, and integer counts use at most 2X. Markov multiplies by
W^(4j). As j≤L³ and R≥L^100, the first term after multiplication
is ≤2X exp(−j log R/2), and the second ≤X^(1/2) eventually.
Now j log R≫min(log X,L³) even with the floors. Union over the
blocks and ℓ costs only O(LW), absorbed by decreasing c₁.

## How many roots must be avoided

For each nonexceptional d from the preceding paragraph and each ℓ,
the weighted reciprocal sum on the testers with χ_d≠1 is at least

    (1/2) log(L/W) − O(1),                                  (1)

with the possible exception of one ℓ where it is at least
(1/4) log L − O(1). Indeed 1_{χ≠1}≥(1−χ)/2 and the summed bias
is O(1/W). For clarity, the progression estimates for the full
pool follow from the [quantitative Linnik theorem, Theorem 2](https://terrytao.wordpress.com/2015/02/22/254a-notes-7-linniks-theorem-on-primes-in-arithmetic-progressions/)
and Landau–Page as in [evenlength](evenlength.md). Pad ℓ by a
power of two to a modulus Q in [L²,2L²). Average over all unit
classes equal to 1 modulo ℓ. The possible exceptional character
averages to zero unless its conductor divides ℓ, hence equals ℓ.
Landau–Page allows at most one such ℓ across these comparable
moduli, taking the exceptional threshold sufficiently small.
There is no primitive nonprincipal character of conductor 2.

For all other ℓ the sum of h log r up to t in the progression is
t with relative error O(exp(−c₂ log t/log Q)+log² Q/Q) for t≥L^D,
apart from removing prime powers at cost O(h√t log² t). Partial
summation with weight 1/(t log t) gives log(L/W)+O(1), since
the exponential error integrates to O(1). For the one exceptional
ℓ start instead at exp(√L), a block boundary, and apply Siegel–
Walfisz directly to ℓ≤L with any fixed log saving larger than 4.
This gives (1/2) log L+O(1) before halving. The same estimates by
partial summation give ∑ h log r/r ≤ (.01+o(1))L on each chosen
full pool. All implied constants are independent of d.

## A size contradiction

For each ℓ sieve the possible bases q in [U,2U), U≥B. Exclude zero
at odd primes through B^.01 and the additional h roots at the chosen
testers with χ_d≠1. The [Selberg square estimate](../split_tail_sieve.md)
at z=B^.05 costs O(B^.2) in error. The denominator retains at least
half the full Euler product since the expected log divisor is at
most (.02+o(1))L by the preceding estimates and Mertens. Hence (1)
bounds the base count by

    ≪ (U/L) √(W/L),

with √(W/L) replaced by L^(−1/4) for the possible single exception.
These bounds are for one fixed d and apply on all base intervals.

Set H=η√(LW) for a sufficiently small fixed positive η, Y=B²,
λ=1/(HY log Y), and u(q)=log(q/(q−1)). The sum over primes q≥B
of (u(q)−λH log q)_+ is log 2−1/log Y+o(1/L) by the prime number
theorem with classical remainder, with cutoff Y+O(1). Adding
λ log N to that sum covers log I(N) except for an extra charge
of at most min(u(q),λH log q) for each exponent a<H with
u(q)>λa log q. For such a base choose a prime ℓ|a+1, including
2 for odd a. Then q≤8YH/ℓ since a≥ℓ/2. On dyadic intervals up
to Y the charge per prime is O(1/Y), and above Y it is ≤2/q.
Summing the counts, the total extra charge is

    ≪ √(W/L)/L · ∑_{ℓ≤H+1 prime} (1+log((H+1)/ℓ)) + W L^(−5/4)
    ≪ η/L + o(1/L),

using partial summation and log H∼W/2. Choose η to keep this below
1/(2 log Y) eventually. Abundance forces log N≥HY/2. Choosing
the original c sufficiently small, allowing for dyadic rounding,
excludes every nonexceptional d.

Finally there are O(log X) dyadic B values and L≥(log log X)/3.
The exceptional count summed over these B is therefore
≪ X exp(−c₃(log log X)³), sufficient for the claim. The reciprocal
sum follows by summing over dyadic X.

[Finite checks](kerneltail.py) · [Results](kerneltail.log).
They check the local implication including odd exponents and compare
small exact moments with the pairing and period bounds. They do not
establish the analytic estimates. No effective c or Lean proof is
claimed.

## A movable cutoff for excess two

The same exceptional count holds for K=sf(N) at E=2 if **some**
large cutoff B satisfies the following conditions. Let w contain all
full powers in N at primes below B and let τ=2w/σ(w). Require

    K≥B,     B^τ ≥ 2B,     log N ≤ c B^τ √(log B log log B).

Here c can again be chosen absolute and small. There is no bound
on w beyond the conditions above. In particular for any fixed
deficient w this covers an arbitrary tail on primes ≥B with at least
one odd exponent, even when N has small prime factors.

To see this, keep the original cutoff B for the size calculation.
Use a dyadic B₀≤B<2B₀ for the tester pools only. Since 1≤τ≤2
under the conditions, log X≤B₀³ eventually and log X≥(log B₀)/2.
The same moment exceptional set works for **all** such B together
in this dyadic interval. Indeed for every odd prime r dividing
σ(N)=2N+2 one has r∤N and (−K/r)=1 even if r is below the largest
prime of w. Thus the root exclusions apply without any change to
the testers. Sieve bases only in the tail N/w, using the bounds
above with L=log B₀, W=log L and H=η√(LW).

Use Y=B^τ and λ=1/(HY log Y). The sum of baseline allowances
over q≥B now equals

    log τ − (1−B/Y)/log Y + o(1/L)

uniformly for 2B≤Y≤B². This follows by subtracting the Chebyshev
sum below B from the one through Y in the cost calculation.
The deficit is at least 1/(2 log Y) before the error. The tail
has index strictly above τ by coprimality with w. The extra charge
estimate is unchanged since log Y≤2 log B and Y≥B. Decreasing η
gives log(N/w)≥HY/4 eventually, contradicting the size hypothesis
for small enough c. The dyadic summation is as before. The factor
two in Y≥2B keeps the allowance deficit uniform. This proof does
not handle a prefix so close to perfect that Y/B tends to one.
