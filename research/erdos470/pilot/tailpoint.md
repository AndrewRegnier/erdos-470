# A pointwise reduction even for a nearly perfect starting part

Use [tailcover](tailcover.md) notation, but suppose only Y/B≥1+δ
for some fixed δ>0. Put S=Y−B. In particular τ−1≥log(1+δ)/log B.
For **any** odd weird N=wh as there, either

    I(N)−2 ≤ exp(−3Y),

or there is a product H of full prime powers of h satisfying

    log rad H ≥ (1−o(1))S,
    |I(H)−τ| ≤ B^110/H,     0<I(N)−2 ≤ B^110/H.

There is no size restriction even on w. In particular the relative
excess is at most exp(−(1−o(1))S). This is an ordinary asymptotic
argument, extending [roughglobal](roughglobal.md). Neither alternative
rules out excess two.

## Reduction to a finite set of bands

Let Q be the first power of two ≥ exp(64Y), u the full part of h
with bases below Q. Write F(v)=I(v)+g(v)/v for least undershoot g
of v by its proper divisor sums. By [band summation](../spectrum.md)
starting with wu,

    I(N) ≤ (F(wu)+O(Q^−2)) exp(O(Q^(−1/16))).

Every divisor is nonpseudoperfect by scaling. If wu is deficient,
F(wu)=2 and we are done. Otherwise I(u)>τ.

We will repeatedly use the following fact. Suppose proper a digits
have a central interval [R,T(a)−R], T(a)=σ(a)−a, with R<a
and width T(a)−2R+1 ≥ B(R+1). Then

    F(wa) ≤ 2+R/(wa)

for a|h. Indeed lift across w using gap ≤R+1, then use the band
decrement argument of [roughconstant](roughconstant.md) with old
part w and new part a. Equivalently, scaling the sum of all proper
divisors of w by a leaves a(2w−σ(w))≥a>R to fill. If this exceeds
the lower total σ(w)T(a), wa is deficient. Otherwise it must exceed
the upper interval endpoint to avoid a representation, so the endpoint
gives the claimed bound.

## Starting interval

Form C from all dyadic bands [P,2P) of u with at least P/(log P)^4
distinct bases. Omitted log index is O(1/log³ B), so
I(C)≥τ−O(1/log³ B) and log rad C≥(1−o(1))S by prime saturation
as in tailcover (compare with the primes up to B+(1−η)S).

Let M be the highest such band, start P₀, and v=C/M. Lift its
[proper digits](../rough_pair_digits.md) across v as in roughconstant.
Here R≤P₀⁶, log C≥P₀/(log P₀)³, R=C^o(1). The resulting width
divided by C is at least 1/(3 log⁴ P₀), hence ≫ B^−8.
To append M times the proper divisors of v there are two cases.

* If I(v)−1<1/log² B, I(M)−1≫_δ 1/log B. Thus the actual
  normalized width exceeds 1/B and all omitted weights fit.
* Otherwise the reciprocal prime sum of v is at least 1/(2 log² B).
  Apply the [mesh proof](../reciprocal_mesh.md) with c=1/(2 log² B).
  Its explicit condition B≥max(2,16/c,48/c³) holds eventually, so
  the normalized defect is ≤ B^(−cB/8), below the width. Insert in
  increasing order, each earlier weight increasing length by its value.

This gives the entire proper interval of C. For H initially C,
absorb remaining bands of u in increasing order while

    2P(R+1) ≤ H/log² B.

Indeed T(H)−2R+1≥H/log² B by the lower index bound. Lift across the
band, then append omitted weights at most the new product divided
by B, preserving radius R. If H>Q², no band can fail since R=H^o(1),
so H=u and F(wu)≤2+R/(wu), enough for the first alternative.
Otherwise P₀≤B³ eventually, R≤B¹⁸ and every residual P exceeds
H/B^19. Also T(H)<H+R by nonpseudoperfectness.

## A residual band with many primes

Suppose one residual band t contains d≥P B^100/H bases. We give
details of the modifications to the thin band proof of roughglobal.
Now d>B^81, H≤P² and G=R+1. Take L=ceil(log P), J=ceil(B⁶).
Use floor(d/5) disjoint pairs of difference ≤4P/d. Each difference
times G is below H/log² B. The signed products of degrees through J
therefore join by deleting one pair as predecessor, using the proper
H digits. The binomial coefficient of degree J exceeds 2(2P)^(L+1)
log² B, since its log is ≫B⁶ log B and log P=O(B²). Thus the seed
width exceeds H(2P)^(L+1) with radius A≤P^O(J).

Finish the lower family (all H divisors times proper t divisors)
in increasing scale z as in roughconstant. Small scales already fit.
For z>(2P)^(L+1) with at least d/2 spare bases, deleting L+1 factors
and inserting L distinct spare bases avoiding the deletions gives
more than 2^(L+1)P earlier scales, each ≥z/(2^(L+1)P), since
binom(floor(d/2)−L−1,L) exceeds that count and 2^L<P.
Their H weights alone suffice.

Otherwise at least d/2 bases are full. Deleting them individually
gives length ≥Hdz/(4P)≥Gz. Exchange each for one fixed spare base.
These distinct scales are in (z/2,2z) and proper by factor count.
If two are earlier, their H weights already suffice. Else take
ceil(3 log² B) consecutive scales starting at z, all below 2z and
untouched since z≥P^(d/2)>(2P)^J. Insert proper H digits at each.
The first gain T(H)z exceeds 2Gz and together they gain more than
2Hz, so all pending H weights fit. Resume after this block.

The lower width σ(H)T(t)−2A+1 exceeds tG since T(t)/t≥d/(2P)
and A/t≤P^(O(J)−d). Thus attach t times proper H digits. The full
proper interval of Ht has width exceeding Q(A+1) since t≥P^d.
Lift through the remaining factors of u and append omitted weights
as before. Hence F(wu)≤2+A/(wu)≤2+Q^−2.

## Sparse remainder

If no such band exists, O(B²) bands contribute total log index
O(B^102/H). As I(H)<2+R/H this gives I(u)−I(H)=O(B^102/H).
Together with I(u)>τ and F(wH)≤2+R/(wH) this bounds both sides
of I(H)−τ. Nesting the reciprocal divisor sums gives
F(wu)≤F(wH)+I(wu)−I(wH), so band summation and H≤Q² give the
other claimed inequality. This includes the empty remainder.
