# A bound on prime count from the largest exponent

Suppose n is odd and weird and all its proper divisors are deficient.
This includes the least possible odd weird integer. Set

    e=σ(n)−2n,   K=n/gcd(n,e),   L=ceil(log₂ K),
    d=ω(n),      A=max{a : p^a exactly divides n}.

For any fixed 0<δ<1, if A≤L^(1−δ), then as L tends to infinity

    d = O_δ(L/log L),     log₂ n = O_δ(L²/log L).

Thus in this range K≥exp(Ω_δ(d log d)) and
K≥exp(Ω_δ(√(log n log log n))). This improves the orders in
[prefixrank](prefixrank.md) and [exchange](exchange.md) under the
exponent hypothesis. It includes squarefree candidates. It does not
eliminate small excess, where K can already equal n. Large exponents
remain a limitation. This is an ordinary proof for review.

## Preparing local sums

All logs below are base two. Use the preliminary bounds of exchange:
for every exact power p^a one has e<2n/p^a, p^a<K, n/K≤e<n
and σ(n)/gcd(n,e)<3K. Indeed e/gcd(n,e) cannot equal one since
then e is itself a proper divisor. We also use d<4096L from
prefixrank, only to bound log d.

Put η=δ/5. Assume d≥10000 L/(η log L) for arbitrarily large L.
Take the shortest initial segment B of full powers ordered by prime
with B≥K². It exists since n≥d! and has B<K³. Also ω(B)<.01d,
since the product of the smallest floor(.01d) primes is at least
floor(.01d)! and its log exceeds 3L for large L.

For every base outside B write S_p=1+p+⋯+p^a=v_p R_p with
positive integers v_p,R_p so that

    ∏ R_p divides n/B,     ∑ log v_p ≤ 4L+2.

To do this, delete prime factors with multiplicity from the S_p until
their product divides n/B. The discarded product divides
B σ(n)/gcd(n,e) by comparing valuations, since gcd(n,e)=gcd(n,σ(n)).
Here v_p is a discarded factor, not a valuation. In particular
fewer than .001d sources have v_p>L^η for large L.

Order the bases outside B by full power. Among the first floor(.05d)
let U be the greatest full power. Discard sources with v_p>L^η
or p≤L^η. More than .04d remain, each with R_p>1. Some common
value v occurs on at least .04d/L^η rows.

For each such row mark p and one prime dividing R_p. Draw an arrow
to every other row whose base or retained factor contains either
mark. Each mark occurs as a base at most once and in at most A
retained factors. Thus any induced undirected graph has average
degree at most 4(A+1). Greedy deletion supplies an independent set
of size at least

    .04d/(L^η (4A+5)) ≫_δ L^(δ−η)/log L.

This exceeds sv for s=ceil(log(2d+1)), since v≤L^η. Select sv
rows, divided into s ordered blocks of length v. No selected base
divides a selected R, and each R has a private prime. Consequently
T=∏ p^a R_p over these rows divides n/B. Also T≤U^(3sv) since
S_p≤1.5p^a. In particular log T/log U=o(d).

## A signed identity with a common denominator

In one block write X_i=p_i+⋯+p_i^(a_i) with the last term denoting
the full power, so 1+X_i=vR_i. For each of the v cyclic orders
j₁,…,jᵥ take

    ∑_{i=1}^v (−1)^(i−1) R_{j_i} ∏_{h<i} X_{j_h}.

After multiplication by v this telescopes to
1−(−1)^v ∏ X_i. Sum the original expressions over all rotations,
then add (−1)^v ∏ X_i **once**. The result is exactly 1.

After expansion, the unsigned terms are distinct. A private prime
records which R occurs, if any. Valuations at selected bases record
the chosen powers and hence the length of the preceding segment.
The next index and length determine the cyclic order. Terms with
no R come only from the final product. Every term has at least one
mark, and those marks occur nowhere in other blocks.

For each nonempty subset of blocks multiply their identities.
All resulting terms are distinct even across different subsets by
the same decoding. Every term divides T. In each expansion choose
either all positive terms or all absolute negative terms. This gives
an interval [a₀,a₀+W] with W=2^s−1≥2d inside [0,σ(T)].

Repeat at each divisor of B. As in prefixrank the weights are
disjoint and yield [a₀σ(B),(a₀+W)σ(B)]. Indeed the divisors of
B up to z sum to at least z/(2d) for 1≤z≤B by the prefix
bound in exchange. At each next divisor take z up to it from below.
Write w=Wσ(B)≥K² for the width. The entire interval lies below e:
n≥B U^(.9d) by the later full powers, T≤U^o(d), and
log U≥log(floor(.05d)) since the powers are distinct. These give
n/K>2BT>σ(BT) for large L by the assumed lower bound on d and
deficiency of BT. All weights used divide BT.

## Repeated powers available

Suppose at least .01d of the later bases outside B (after the first
floor(.05d)) have exponent ≥2. Discard those for which the exponent
of p in T is ≥a−1. Each costs at least (log U)/2 of log T, so
only o(d) are discarded. Apply the pair translation in
[prefixrank](prefixrank.md) with this remaining pool and excluded
divisor BT. There are more than 6d pairs, the starting pair products
are at most K²≤w, and the complement of the pool retains B. Its
truncated divisor bound therefore holds. This gives a representation
of e and a contradiction.

## Mostly single powers

Otherwise at least .92d later bases have exponent one. At most
o(d) of these divide T, since each is ≥U. Select all remaining
ones as Q, their squarefree product, with k=ω(Q)>.9d. Write m=n/Q.
In particular B divides m.

We claim that for any base p of m with preceding full prefix u in m,

    p ≤ .8d σ(u).

Beyond B this follows from B≥K². Within B, u agrees with n's
prefix. If the claim fails, p>.8d, and the reciprocal sum of all
remaining bases of n is o(1) uniformly. Indeed primes in [p,Cp]
contribute O(C/log p) by Chebyshev and the rest at most d/(Cp),
for arbitrary fixed C>1. By saturation,

    (2u−σ(u))/(2u) < ∑_{r≥p, r prime dividing n} 1/r,

so σ(u)/(2u)=1−o(1). Since u is deficient, multiplication by p
shows that the sum of p/r over remaining bases exceeds .79d for
large L. Thus more than .58d bases are in [p,2p). After excluding B
and all but Q there are still more than .48d primes r in Q in
that interval. Each r+1 is even and ≤2p, and R_r divides n/B
which has only prime factors strictly above p. Thus R_r=1, so
v_r=r+1>L^η, contrary to the discarded-factor budget. This
proves the claim.

Now the cyclic translation of [detstar](detstar.md) applies.
For clarity, the divisors of m through any z in [1,m] sum to
at least z/(.8d) by the prefix induction in exchange. For w≤y≤e
and each cyclic start in Q take the longest nonempty proper block
t from there with t≤y. This exists since w≥K² and all bases
are <K. Distinct starts give distinct blocks. When y/t≤m, the
weights tc with c|m, tc≤y contribute at least y/(.8d) per start.
Otherwise t must omit just one prime r since m≥K². Then
tm=n/r>e/2. In either case summing gives at least y in proper
divisors outside BT, since each uses a prime of Q. Adjoin these
unused weights through e in increasing order. Taking left limits
at weights above w shows each fits and extends the interval,
which reaches e. Complementation contradicts weirdness. This
completes the proof since log n≤dL.

## What an exception must concentrate on

The proof gives a further alternative **without any bound on A**.
Keep the assumed large d and the initial factor allocation. Call a
prime heavy if its exponent in n exceeds L^(1−δ). On the first
floor(.05d) rows outside B, after discarding p≤L^η or v_p>L^η,
fewer than .01d rows can simultaneously have a nonheavy base and
a retained factor with a nonheavy prime divisor. Otherwise choose
both marks nonheavy on these rows. Their outdegree is still at most
2(L^(1−δ)+1), and the proof works with .01 in place of .04.
Thus over .03d rows must have a heavy base or a retained factor
supported entirely on heavy primes. In particular at least .015d
bases are heavy, or at least .015d nonheavy bases send their entire
retained factor to heavy primes. In the second case these factors
jointly divide the heavy part of n. This is a necessary concentration
condition, not a contradiction.

## Controls and a failed shortcut

[cyclicunit.py](cyclicunit.py) checks the signed expansion including
powers, simultaneous disjointness, a small bitset interval, and cyclic
block transitions. [Replay output](cyclicunit.log). These are checks
of mechanisms only. The tempting alternative of bounding every new
layer gap by the square of the largest base is false. At 21 extended
by 5 the new weights 5,15,35,105 have a gap of 50 from 55 to 105,
larger than 7². Neither translation above uses such a bound.
