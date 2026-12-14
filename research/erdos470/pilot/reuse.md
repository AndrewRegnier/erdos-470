# A size bound without an exponent restriction

Let n be odd and weird with all proper divisors deficient. This includes
the least odd weird number if one exists. With e=σ(n)−2n, put
K=n/gcd(n,e), L=ceil(log₂ K). Then as L tends to infinity

    log₂ n = O(L² / log log L).

Equivalently log K ≫ √(log n · log log log n) for large n.
This improves the order in [exchange](exchange.md) without assuming
anything about the largest exponent. [cyclicunit](cyclicunit.md)
still gives a stronger estimate for moderate exponents. The argument
does not exclude small excess (at excess two, K=n), or bound the
size of an arbitrary nonprimitive multiple. This is an ordinary proof
for review, without Lean verification.

All logarithms below are base two. Write D=log L, J=log D, H=D^(1/10),
and d=ω(n). By [prefixrank](prefixrank.md) and prime deletion,
d<4096L, each exact power p^a<K, and n/K≤e<n. Suppose along a
sequence with L tending to infinity that

    log n ≥ 10⁶ L²/J.

In particular d≥10⁶ L/J. We use the first prefix B≥K² of full
powers in increasing prime order. As in cyclicunit, B<K³ and
ω(B)<.01d by the factorial bound. For every base outside B allocate

    S_p=1+p+⋯+p^a=v_p R_p,   ∏ R_p | n/B,   ∑ log v_p ≤4L+2.

Indeed the positive excess valuations of ∏ S_p over n/B are
bounded by those of B σ(n)/gcd(n,e). Here v_p is the factor deleted.

## Rows with large powers

For r^b exactly dividing n write ν_r for the r-adic valuation.
Define cost C_p=∑_{r^b∥n} ν_r(R_p)/b. Then ∑ C_p≤d. Retain rows
with

    log(p^a)≥L^.8,   p>L^.5,   v_p≤H,   C_p≤D²,
    R_p having a prime factor > L^.5.

There are at least L/J such rows. Indeed the prefix costs <3L bits
and powers below the cutoff cost at most 4096 L^1.8 bits. The next
three failed tests remove at most √L, (4L+2)/(.1J) and d/D² rows,
each costing <L bits. The product of retained factors supported on
primes ≤√L has log at most L^1.5 by joint divisibility. Each such
row passing the other tests contributes at least L^.8−log H,
so only O(L^.7) further rows are lost.

## How the intervals will be used

We construct at least 2d disjoint signed sums equal to one using
divisors of a common T dividing n/B. Each unsigned weight occurs
only once in the whole construction. We use at most L/D⁵ rows.
Every term will divide the formal product ∏ p^a R_p over these
rows and also n/B. Take T to be the least common multiple of the
weights. Then

    log T ≤ 3L²/D⁵,   ∑_{r^b∥n} ν_r(T)/b ≤ (1+D²)L/D⁵ = o(d).

The formal product itself need not divide n/B. The two bounds follow
by adding the log sizes and costs, including one for each source base.

Choosing the positive or absolute negative terms of each signed sum
gives an interval of width at least 2d. Repeat at every divisor of B
as in cyclicunit, obtaining width ≥K² in the subset sums of divisors
of BT. The upper endpoint is at most σ(BT)<2BT<n/K≤e by the size
assumption and deficiency. To make the translation argument explicit,
at most o(d) bases outside B have ν_r(T)≥b/2. If at least .01d
outside bases have b≥2, after these deletions there remain more than
enough pairs for the pair translation of prefixrank. Indeed
ν_r(T)<b/2 implies ν_r(T)+1<b for integer b≥2, and the starting
products are below K². Otherwise there are >.9d outside bases of
exponent one not dividing T. The cyclic translation of cyclicunit
applies to their product. Its prefix estimate used only ω(B)<.01d,
more than .9d usable singleton bases, and the fact that fewer than
.001d rows have discarded factor exceeding H. The latter follows
from (4L+2)/(.1J)<.001d. At a putative failure p>.8d>H, the same
argument forces more than .48d discarded factors ≥p. Neither
translation needs an order by full power once the cost is controlled.
They give the contradiction that e is represented.

## Reusable identities

Choose a common v=v_p on at least L/(JH) retained rows. At each
mark p and one prime r>L^.5 of R_p. From each row draw arrows
to others containing either mark as a base or in their R. Each
mark occurs at most once as a base and in at most 2L/D factors.
Thus every induced graph has average undirected degree O(L/D).
Greedy selection gives ≫D/(JH) independent rows. Take

    h=ceil(12 J)

blocks of v independent rows each, all mutually independent, possible
since hv=O(JH). Each block gives one signed identity by the cyclic
telescoping formula of cyclicunit. For clarity, writing X_i=S_i−1,
sum over the v rotations of its ordered rows the expression

    R₁ − X₁R₂ + X₁X₂R₃ − ⋯ + (−1)^(v−1) X₁⋯X_{v−1}R_v,

with indices in rotated order. Add (−1)^v ∏ X_i once. This equals
one because multiplying each rotated expression by v replaces R_i
by 1+X_i and telescopes. Expand X_i into individual powers.

In products of any subset of these h identities, including the empty
product, the marks alone decode the unsigned term. The selected base
valuations determine the individual power choices. The private prime
marks detect the R choices. Within each active block the next R and
number of preceding powers determine the rotation, or all powers
were chosen in the final product. No term of an active block lacks
a mark.

Remove those rows and any others whose base or R contains a chosen
mark, or whose base divides a chosen R. This loses O(hv L/D) rows
among bases >√L, using log R≤L+1 for the last test. Hence at least
L/(2JH) rows in the common class remain.

We seek ceil(2d/2^h) further signed identities with pairwise disjoint
unsigned terms, each built from remaining rows. Multiply each one
separately by each subset of the h identities. This gives ≥2d disjoint
identities. Indeed the marks first recover the entire upper term,
then division recovers the lower term uniquely. No two lower identities
are ever multiplied together. For divisibility it suffices within
each lower identity that no base used there divide any retained
factor used there. Across the two levels this was ensured by deletion.
All retained factors divide n/B jointly, and the additional base
powers use separate valuations. The desired number of lower identities
is O(1+L/D^12).

## Shortening a geometric sum

For each remaining row choose a prime ℓ dividing a+1. If v>1 fix
a prime t dividing v and choose ℓ≤H as follows. Since t divides
S_p, either p≡1 mod t and t divides a+1, or the order of p modulo
t divides both a+1 and t−1 and exceeds one. In the latter case use
any prime divisor of that order. If v=1 any prime ℓ dividing a+1
will do. Put

    F_p=1+p+⋯+p^(ℓ−1),   w_p=gcd(F_p,v),   Z_p=F_p/w_p.

Then F_p divides S_p and Z_p divides R_p. Also Z_p>1 since p>√L.
Use whichever of the following three cases contains at least a third
of the remaining rows.

**Short lengths, ℓ≤H.** Keep common ℓ,w=w_p and a common dyadic
range [u,2u) for log p. There are O(H²D) choices, leaving
≫ L/(J H³ D) rows. Draw arrows from each row to bases dividing
its Z. There are at most 2ℓ such bases since log F_p≤ℓ log p.
Greedy selection gives ≫ L/(J H⁴ D) rows with no such incidence.
Partition them into blocks of w, discarding a remainder. This
supplies ≫ L/(J H⁵ D) identities, enough. Use the cyclic formula
with F_p,w,Z_p and powers only through ℓ−1. No private prime is
needed here. After reading the chosen powers by their base valuations,
the remaining factor is either 1 or a single Z_p. These Z_p are
distinct by strict increase at fixed ℓ,w. Thus the terms identify
the block and the rotation, including when the power list is empty.

**Long lengths with a small factor.** Here ℓ>H, so v=1. Suppose F_p
has a prime factor r with log r≤D³. For a given value F choose one
such r. Any possible prime length is either r or divides r−1 by
multiplicative order. There are at most 1+D³ choices and each
length determines at most one base. Retain one row for each distinct
F, giving ≫ L/(J H D³) rows. From each row draw an arrow to another
if its F is a power of that other's base. Outdegree is at most one.
Greedy selection keeps at least a third. Use the individual identities
F_p−p−⋯−p^(ℓ−1)=1. Across identities, distinct bases, distinct F
and the absence of arrows give disjointness. This again suffices.

**Long lengths with only large factors.** Here v=1 and all prime
factors of F_p have log greater than D³. In this case abandon the
upper blocks and use only this class. Mark p and any prime of F_p.
In the same arrow construction with F in place of R, each mark
occurs in at most L/D³ factors, since smaller bases occur in none.
Thus we can select ≫ D³/(J H) independent rows, more than
ceil(log(2d+1)). Multiply the individual identities for all nonempty
subsets of that many rows, using private marks as before.

In all cases the number of rows actually used is at most
hv + H ceil(2d/2^h) + ceil(log(2d+1)) < L/D⁵ for large L. This
finishes the construction.

## Checks

[reuse.py](reuse.py) checks products with shared factors between
lower rows, a bitset interval, and the short-sum order test. Run
python3 -B reuse.py with assertions enabled. [Output](reuse.log).
These finite controls do not verify the asymptotic proof.
