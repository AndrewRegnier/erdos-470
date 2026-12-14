# Shorter uncovered ends for divisor sums in a prime band

Suppose d≥K√P distinct primes in [P,2P) divide n, for a sufficiently
large absolute K and sufficiently large P. Take M to be the product
of their full powers in n, and T=σ(M)−M. The subset sums of proper
divisors of M contain [R,T−R] with

    R ≪ P² (log(2P/d) + P/(d log(2+d²/P))).

The previous [square-root threshold](../dense_product_band.md) gave
O(P⁴). In particular d≥P^(1/2+ε) gives

    R ≪ε P² (log(2P/d) + P/(d log P)).

The log in the second term comes from prime spacing. The improvement
over [adaptive differences](../rough_pair_growth.md) uses the same
list of prime differences repeatedly, paying for its large gaps only
once in an integral. This is an ordinary proof for review.

## Consequence for an odd weird number

For a least odd weird n, write u=n/M and E=σ(n)−2n. Then either

    E < R,  or some prime in u exceeds (T−2R+1)/(4P²).

Indeed u is deficient by minimality, and the full list of proper
M digits has maximum successive subset-sum gap ≤4P² by the
[replacement argument](../rough_pair_digits.md). When the prime
bound holds, scale those digits through all divisors of u, adding
one prime power at a time as in that argument. The resulting
interval ends at Tσ(u)−R. This exceeds E since
Tσ(u)−E=M(2u−σ(u))≥M>R. Representing E would represent n by
complementation. Thus small excess and separated primes are still
obstructions. No assumption restricts the multiplicities in M or u.

In particular for any fixed δ>0 a sufficiently rough abundant n
has a dyadic band with d>P/(log P (log log P)^(1+δ)). Otherwise
the reciprocal sum of dividing primes is bounded by a tail of a
convergent series and cannot exceed 1/2. At such a band the
alternative above uses R ≪δ P² (log log P)^(1+δ).

## A prime interval and a supply of reusable differences

Reserve half the primes for later divisor replacements. Split the
rest into four groups of size floor(d/8), discarding leftovers from
the construction. In the first group use [Szemerédi and Vu, Lemma
9.3](https://arxiv.org/abs/math/0507539) with L=8P (round up).
The subset sums contain a progression of L terms and step q.
Its span is at most 2P floor(d/8), so q≤floor(d/8)/3. Take q−1
primes from the second group. They are units modulo q since q<P.
Their subset sums cover all residues as each successive unit grows
any incomplete residue set by at least one. If their total is V,
the progression starting at A now supplies [A+V,A+(L−1)q],
of width at least 2P. Attach every remaining singleton prime as
an optional weight. Each fits and the new width W is ≥dP/2.
Both endpoint losses relative to total weight are O(dP).
Only the primes themselves were used, leaving all products available.

Call the last two groups B,C. At each step until W≥4P² put
t=W/(2P). Take a fresh r in C and two members a<b of B with
largest difference Δ≤t. Use either ra or rb, joining the two
translates since rΔ≤W. This increases W by rΔ and costs at most
4P² at each endpoint. Unique factorization permits B to be reused
for every fresh r. We now justify that C never runs out.

## Bounding the number of steps

Write g_i for consecutive gaps in B and

    H(v)=1+#{i : g_i>v/2}.

At scale t, split at gaps greater than t/2. The largest piece by
count has s≥|B|/H(t) primes. Since H(t)≤1+2P/t and t≥d/4,
s≫d²/P, in particular s≥2 by choosing K large. Its diameter is
at least c s log(2+s) by the Brun–Titchmarsh inequality applied
with modulus one (or the elementary upper-bound sieve for an
interval of that length). If the diameter exceeds t, walking from
the first point until first reaching distance t/2 gives a difference
in [t/2,t]. Otherwise take the endpoints. Thus, writing
J=log(2+d²/P), the step t → t' obeys

    t < t' ≤ 2t,    t'−t ≥ Δ/2 ≫ min(t,dJ/H(t)).

Consequently the integral from t to t' of

    1/v + H(v/2)/(dJ)

is bounded below by an absolute positive constant. Indeed v≤2t
there, so H(v/2)≥H(t). The intervals of integration are disjoint
apart from endpoints. They lie within [d/4,4P]. The integral of
H(v/2) there is ≤4P+4∑g_i≤8P, since a gap contributes only
for v<4g_i. Thus the step count is O(log(2P/d)+P/(dJ)).
This bound also applies to any partial sequence. It is less than
floor(d/8) for K sufficiently large since P/d≤d/K². This proves
termination and the asserted endpoint losses.

Attach every remaining proper weight in increasing order. Weights
≤4P² already fit. Above that threshold the reserved half provides
smaller replacement divisors of total ≥the new weight by the
[earlier proof](../rough_pair_digits.md). Those replacements have
at least two prime factors counting multiplicities, and contain
a reserved prime. Thus none was spent in this construction, even
though every singleton was used. This preserves both endpoint losses.

## How sharp can this be?

For fixed 1/2<β<1 take H=P^β. Partition [P,2P) into intervals
of length at most H. By the prime number theorem some [a,a+H]
inside the band contains at least H/(3 log P) primes for large P
(shift the last interval left if needed). Choose d=floor(H/(4 log P))
of them and take their squarefree product M. Set j=floor(P/(32H)).
With at most j semiprime weights a sum of primes, semiprimes and
the unit is at most

    1+2Pd+j(a+H)² < (j+1)a²−1,

since j(2aH+H²)≤5P²/32 and 2Pd=o(P²). With more semiprimes
or a weight of degree at least three it is at least (j+1)a².
Thus an actual hole occurs at (j+1)a²−1, well below T/2. This
forces R≫P³/(d log P), matching the order above for these d.
This is a limitation of the band in isolation. The hole need
not be the excess of any abundant number.

[Finite check](bandspan.py) · [Output](bandspan.log). Nine examples
use exact prime subset sums in place of the progression theorem,
then verify disjoint product pairs and the final width. They test
the seed construction only. No Lean verification or explicit K.
