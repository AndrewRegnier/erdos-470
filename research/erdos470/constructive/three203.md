# Exact ties on three prime bases

Let X>1 be odd deficient with H_X(t)≤2 at every divisor, where
T_X(t)=∑_{e|X,e≤t}1/e and H_X(t)=T_X(t)+1/t. Suppose H_X(z)=2,
z=p^a q^b r^c with p<q<r primes, and X is the lcm of its divisors
through z. For a larger input one can take this lcm, preserving
the tie and the hypotheses by monotonicity. The following conclusions
concern the reduced X. Write I(n)=σ(n)/n, D(n)=2n−σ(n).

* X=Vz with 10¹²<V<p, V>p/3 and D(X)=D(V)=d in {2,3,4,5}.
  At d=4,5 one even has V>10¹⁶.
* **No squarefree z works.** Unless d=2, z must be a square.
  At d=2 there is an earlier nontrivial equality, so a first
  nontrivial tie here requires square z and X>10⁸⁴.
* **No fresh odd prime power A^j makes XA^j deficient with a strict gap**,
  even away from the particular cutoff Az.

The proof uses the [cutoff searches](run203.md), [two-prime
exclusion](rank200.md) and [prior core sieves](run202.md). It
leaves the existence of nonsquarefree ties open.

## Reducing the small primes

The step at a divisor u is u minus the sum of all smaller divisors.
Its value on n is n(H_n(n/u)−I(n)). Hence on every divisor n>1
of X all steps are ≤D(n), and the least prime gives D(n)≥2.
In particular X>z. Put v=X/z, δ=2−I(v), v′ the p-free part of v,
and V the lcm of divisors of v′ through p. The mass above z in
units of 1/z is strictly less than one. Reducing e/z to t/s gives

    ∑_{t|v} ∑_{s|z, s<t, gcd(s,t)=1} s/t < 1.

The terms s=1 consume I(v)−1. A fraction with s∤t before reduction
still counts against the remaining δ. In particular

    ∑_{t|v′, t>p} p/t < δ,
    I(v′) > f = (2−1/(pq(q+2)))(1−1/p)(1−1/q)(1−1/(q+2)),
    I(V) ≥ T_{v′}(p) > f−(2−f)/p > 2−6/p.

The second inequality uses I(X)>2−1/z and saturation of the three
bases. For the last one use q≥p+2 and the product lower bound
1−3/p+6/(p(p+4)). For p≥5 the surplus 12/(p(p+4)) exceeds
6/p²+1/p³, which suffices, and p=3 is immediate from f.
Thus δ<6/p. No V-divisor lies in (p,p²/6], and at most five
lie in (p,p²).

For p≤151 [triple203.py](triple203.py) enumerates possible V by
choosing powers below p at primes below p, retaining only deficient
prefixes and enforcing those two restrictions. It tests the step
bound on V, then increases q until the increasing lower bound reaches
T_V(p). The tail on V must cost less than 2−max(I(V),f). Only
[13 triples](triple203.log) remain, all with p=3 or 5.

For each p,q write X=p^i q^j r^l W with W coprime to pqr.
[tower203.py](tower203.py) treats r≤200 individually and r>200
by dropping it from both lists and allowing index up to 201/200.
For each retained prime t clip both its exponents in z and X at
the last power ≤max(M,t²). Let Z and Y be the clipped z and
clipped p,q,r part of X. Then Z|z and Y/Z|v. Let lo,hi bound
the true three-prime index by the clipped index and saturation
at any cap. If z is known exactly and ≤55000 use the cutoff
search. Otherwise

    I(W) > (2−1/max(Z,55000))/hi.

Generate W-divisor lists through L by increasing prime powers,
including all possibilities for each retained prime. For the
current list let S be its reciprocal sum, and B the charge above
on t=u e for listed u, e|Y/Z, s|Z. Reject B≥1 or lo S≥2.
If all unlisted divisors of W are ≥x, each costs at least
C(x)/u with C(x)=∑_{s|Z,s<x}s, using e=1. These charges are
disjoint by coprimality. Hence

    I(W) < S+(1−B)/C(x).

Use x=L+1 for a completed list and x the next proposed prime
for all its extensions and larger choices. Already omitted powers
exceed L. This proves the pruning rules. All [529 cases](tower203.log)
close with (M,L)=(500,200) or (100000,3000).
[Replay](replay203.py) changes M and L and computes B directly
from all d|Y with du>Z by summing Z/(du), equivalent by reduction.
Its [log](replay203.log) covers the same cases. No cap bounds
the actual exponents.

## Large primes and separation

Let p>151. If V>p its first divisor above p exceeds p²/6, so
all prime factors of that divisor exceed p/6. Pairing one with
any divisor in (6,p/6] is impossible. The small-prime part of V
is at most 6 since the first product above 6 on 3,5 is ≤25.
At most three primes above p/6 occur, since six distinct pairs
would consume more than 6/p. Hence
I(V)≤(4/3)(p/(p−6))³<2−6/p. This contradiction gives
p/3<V≤p−2 and 2≤D(V)≤5. No prime below p occurs to a higher
power in X than in V. Its first missing power would exceed p²/6,
requiring a prime above p/6 in V with cofactor below 6, again
contradicting the index bound.

If D(V)=2, the first prime must be 3 and the next digit at most
6, so 5|V. Since 3∤σ(V), the 5-exponent is even. For D(V)=3,
V must be a square. [smallcore203.cpp](smallcore203.cpp) checks
all odd multiples of 75 through 10¹² by segmented division of
the odd multiplier, stripping 3,5 first and rejecting local sums
divisible by either prime at D=2. The sieve reaches the square
root of the largest multiplier in each segment, leaving at most
one prime. Odd squares are checked separately by factoring their
roots. [Neither search found a hit](smallcore203.log). The
[prior two sieves](run202.md) for D=4,5 leave only 5 and 9
through 10¹⁶, already too small. Thus p>V>10¹² below.

For t|v coprime to V no s|z lies strictly between t and Vt.
Consecutive divisors i<j of V have j/i<p/6 by
j≤i(i+1)/2+5 for i≤6 and j≤V otherwise. Taking the first
x|V above s/t would give tx/s<p/6, impossible by the charge
since s∤tx. Call this the forbidden interval.

Write X=V p^i q^j r^l U with U coprime to Vpqr. Taking s=p
against all xy with x|V, 1<y|U gives

    I(U)−1 < δ/(p I(V)),        δ < 2/p+5/q.

The second bound follows by saturation. After saturating p alone,

    I(V)p/(p−1) ≤ 2−2(p−V)/(V(p−1)) ≤ 2−4/p².

If q>10p² then I(U)−1<1.01/p² and q,r together multiply by
at most (1+1/(10p²−1))², insufficient for I(X)>2−1/z.
Thus q≤10p². For q>p²/10 we also have δ<2.01/p,
I(V)>2−2.02/p by the tail estimate, hence V>.99p and D(V)=2.

Put H=p^a q^b. Its successive divisor ratios are ≤10p by
the p-power lists scaled by q powers. A prime t|U lies below z
by the lcm assumption. Between neighboring divisors h<t<j of z,
we need t/h>p/6 and j/t≥V by the charge and forbidden interval.
The same applies to H if t<H, impossible since p²/18>10p.
Thus t>H, and the H-lists scaled by r powers require r/H>p²/18.
In particular r∤v by the full-power cap. Using s=H now gives
I(U)−1<δ/(H I(V))<4/p³.

If U>1 and q≤p²/10 then q∤v by p/q and p∤v by the forbidden
interval at q. For larger q the saturated p bound gives q<0.6p².
Indeed r>p²H/18 and U increase the index by a factor below
1+5/p³, and (2−4/p²)(1+5/p³)(1+1/(0.6p²−1))<2−1/p³.
Thus p∤v since q<Vp, and q∤v since otherwise pI(V)/q<δ
by charging qx for x|V. Hence v=VU. Taking all s|H against
xy for x|V and 1<y|U gives σ(VH)(I(U)−1)<Vδ≤D(V).
The step at V in VH gives D(VH)≥D(V). Conversely

    D(VH) < V/r^c + σ(VH)(I(U)−1) + 2VH/(r−1) < D(V)+1.

Equality D(VH)=D(V) would give H_VH(H)=2 by that same step,
contrary to the two-prime exclusion. Thus U=1.

If p|v then q,r>Vp. Saturation bounds I(X) by
(2−4/(V(p−1)))(1+1/(Vp))²<2−3/(Vp²), impossible.
If q|v then p/q<δ and r>Vq. Thus q>p²/6 and the same
0.6p² argument applies (1/(r−1)<5/p³ since V>.99p and
q>p/δ>p²/2.01). Again pI(V)/q<δ is impossible.
If r|v then r≤H by the full-power cap, contradicting
the H-list ratio as for t|U. This proves v=V.

## Consequences for parity and extensions

The step at V is D(V) and equals D(X) by the tie. If d=3,5
then V,X are squares. If d=4 both divisor sums have 2-adic
valuation one, so σ(z) is odd and z square. For d=2 we have
H_X(V/3)=H_V(V/3)=2 by the step at 3 in V. Also
(V−1)(σ(z)−z)=z−1 gives σ(z)≡1 mod 3. For squarefree z
the three factors of σ(z) are each 0 or 2 mod 3, impossible.
For a first tie, X=Vz>V⁷ follows from z square.

## A general obstruction to adding a prime power

In fact let X>1 be **any** odd deficient integer without strict
gaps, with d=D(X)≤6. No hypothesis on ties is needed. Suppose
A is a fresh odd prime and XA^j deficient, j≥1. Let G be the
largest spacing between attainable sums of distinct divisors.
Here G(X)=d by the step formula and the digit argument in
[the two-prime proof](rank200.md). Append blocks A^i times
the divisors of X in increasing i and sorted within each block.
The maximum spacing after appending a digit b is at most the
larger of the previous spacing and b minus the previous total.
This holds even when the overall order is unsorted. Thus

    G(XA^j) ≤ max_{0≤i≤j} (A^i d−σ(X)∑_{l<i}A^l)
            = max_{0≤i≤j} D(XA^i).

Consecutive differences are A^i(Ad−2X), as in the
[prime-power bound](unbounded195.md). If a strict gap occurs
then Ad<2X, while deficiency gives (A+1)d>2X. Thus
A=⌊2X/d⌋ with 2X/d nonintegral. Oddness gives d≥2.

* For d=2 this is impossible. For d=3 the least prime is 3,
  again giving integrality.
* For d=4, ν₂(σ(X))=1 forces exactly one prime to odd exponent,
  and that prime must be 1 mod 4 by pairing consecutive powers.
  Thus X≡1 mod 4 and the floor is even.
* For d=5, if 5∤X the least prime is 3. X is square so 2X mod 5
  is 2 or 3. The first gives an even floor and the second gives
  (2X−3)/5 divisible by 3, impossible for a fresh prime.
* For d=6, if 3∤X then 3∤σ(X). Every prime 2 mod 3 therefore
  occurs to even exponent, so X≡1 mod 3 and the floor is even.

This also excludes every primitive abundant completion XA^j
with j≥2, since XA would be deficient but the saturated index
I(X)A/(A−1) would exceed two, forcing the same open interval.
The argument relies on oddness. For even bases the 2-adic
classification changes and the least-prime step is only one.
For example X=10 and A=7 in 70 have XA already abundant.
The larger even control 6071999710 contains 70.

A larger C whose lcm through z is X can have extra factors.
It has not been shown that every AC is excluded, or that a
linear abundant AX must be pseudoperfect.
