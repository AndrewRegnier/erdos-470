# Uniqueness with shared primes at unequal exponents

Use the [tail pair](tailpair.md) notation. Fix ε>0 and a finite set
S of odd primes, possibly empty. For each B take a common deficient
odd part w supported below B, τ=2w/σ(w), Y=B^τ, with Y/B→∞.
Consider N=wh with all primes of h at least B and

    0 < e = σ(N)−2N ≤ exp(o(Y)),     log h ≤ (K−ε)Y.

For r in S require v_r(e)≠v_r(2w) and the sum of the minima of these
two valuations over S to be o(B/log B). Use uniform error bounds.
Then all candidates eventually have the same divisor-sum ratio.
In particular there is at most one per fixed excess, and at most
one overall if e<B. At excess two one can use any fixed S dividing w
(in the sense that every prime in S divides w).

With no extra hypotheses take **K=2/√3**, up from 4√2/5.
Here are strict lower bounds for the constants K in other cases.

| S | t | K exceeds |
|---|---:|---:|
| 3 | 1 | 1.6329 |
| 5 | 1 | 1.3731 |
| 7 | 1 | 1.2961 |
| 3,5 | .85 | 1.9225 |
| 3,7 | .69 | 2.0225 |
| 3,5,7 | .66 | 2.3947 |
| 3,5,7,11 | .67 | 2.6528 |
| 3,5,7,11,13 | .66 | 2.9109 |

The constants use selected rational t, without an optimality claim.
For example, at w=525 the [single-tail bound](valuationcost.md)
requires log h≥(2.111439…−o(1))Y for excess two, and the present
argument allows at most one such h up to log h=2.3947 Y.

## A determinant

For two tails h₁,h₂ put g=gcd(h₁,h₂). At every shared p with
exponents i,j put l=gcd(i+1,j+1). Then

    σ(w) g ∏_{p shared} (p^l−1)/(p−1)  divides  e₁h₂−e₂h₁.

Indeed the right side is σ(w)(σ(h₁)h₂−σ(h₂)h₁). The product
divides each σ(h) by geometric factorization, and g divides both
tails. These factors need not be coprime. If the ratios differ the
determinant is nonzero. Thus, with C=K−ε,

    Σ_p (min(i,j)+gcd(i+1,j+1)−1) log p ≤ (C+o(1))Y.

Absent primes have exponent zero. The second summand retains full
weight i when i=j and is always nonnegative.

## Pricing the two appearances

Let M be the product of S. On a unit class a modulo M let c,d be
the first two positive exponents whose geometric sums are coprime
to M. They exist by taking lengths prime above max S. For empty
S take c=1,d=2. By [valuationcost](valuationcost.md) the union of
the primes using a forbidden exponent contributes o(1/log B) to
the log indices of the two tails.

For any fixed t>0, charge i+j plus t times the determinant weight
above at each prime. A prime in either support costs at least c,
and membership in both costs at least c+b in total, where

    b=min((1+2t)c, d+tc).

Indeed equal exponents cost at least (2+2t)c. Unequal positive
exponents cost at least c+d+tc. Here and below omit the exceptional
primes when using these lower bounds.

Set Z to the geometric mean of √(cb) over the unit classes,
X=ZY, λ=1/(X log X), u(p)=log(p/(p−1)). By saturation of both
indices, charging nonexceptional primes once for union and once
more for intersection gives

    2 log τ ≤ λ(2+t)(C+o(1))Y + o(1/log B)
             + Σ_{p≥B} [(u(p)−λ c log p)_+ + (u(p)−λ b log p)_+].

The costs depend on the class of p. For either cost j=c,b the
positive part on one class stops at (1+o(1))X/j. By the prime number
theorem in fixed progressions and partial summation as in valuationcost,
that class contributes

    [log τ + (log(Z/j)−1)/log X + o(1/log X)] / φ(M).

The logarithmic corrections cancel by definition of Z. Consequently
(2+t)C≥2Z−o(1), impossible with K=2Z/(2+t). The empty case takes
t=1. Equality of ratios means e₁h₂=e₂h₁, proving both uniqueness
conclusions by cancellation and the prime cutoff.

## How many coincidences can survive?

For fixed w in the empty-S range the number of **weird** candidates
is O_w(log B log log B), improving the previous O_w(B). Indeed
e=O_w(B) by the closing argument of tailpair, which only requires
a coefficient strictly below two. If there are at least two candidates,
their excesses are distinct. Write each excess as its part below B
times either 1 or a single prime ≥B. The parts below B must coincide
by the common ratio. If one remaining factor is 1, that number divides
all the others, impossible by strict increase of the index along proper
multiples. Thus every excess equals k p for a common k. The ratio
identity makes N/p constant, an integer since p divides N by comparing
to any other candidate.

For a pair whose reduced ratio is p/q with p,q primes, write the
numbers as xp,xq. If i,j are the exponents of p,q in x (possibly
zero), equal abundancy indices imply

    1+1/(pσ(p^i)) = 1+1/(qσ(q^j)),

so the repunits of lengths i+2,j+2 in bases p,q have a common
value R. Both bases lie in [B,O_w(B)]. For lengths u,v the product

    p^u q^(−v) (q−1)/(p−1)

differs from 1 by at most 2/R and is unequal to 1 by the formulas
p^u=(p−1)R+1 and q^v=(q−1)R+1. The three-positive-rational case
of [Matveev's bound, Theorem 9.4](https://doi.org/10.4007/annals.2006.163.969)
therefore gives log R ≪_w (log B)^3 (1+log max(u,v)). Since
log R≥(max(u,v)−1)log B, this implies max(u,v)≪_w
(log B)^2 log log B. Further, any two lengths for the same R
in this base range differ by O_w(log B log log B), by comparing
log R=(u−1)log p+O(1/B). A length determines the base uniquely.

The same x therefore works throughout, so the
common R and the length count give the asserted bound.

## Checks and limits

[Exact script](taildet.py) · [Replay](taildet.log). Nine class tables
use rational powers after clearing roots, with local arithmetic tests
through exponent 32. The determinant test covered 8,911 odd abundant
pairs, including 7,828 with unequal exponents at a shared prime.
23625 and 48825 have equal ratios, illustrating why a zero determinant
must be handled separately. No effective starting B, independent
proof review or Lean verification. These statements permit a witness.
