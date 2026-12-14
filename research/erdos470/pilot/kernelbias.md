# A logarithmic list of squarefree parts for rough excess two

Fix C,A>0. As B grows, consider all odd N with

    σ(N)=2N+2,    least prime factor ≥ B,    log N ≤ C B².

Write N=K m² with K squarefree. Among these N there are at most
**O_{C,A}(log B) distinct K ≤ B^A**, including prime K. No count
of primes in N or bound on their individual exponents is assumed.
This is a list-size bound and does not enumerate the list or exclude
all its members. A kernel can be counted just once even if many N
realize it.

More generally there exists η=η(C)>0 such that the K satisfying
log K ≤ B^η in this family have convergent reciprocal sum even as B
varies. In fact for each large B there are O_C(X^(1/2)) possible
K in [X,2X) under this latter restriction. The proof below gives
the same estimate after taking a union over B up to a logarithmic
factor. Compare [kernelmass](kernelmass.md), which does not require
roughness or a size ceiling but handles only composite K.

## A frequent exponent and a quadratic character

Use natural logs. Suppose log K≤B^(1/2). The primes of odd exponent
contribute at most 2 log K/(B log B)=o(1/log B) to log I(N), where
I(N)=σ(N)/N. For fixed large H the primes with exponent ≥H
contribute at most 2C/(H log B) *above B²*. To locate a frequent
bounded exponent just below this scale, take U=B²/4. Even using
every prime from B to U at infinite exponent gives log index

    log(log U/log B)+o(1/log B)
      = log 2 − (log 4)/(2 log B)+o(1/log B)

by the prime number theorem with classical remainder. Above U the
exponents ≥H contribute at most 8C/(H log B) by the size budget.
All primes above VB² contribute at most 2C/(V log B).
Choose H,V sufficiently large depending only on C. Thus a fixed
positive multiple of 1/log B must come from primes in (U,VB²]
of positive even exponent below H. By pigeonholing there is one
such exponent a occurring at ≫_C B²/log B distinct primes q.

Fix an odd prime ℓ dividing a+1. Let χ be the primitive quadratic
character of discriminant Δ=−K if −K≡1 mod 4, and Δ=−4K
otherwise. Distinct K give distinct characters. For any prime r<B
with r≡1 mod ℓ and χ(r)=−1, q cannot occupy any of the ℓ−1
nonidentity ℓth roots modulo r. Otherwise r divides σ(q^a) and
therefore 2N+2, forcing −K≡(Km)² mod r. This argument needs
no independence between different q dividing N.

## Too few inert testers

There are constants b>δ>0 depending only on C with b<1 such that

    ∑_{B^δ < r ≤ B^b, r prime, r≡1 mod ℓ} χ(r)/r ≥ 1.       (1)

To see this, sieve candidates for q up to VB² by removing zero
at odd primes ≤B^b and those extra roots at the inert testers
in the displayed range. Take b so small that Hb<1/20. The
[Selberg square estimate](../split_tail_sieve.md) at z=B^(1/4)
has error O(B). Its denominator retains at least half the Euler
product, since the mean log divisor in that product is bounded by
H∑_{r≤B^b} (log r)/r ≤ (Hb+o(1))log B < (log z)/2.
All local counts are strictly below r for sufficiently large B.
Mertens and 1−x≤exp(−x) now bound the survivors by

    O_C(B²/log B) exp(−(ℓ−1)∑_{inert testers} 1/r) + O(B).

The implied constant is uniform in δ. Hence the inert sum is
bounded by a constant depending only on C. For fixed δ the full
sum of reciprocal primes in the indicated progression is
log(b/δ)/(ℓ−1)+o(1) by the prime number theorem for fixed
progressions. No r in this range divides 2K. Taking δ sufficiently
small once for the finitely many ℓ proves (1).

## A moment with all product sizes retained

Write P for the tester pool in (1) before the character restriction
and S=∑_{r in P}1/r=O_C(1). For a conductor ceiling Q≥2 take

    j=ceil(2 log Q/(δ log B)).

Raise the left side of (1) to j. The coefficient at χ(n) is
u_n/n where u_n counts ordered j-tuples of pool primes of product n.
Unique factorization gives u_n≤j!, and

    ∑ u_n²/n ≤ j! ∑ u_n/n = j! S^j.

Use the classical multiplicative large sieve for primitive Dirichlet
characters, in the form ∑_{d≤Q} ∑*_{χ mod d} |∑_{n≤Y} c_nχ(n)|²
≪ (Q²+Y)∑|c_n|² (dropping d/φ(d) only weakens it). Every product
exceeds Q². On a dyadic block [Z,2Z) containing products the
sieve therefore bounds the sum of squared block sums by
O(∑_{block}u_n²/n). There are O_C(j log B) blocks. Cauchy–Schwarz
across blocks and (1) bound the number of eligible characters by

    O_C(j log B · j! S^j).                                    (2)

For K≤B^A take Q=4B^A. Then j is bounded. Summing over the finite
list of ℓ proves the claimed logarithmic bound.

For X≤K<2X take Q=8X. Here K>1 by parity, hence X>B/2 whenever
there is a solution. Then j≤4 log X/(δ log B) for large B. If
log X≤B^η with η=δ/40 then log(jS)≤2η log B eventually, so
j! S^j≤X^(.2). Absorbing j log B=O_C(log X) proves the stated
square-root estimate. For varying B round B down to a power of two,
using C replaced by 4C in the proof and taking η half the resulting
exponent to absorb rounding. Only O(log X) rounded scales arise,
and bounded B gives bounded K. Summing the dyadic reciprocal
bounds proves convergence.

## Scope and checks

The proof uses the classical large sieve, prime number theorem and
an elementary upper sieve. It has no Lean verification. In particular
it gives no effective test of whether any exceptional character
actually supplies a solution. 

## Other excesses and odd weird squares

For arbitrary positive excess E the same argument gives O_{A,C}(log B)
possible squarefree values sf(2KE) when log K≤√B and sf(2KE)≤B^A.
Use the primitive character of the square class −2KE. If r divides
σ(N), then −2KE≡(2Km)² modulo r. In (1) primes dividing the
discriminant have character zero. Their reciprocal sum in the
tester pool is o(1), since the squarefree value is polynomially
bounded and r>B^δ. This proves the same bias after increasing the
required full prime sum by one. For E=2t² this recovers exactly K
without restricting t. If r|t and r|σ(N), then r|N, impossible
for a tester.

In particular for all odd weird squares with least prime ≥B and
log N≤5B², only O(log B) squarefree parts of E can occur. Indeed
the prime interval argument of [separated](separated.md) through
the first failed insertion does not use primitivity when the prefix
is deficient. At a first failure q≫m/B, the prefix
m contains the full powers through B³ and therefore satisfies
log m≥2 log rad C₀≥(2−o(1))B². The width test uses only T(m)≥0.9m,
and works at abundant prefixes as well. The two copies of q required
by squareness would give log N≥(6−o(1))B², impossible. Hence the
lift never fails, E=O(B), and sf(2E)=2 sf(E) since E is odd.
The [small-discriminant estimate](evenlength.md) further forces
sf(E)>(log B)^D for each fixed D eventually in this range.

[Exact controls](kernelbias.py) · [Output](kernelbias.log). The
checks cover the inert-root implication, ordered-product multiplicity,
the weighted moment identity and the dyadic Cauchy inequality.
They do not test the asymptotic prime estimates.
