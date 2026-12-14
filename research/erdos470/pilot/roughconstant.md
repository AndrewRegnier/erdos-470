# The coefficient one bound for rough weird numbers

For every fixed ε > 0 and all sufficiently large real B, **every weird N
with all prime factors ≥ B** satisfies

    0 < σ(N)/N − 2 ≤ exp(−(1−ε) B²).

In particular N/gcd(N,σ(N)) ≥ exp((1−ε) B²). There is no restriction
on primitivity, number of primes, prime gaps or exponents. This improves
the unspecified positive coefficient in [the endpoint bound](../rough_fixed_gap.md).
The coefficient one is a lower bound for the exponential rate. Optimality
is unknown, and excess two is still possible under this inequality.

This is an ordinary proof using the prime number theorem with the classical
error term, the earlier band and mesh lemmas, and a new construction for
thin bands. No computation is needed for the asymptotic argument.

## Notation and tools

Write I(n)=σ(n)/n, T(n)=σ(n)−n and F(n)=I(n)+g(n)/n, where g(n) is
the least nonnegative undershoot of n by a subset of its proper divisors.
For a deficient integer F=2. Every divisor of N is nonpseudoperfect
because a representation would scale. For any such divisor v and coprime
t with vt dividing N, the lower weights are

    c z,   c | v,   z | t,   z < t.

They have total L=σ(v)T(t), disjoint from the top proper weights t c
for c a proper divisor of v. If the lower sums cover [A,L−A] with
A<t, then

    F(vt) ≤ F(v) + A/(vt).

Indeed the closest undershoot at v leaves t g(v) ≥ t after scaling.
If this is above L, use all lower weights. Otherwise a representation
would exist unless t g(v)>L−A, in which case use L−A. This is the
[band decrement argument](../spectrum.md).

For a digit set of total T whose subset sums cover [R,T−R], write
W=T−2R+1 for interval length and G for the maximum gap of the sums.
If W≥qG we may take independent copies at 1,q,...,q^a and obtain
the corresponding central interval with radius R and gap at most G.
Each scale joins because the preceding scale alone supplies the required
width. The low fringe remains and reflects to the high fringe. This can
be iterated over coprime prime powers as in [the band lift](../rough_pair_digits.md).
We also use the elementary rule that a single optional weight no greater
than the current interval length can be appended while retaining the radius.

## A large starting interval

Let Y be the first power of two ≥ exp(32 B²), and k the product of all
exact prime powers of N below Y **by prime base**. By the band summation
in [spectrum.md](../spectrum.md),

    I(N) ≤ (F(k)+O(Y^−2)) exp(O(Y^(−1/16))).

Indeed above Y retain full bands containing more than P^(15/16) primes
in [P,2P). Each raises F by at most P^(6−P^(15/16)); discarded bands
have total log index O(Y^(−1/16)). Thus we may assume I(k)>2 since
otherwise F(k)=2.

Consider the dyadic bands below Y starting with the one containing B.
Call a band dense here if it has at least P/(log P)^4 distinct primes
of k, and let C be the product of their full powers over all such bands.
The other bands together have log index O((log B)^−3), by summing
2/(log P)^4 over dyadic bands by the integral test.
Hence I(C)≥2−O((log B)^−3). In particular

    log C ≥ (1−o(1)) B².

To see this, for fixed 0<η<1, the product of the primes in
[B,(1−η)B²] has log asymptotic to (1−η)B². If C were smaller than
that product, it could have no more distinct primes than this interval
contains. Its index is then at most the product of p/(p−1) over that
interval, since these factors decrease with p. The classical PNT with
error O(x exp(−c sqrt(log x))) and partial summation give this product
as 2+log(1−η)/log B+o(1/log B), a contradiction.

Take M to be the full part of C in its highest dense band [P,2P),
v=C/M. The [band construction](../rough_pair_digits.md) gives proper M
digits of radius R≤P^6 and gap G≤4P². As M≥P^(P/(log P)^4),
R and G are C^o(1). The band has index 1+O(1/log P) by the prime
number theorem, so I(v)≥3/2 eventually. Lift the M digits across v,
whose primes are below P. This covers [R,T(M)σ(v)−R]. Its length
divided by C is at least 1/(3(log P)^4) ≫ B^−8 as P≤Y.
By the [reciprocal mesh](../reciprocal_mesh.md) the maximum, over proper
s | v, of

    (s − sum of all divisors of v below s)/v

is at most B^(−κB) for some fixed κ>0. Its reciprocal-mass hypothesis
holds since I(v)≥3/2. Append M s in increasing order. The preceding
length suffices at each step by precisely this defect bound. Thus the
proper C sums cover [R,T(C)−R]. We may use gap G₀=R+1 throughout,
since the fringe on each side has length R. In particular write

    W₀=T(C)−2R+1 ≥ 0.9 C,     G₀=C^o(1).

Also T(C)<C+R, as otherwise C would be pseudoperfect.

## The initial smaller bands

Fix 0<δ<1/10. Attach to C the full product u of nondense bands
with P<C^(1−δ). Their prime bases are below 2C^(1−δ), so W₀≥qG₀
for each. Lift the proper C digits through u. The omitted weights
C s with s a proper divisor of u are at most Cu/B, below the new
interval length T(C)σ(u)−2R+1. Appending them gives the entire proper
Cu interval with radius R. Therefore F(Cu)≤2+R/(Cu). Indeed if Cu
is abundant its upper endpoint must fall short of Cu, and that endpoint
is an attainable undershoot.

## The thin band construction

Process the remaining nondense bands in increasing P. Discard any with
d<P/C^(1−2δ) distinct primes. For each retained band t (the full product
of its exact powers), we have

    P≥C^(1−δ),   C≤P²,   d≥P/C^(1−2δ)≥P^δ.

We will build a central interval of radius A≤P^Oδ(1) using exactly
the family c z for c | C and proper z | t. Its total is σ(C)T(t).
The point is that the old C interval allows products of *unequal* small
differences to join. The individual band need not have a central interval.

Pair consecutive band primes disjointly. Their differences sum to less
than P, so at least d/4−1 pairs have difference h≤4P/d. Choose
r=floor(d/5) of these pairs. In particular each h satisfies G₀ h ≤ W₀
for large B since h≤4 C^(1−2δ). Choose integers L,J depending only
on δ with δL>2 and δJ>L+3.

Start with the proper C digits at z=1. For every nonempty subset of
at most J chosen pairs, form all products selecting one prime of each
pair. Partition the products by sign in the expansion of the product
H of the positive differences. The sum of the positive group exceeds
the sum of the negative group by H. For each proper divisor c of C
independently choose to use every product on one side scaled by c.
These choices contribute a translate of H times the proper C sumset.
Groups for different subsets are disjoint by unique factorization,
and their scales are proper since J<d. No c=C is used.

Take the groups in increasing degree. A singleton joins since G₀ h≤W₀.
For each later group remove one pair from it. Its predecessor already
contributed length increment T(C) H/h, enough to bridge G₀ H.
Each choice is symmetric about half its total available weight, so
the resulting interval is central in the used weights, including their
unselected alternatives. Its length exceeds

    T(C) binom(r,J) > C (2P)^(L+1)

eventually. Its radius A is at most the total used, which is bounded
by σ(C)(1+sum_{j=1}^J binom(r,j)(4P)^j) ≤ P^Oδ(1).

Finish the remaining scales z | t, z<t, in increasing order. A scale
means all c z, c | C. Every unprocessed weight at z≤(2P)^(L+1)
fits already. For larger z all smaller scales have been completed,
including in particular their previously untouched weight C times
the scale. There are two cases.

* If at least d/2 primes have spare exponent in z, delete L+1 fixed
  prime factors of z with multiplicity and insert any L distinct spare
  primes avoiding those deleted. These give distinct earlier scales
  between z/(2^(L+1)P) and 2^L z/P. Their number exceeds 2^(L+1)P
  eventually since δL>2. The earlier C weights alone added more
  length than C z. Thus every remaining weight at z fits.
* Otherwise z uses at least d/2 primes at full exponent. Its scale is
  untouched by the seed. Deleting each such prime separately shows the
  earlier C weights added length at least C d z/(4P) ≥ G₀ z. Insert
  the proper C digits at scale z, gaining T(C)z. If C z now fits,
  append it. If not, exchange one full prime for a different spare
  prime (there is one since z<t). The result y is a proper scale
  strictly between z/2 and 2z. If y<z, its C weight already contributed
  more than C z/2, so C z would fit after all. Otherwise the next
  scale x satisfies z<x≤y<2z. It too is untouched: z has at least
  d/2 prime factors, so x>z≥P^(d/2)>(2P)^J. Since T(C)z≥G₀ x,
  insert the proper C digits at x. Now T(C)(z+x) exceeds C z,
  and after C z is added the length exceeds C x as well. Complete
  both scales and resume at the next unprocessed scale.

Here every previous C weight contributes its full value to interval
length, since no such weight was used by the seed. Proper C digit
insertions use the actual gap bound and increase length by their entire
total. This proves central coverage with unchanged radius A.

## Summation and conclusion

At the current stage write the earlier product as v=C u, allowing u to
include all previously retained nondense bands. Its primes outside C
are below P. The constructed lower interval has gap at most A+1 and
length at least t/(2P)−2A since T(t)≥t/(2P). As t≥P^d, its length
exceeds 2P(A+1). Lift through u. This supplies exactly the lower family
for vt with radius A<t, hence F(vt)≤F(v)+A/(vt). These increases sum
to o(C^−2), since A/t≤P^−10 eventually and P≥C^(1−δ).

There are O(B²) bands below Y, and each discarded one has log index
at most 2 C^(−1+2δ). Restoring them by multiplicativity bounds I(k)
by 2+O(C^(−1+3δ)). The part above Y adds O(exp(−2B²)) in the initial
inequality, using F(k) in place of I(k). To bound **F(k)** itself,
nesting of reciprocal divisor sums gives F(k)−F(v)≤I(k)−I(v) for
the final retained v, so the same 2+O(C^(−1+3δ)) bound holds there.
Taking δ sufficiently small in terms of ε proves the result. The
denominator statement follows because a positive rational excess in
lowest terms is at least the reciprocal of its denominator.

## Extension to a fixed nonpseudoperfect base

For any fixed positive nonpseudoperfect w, set θ=g(w)/σ(w) and
τ=1+θ. Then for all sufficiently large B and arbitrary h supported
on primes ≥ B with wh nonpseudoperfect,

    I(wh) ≤ F(w) + exp(−(1−ε) B^τ).

Here 0<θ≤1. Apply the preceding proof to h with the following changes.

* Take Y the first dyadic integer ≥ exp(32 B^τ). Above Y apply the
  same band estimate starting at wk. If I(k)<τ, scaling the closest
  undershoot at w and using all lower weights gives F(wk)≤F(w) since
  σ(w)T(k)<k g(w). Otherwise I(C)≥τ−O((log B)^−3). The greedy
  prime product argument now gives log C≥(1−o(1))B^τ. The mesh still
  applies because I(C/M)≥1+θ/2 eventually and log P=O(B²).
* We have W₀≥θC/2 in place of 0.9C. This suffices for the initial
  lifts through u and for the omitted weights at most Cu/B. After
  obtaining all proper Cu sums with radius R, lift those digits
  through the primes of w, all fixed. The resulting lower family gives
  F(wCu)≤F(w)+R/(wCu) by the decrement argument. The upper bound
  T(C)<C+R still holds because C is nonpseudoperfect.
* In the thin bands use a block of K=ceil(5/θ) scales in place of
  the two-scale finish. At the high scale z with few spare primes,
  exchange each of the at least d/2 full primes in turn for one fixed
  spare prime. These distinct proper scales lie in (z/2,2z). If
  two of them are earlier, their C weights already suffice for C z.
  Otherwise the K consecutive scales starting at z all lie in [z,2z)
  and are untouched. Insert proper C at each, using G₀ z at the first
  and the first gain T(C)z≥2G₀ z thereafter. The total length gain
  is at least KθCz/2>2Cz. Every pending C weight therefore fits.
  All other inequalities in the construction require only W₀≫_w C.
* Include w among the factors outside C when lifting each thin band's
  lower family. The increase of F has the same bound. Upon restoring
  discarded bands use I(v)≤F(v)≤F(w)+o(1) for the retained product v
  including w. The error is O_w(C^(−1+3δ))+O_w(exp(−2B^τ)).

This does not require a bound on the exponents in h. The threshold for
the starting value of B can depend on both w and ε.

## Finite illustration

Run `python3 -B roughconstant.py` in this directory. The small trial
uses C=2925, twelve primes in [2500,5000), and six paired differences.
It checks the signed product choices, verifies every insertion inequality
across all 4095 proper scales, uses the two-scale repair once, and checks
the final total against σ(C)T(t). It illustrates the finite mechanics,
independently of the asymptotic estimates for the existence of such bands.
