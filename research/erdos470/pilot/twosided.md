# Counting from both sides of a divisor crossing

For sufficiently large X the number of odd n≤X with σ(n)=2n+2 is

    O(√X / (log X)^.10).

This raises .04 in [paritycount](paritycount.md) to .10. There is no
restriction on support, exponents or squarefree part. This still allows
isolated or infinitely many solutions. Each would be odd weird by
complementation at excess two. Ordinary analytic argument for review.

## Setup

Use dyadic intervals X/2<n≤X, L=log X and D=log L. Write n=H times
k distinct linear primes (exponent one), with H the product of the full
powers of exponent at least two. As in paritycount, every proper divisor
is deficient, gcd(n,σ(n))=1, and for any unitary divisor d with
v₂(σ(n/d))≥b≥0, the number of completions is

    ≤ 1+2X/(d² 2^b).                                           (1)

Indeed 2^b σ(d) divides 2n+2 and gcd(2d,2^b σ(d)) divides 2.
Use integer ceilings when b is real.

The range H>L^500 costs O(√X/L) by the large-H estimates in
paritycount and crossmesh. For precision, H≥√X costs a power saving
by crossmesh. For smaller H on scale B>L^500/2 use the traversal there
with threshold √(XB)L^(−2.02). The unit term summed over O(L) bins B
costs O(√X L^(−1.02)). The second term for crossing prime p≤L^200
costs O(√X L^202.02/B) per bin. For larger p the bound there is
O(√X L^(8+2.02+1−20)) per pair of scales, enough even with O(L²)
pairs. Henceforth H in [B,2B) with B≤L^500.

Visit products of H with subsets of the k linear primes in binary
order, smallest prime as low bit. At the first crossing of
W=√(XB)L^(−c), c=.101, denote the two consecutive divisors by

    V=HRw < W ≤ U=HRp,     t=n/V,     u=n/U.

Here w is the product of all linear primes below p, and R consists
of larger linear primes. Then u=tw/p and J=U/V=p/w≤2Hk by
deficiency at Hw and saturation of the k or fewer remaining local
indices. The crossing exists since H<W<n. In a dyadic interval
[Y,2Y) the number of possible V is O(Y/√B), by summing multiples
of powerful H (there are O(√B) in the bin by the square times cube
representation). Summing the unit term in (1) for V<W thus costs
O(√X L^(−c)) per B.

If k≥20D use groups K≤k<2K starting at 20D and doubling. For each
V the number j of its linear primes is known. In (1) use
2^(−b)≤2^(j−K) since t has at least K−j odd prime factors.
The weight 2^j sums to O(Y L/√B) in a Y bin by the divisor bound
in mean on V/H. Summing the second term down to Y≥W/(16BK)
costs O(√X L^(c+1) K 2^(−K)) per group. Charge the unit term only
once per V by using the least group realized for it, bounding all
its completions with k≥20D at that level. Thus this range suffices.

We now have 1.44D≤k<20D, the lower bound following from
n≤(2kH)^(2^k) as in paritycount since 1.44 log 2<1.
All O(D^C) factors below are L^o(1). In particular
W/(80BD)≤V<W, W≤U≤80BDW.

## Large jumps

If p>L^200, use the same quantitative prefix bound as in paritycount
on scale P for p, saving L^(−8) P^.10 in the count of V relative
to Y/√B (that is, multiply by O(L^8 P^(−.10))). Summing the second
term of (1) down to W/(80BD) costs O(√X L^(c+8) D P^(−.10)).
This suffices after summation. One can assign each V to one witnessing
scale as in paritycount. Now p≤L^200.

For J≥L^1.4, the second prefix estimate of [crossmesh](crossmesh.md)
gives O(D^C Y P^(−.15)/√B) possible V. Here is why the losses are
only powers of D. All powers below p are in V, and any prefix just
before a base q satisfies q≤2w₀ ω(n), where w₀ is that prefix.
Also 0<2−I(V)≤2ω(n)/p and ω(n)=O(D). In the binary traversal of
full powers of V up to the first product A≥P^.30, the crossing
base q is below p since the full prefix below p is ≥p/(2ω(n)).
Write A=Rq^a, with previous value Rw₀<P^.30. If q^a≥P^.30
remove that power alone. Its base is O(D P^.30), so the derivative
bound gives O(1) possible bases for each remaining factor and
exponent. Otherwise A≤P^.60. For A≪D√P, spacing of rational indices
of denominator ≤A gives O(D³) choices given V/A, and each reduced
denominator recovers A. For larger A we have a≥3 since
q≤2w₀ ω(n). Guess q≤P^.10 and recover R<P^.30 by spacing.
Removing a factor of size Z saves at least √Z in counting the rest
because its repeated part is ≤Z, as in crossmesh. Thus the last
case saves P^(.25−.10) and the first two save P^.15. The sizes of
the removed factors, their repeated parts and all exponent choices
have only polynomially many bins in D since H≤2L^500 and p≤L^200.
This proves the estimate. The second term of (1) now costs
√X L^(c−.21+o(1)), enough since P≥L^1.4/2. The unit term throughout
is covered by the original V count.

## Sparse complements and a change of side

It remains to consider J<L^1.4 and p≤L^200. If v₂(σ(t))≥.30D,
use (1) on V. Its second term costs at most
√X L^(c−.30 log 2+o(1)), sufficient. Otherwise both t and u
are squarefree, and each satisfies

    ∑_{r|d prime, r>L^200} v₂(r+1) ≤ .30D.                    (2)

This is preserved on replacing t by tw/p, since all inserted
primes are small. On any dyadic scale Z=√X L^O(1), the number
of such d is at most Z L^(−.47+o(1)).

To see this, set z=.36 and use the squarefree multiplicative
weight g with prime values 1 through L^200 and z^v₂(r+1) above.
By the prime number theorem in fixed progressions and partial
summation, ∑_{r≤2Z} g(r)/r ≤ (z/(2−z)+o(1))D over primes.
Indeed the proportions for v₂(r+1)=j are 2^(−j), j≥1. Truncate
at fixed j then let the truncation grow. The small primes cost
O(log D). The sum of g(d) on the dyadic interval is at most

    O(Z/log Z) ∏_{r≤2Z}(1+g(r)/r).

For this multiply by log d, expand over prime divisors and use
∑_{r≤2Z/m} log r ≪ Z/m for each cofactor m. Multiply by z^(−.30D)
for (2). The saving is 1−z/(2−z)+.30 log z>.47.

Additionally discard u with more than .01D prime factors ≤L^200.
On each scale their count is O_A(Z L^(−A)) for any fixed A:
weight each such factor by a sufficiently large fixed constant
and expand over squarefree divisors, costing exp(O_A(log D))
in the mean by Mertens. Even using (1) without a parity saving
on u costs arbitrarily little since all scales differ from √X
by at most a fixed power of L. For the rest ω(u)≤.31D by (2),
so U has at least 1.13D linear primes and 2^v₂(σ(U))≥L^.78.

Bin V,U on scales Y,Y' respectively. There are O(D²) pairs.
Counting by t via (1) with b=0 and (2) costs at most

    L^(−.47+o(1)) (X/Y + Y).

Counting by u via (1) with b=1.13D costs at most

    L^(−.47+o(1)) (X/Y' + Y' L^(−.78)).

If Y>√X, the first bound's Y term can be large. In this case
use (1) on V instead for its second term: it costs
O(X/(Y√B))≤O(√X L^(−c)), since Y<W implies √B>L^c.
Its unit term was already covered. Otherwise the first bound
is O(L^(−.47+o(1)) X/Y). The X/Y' term of the second bound
is harmless since Y'≥W/2. Take the geometric mean of X/Y and
Y' L^(−.78), using Y'/Y≤2L^1.4. After the common saving, the
cost is at most √X L^(−.47+.70−.39+o(1)). This proves the result
after summing the bins and dyadic ranges of n.

## Controls and limitations

twosided.py checks the rate inequalities by rational series bounds,
and tests binary transitions, prime transfers and both congruences
using actual signed excess on small odd inputs. See twosided.log.
No solution is assumed in the tests. The proof uses classical prime
estimates and the earlier large-H argument. It is outside Lean and
the arithmetic controls do not certify the asymptotics.
