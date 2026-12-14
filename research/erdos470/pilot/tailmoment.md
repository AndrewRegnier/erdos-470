# A tradeoff at every cut in a least odd weird number

Write I(n)=σ(n)/n. Split an odd abundant n=UV at any threshold P,
putting the full powers of primes below P in U and the rest in V.
Assume V>1 and U deficient. These conditions apply at every cut up
to the largest prime of a **least odd weird number**. Indeed a
perfect or pseudoperfect divisor would make n pseudoperfect by
scaling, and a proper abundant divisor would therefore be weird.

Put k=ω(U), s=ω(σ(V)), L=log P, u=L/log(2s). Among p^a exactly
dividing V, let H be the product of those powers for which the
least prime ℓ dividing a+1 satisfies ℓ≥128s². Empty products are 1.
Uniformly as u tends to infinity,

    log I(V) ≪ √(s log H / L) / P + exp(−c min(L, u log u))              (1)

for an absolute c>0. In particular if log H≤P^(2−ε) for fixed
0<ε≤1 then

    4^k log(2k+2) ≫_ε min(L, u log u).                           (2)

The prefix can vary in all its primes and exponents. For example,
if log(2s)≤L^β for fixed 0<β<1, then

    k ≥ ((1−β)/log 4 − o(1)) log log P.

One may take P=(log n)^A for any fixed A>1/2, in which case the
height condition is automatic. In that application V>1 still
matters. For bounded exponents H=1 once 128s² exceeds all lengths.
The bound addresses small support of the **tail's** divisor sum.
There is no assumption on ω(σ(U)), on the excess, or on how many
exponents equal one. It does not handle arbitrary support or prove
nonexistence. Ordinary proof for review.

## Group large components before taking moments

Use [the root and weight estimates](supportpower.md). In a bin
[Y,2Y) starting at Y=P and doubling, each base p has
G=1+p+⋯+p^(ℓ−1) supported on S, the s primes of σ(V).
Long lengths give at most √(2s log H / log Y) bases by the packing
argument there. Summing their reciprocals gives the first term
of (1). For short ℓ<128s² put B=(2s)^32. A component means the
entire nontrivial power r^v exactly dividing G at one r in S.

A component above Y^(1/8) costs O(s^5 Y^(7/8)) bases per bin
summed over short lengths, by taking the first power exceeding
that threshold and counting its at most ℓ−1 root classes.
Otherwise, if the product of components above B is at least
Y^(1/8), multiply them until first reaching that threshold.
The resulting d lies in [Y^(1/8),Y^(1/4)] and every selected
prime power exceeds B. For each d the possible integers in the
bin number at most 2Y(ℓ−1)^ω(d)/d by CRT. Summing over choices
and using 1/d ≤ Y^(−1/16)/√d gives at most

    2Y^(15/16) ∏_{r∈S} (1 + (ℓ−1) ∑_{j≥1,r^j>B} r^(−j/2))
    ≤ 2Y^(15/16) exp(4sℓ/√B).

The inner sum is geometric even for r=2. The exponential factor
is uniformly bounded. After summing lengths and bins, these two
exceptions cost O(s^5 P^(−1/8) + s² P^(−1/16)) in reciprocal mass,
hence O(P^(−1/32)) when u tends to infinity. Keep this power
error separately for now.

## Growing moment

In every remaining case put W_r=∑ log r over j≥1 with r^j≤B
and r^j dividing G. Then W=∑ W_r ≥ (7/8)(ℓ−1) log Y, since
even deleting the large components entirely loses at most
(log Y)/8. Each W_r≤log B. Set h=floor(L/(2 log B))=floor(u/64).
Eventually h≥2. In an ordered choice of h distinct primes,
after any partial choice the remaining weight is at least
W−h log B ≥ (3/8)(ℓ−1)log Y. Consequently the sum over ordered
distinct h-tuples of the products of their weights is at least
((3/8)(ℓ−1)log Y)^h.

Expand and upper bound by summing over all prime bases in the bin.
Each tuple of powers has product ≤B^h≤√Y and specifies at most
(ℓ−1)^h unit classes. Brun–Titchmarsh as in the linked note
bounds the count of remaining bases at this ℓ by

    8Y/log Y · (8 A_ℓ/(3 log Y))^h,
    A_ℓ ≤ 400 (log(2s)+log²(2ℓ))/ℓ.

The sequence (1+log²(2ℓ))/ℓ is square summable, so its h-norm
is bounded by its 2-norm. Thus summing lengths and then bins costs
at most O((C log(2s)/L)^h) in reciprocals, with C absolute:
the sum of (L+j log 2)^(−h−1) over j≥0 is at most
L^(−h−1)+L^(−h)/(h log 2). This proves the exponential term.

## The power error and the prefix

Since log I(V)≤2∑_{p|V}1/p, retaining the power error by taking
c≤1/32 proves (1). Under the height condition the first term is
O(P^(−ε/4)) eventually since log s=o(L).

For k≥1 the [square gap](normsupport.md) extends to deficient odd U:

    2−I(U) ≥ 1 / (2 (64k)^(4^k−1)).

Insert p/(p−1) at p and 1−1/p^(a+1) at p^(a+1) in increasing
threshold order for each full power p^a of U. If there is an
uncompleted pair, its largest such prime divides the numerator
and no denominator after combining all completed pairs into
σ(q^b)/q^b. It is odd, so the intermediate value cannot be 2.
Otherwise the value is the index of a divisor of U, hence below 2.
This uses the [saturation argument](../uniform_smooth_sigma.md).

At reduced denominator D, the gap is thus at least 1/D. If the
next threshold T exceeds 64kD, the remaining absolute log changes
sum to at most 4k/T, so the absolute change from this stage to
the final index is at most I(U)(exp(4k/T)−1)<1/(2D). Stop here.
Otherwise the next denominator is at most DT≤64kD². Iterating
at most 2k times from 1 proves the gap, also when all events finish.
For k=0 the gap is 1. Finally log I(V)>log(2/I(U))≥(2−I(U))/2.
Comparison with (1) proves (2).

## When a fixed amount of abundance is missing

For τ=2/I(U)≥1+δ with δ>0 fixed, and fixed 0<ε≤δ,
log H≤P^(2τ−ε) forces s>P^(c_ε) for some c_ε>0, even with
variable U. Indeed, otherwise cut again at Y=P^(τ−ε/4).
Mertens bounds the index contributed below Y in V by
τ−ε/4+o(1) uniformly, so the log index above Y must exceed ε/9
eventually. The long term there tends to zero for c_ε<ε/4.
The short term can be made smaller than ε/10 by choosing c_ε
small enough. Here keep the original S, s and H in the estimates:
the proof of (1) gives the displayed upper bound whenever u exceeds
a sufficiently large absolute constant, with absolute implied constant.
For example with U supported on 3 and 5 we have τ≥16/15 regardless
of exponents. This argument gives no fixed power when τ tends to 1.

[Exact finite checks](tailmoment.py) · [Output](tailmoment.log).
The controls test combinatorial steps and small instances, without
testing the asymptotic starting threshold or certifying the proof in Lean.
