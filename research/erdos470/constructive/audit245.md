# Run 245 — Independent audit of Run 244

**Pass.** The cutoff (1), the obstruction in the random-unit model
and the open interval (4) in [Run 244](run244.md) follow with the
stated scope. Throughout, labels l are **odd primes**, including
in the density statement and the definition of the random events.
The audit is by inspection of the arguments, source and saved
output. I ran no computations or builds.

## Receiving primes and the maximal average

For fixed F take P>|F|. The odd nonzero F makes the squarefree
part of −2F even, with primitive quadratic conductor f divisible
by 8. If v divides Φ_l(p) for a contributing prime p, then v
divides σ(w) and (2√w)² ≡ −2F mod v. A shared prime of σ(w)
and F would divide 2w and is impossible for odd v. Thus the
extra nonzero classes at H_l exclude no candidate. On units
modulo lcm(f,l) reducing to 1 modulo l the component at 8 can
vary independently, so exactly half have sign −1. For T>f each
union consists of φ(f)/2 reduced classes mod fl, and the moduli
for different labels are distinct.

Write V=2^j T⁶. For the maximal Bombieri–Vinogradov theorem
with saving 12, the allowed range contains 2fT already at j=0
for large T and only increases thereafter. From the maximal ψ
form, prime powers cost at most O(T√V log² V) summed over these
moduli before partial summation, within the saving. Passing from
θ to π uses a bounded endpoint multiplier and the integrable
kernel 1/(x log² x) on [2,∞), with harmless lower endpoint terms.
Taking the union therefore costs only a constant depending on F.

For a subinterval of [V,2V] both weights have supremum plus
total variation O(log V/V). Thus the sum over labels of the sum
over j of bounds for either normalized error is

    ≪_F T ∑_{j≥0} (6 log T + j log 2)^(−11) ≪_F T/(log T)^10.

One common majorant works for both weights. The integrals against
dLi give precisely the two half-logarithms in (2) and (3).
This gives the advertised exceptional count even for a cutoff
inside an arbitrary dyad, with a single exceptional set for all Z.

## Discarded labels and uniformity

Let Q=2fT and Y=exp(K_F log² T). For x≥Y choose K_F so that
Q≤exp(c√log x). In the classical progression PNT with a possible
exceptional term, after summing the fixed number of classes and
multiplying by l−1, the ordinary error is
O_F(T x exp(−c'√log x)). The exceptional coefficient is bounded
absolutely since (l−1)φ(f)/(2φ(fl))=1/2. Neither sign is needed.

By Landau–Page there is at most one primitive conductor up to Q
with a real zero above 1−c₀/log Q, for suitable absolute c₀.
The finitely many conductors dividing f alone eventually have
no such zero. Since gcd(fl,fh)=f for distinct labels, the possible
conductor affects at most one label. For every other label put
a=c₀/log Q. Even a pointwise exceptional term, when present,
is O_F(x^(1−a)/log x) after normalization. Partial summation
with log x/x costs at most

    O_F(Y^(−a) + ∫_Y^∞ x^(−1−a) dx) = O_F((1+1/a)Y^(−a)).

The reciprocal weight costs no more. The ordinary error costs
at most O_F(T(1+log Y)² exp(−c'√log Y)), including endpoints,
bounded after increasing K_F. This justifies use of both moments
without assuming a beneficial exceptional sign.

At Y₁=exp(T^(3/4)) the one remaining modulus satisfies
fl≤2f(log x)^(4/3) for x≥Y₁. Siegel–Walfisz with, for example,
log saving 6 absorbs the normalization T and leaves both partial
summation errors bounded. Equivalently Siegel gives a≫_F T^(−1/2)
in the preceding exceptional estimate. This step allows ineffective
constants. All three starting points T⁶,Y,Y₁ lie below X^(1/64)
uniformly for T≤log P and X≥P once P is large.

## Selberg bound and summation

With starting point W chosen from those three, the zero classes
and (3) give first moment ≤(3/2)log Z+O_F(1), below
(log H)/2=4 log Z. The inverse product is at least a constant
times log Z times exp of the left side of (2) with start W.
The [Run 240](run240.md) truncation and CRT remainder therefore
give, on dividing by X and allowing log I(p^e)≤1/(p−1), a cost

    ≪_F √log W / (log X)^(3/2) + X^(−1/4).

Indeed the untruncated distribution has expected log d equal to
the first moment, and the remainder is bounded by a constant
times ∑_{d,e≤H} d²e² ≪ H⁶. Summing X=P·2^j costs
O_F(√(log W/log P)). Multiply by O(T/log T) good labels,
O_F(T/log⁶ T) discarded ordinary labels and at most one exceptional
label respectively. The last two block terms are dominated by
T/√log T after removing the common denominator √log P. Dyadic
summation through L and the fixed-list bound for bounded T give
(1). Multiplicity in the union can only increase this upper bound.
The reciprocal-mass error sums to O(1/P). The little-oh conclusion
follows by monotonicity of L/√log L and comparison with any fixed
positive multiple of √(log P log log P).

## Random units

At each v the order-l elements occupy fraction (l−1)/(v−1)
when selected. Distinct orders are disjoint, so the local joint
survival probability is at most the product. CRT multiplies
these inequalities over primes.

Below T⁶ each v=kl+1 has k even and 2≤k≤T⁵. In the two-form
sieve a prime s dividing k removes just 0, otherwise it removes
0 and −1/k. In particular 2 removes just one class. Relative to
the squared inverse Mertens product the local ratio is 1−1/s
at s dividing k and at least one elsewhere. Thus the total ratio
is ≥φ(k)/k, uniformly even for k>T. The first moment is at most
2 log Z'+O(1), sufficient for truncation, and T^(3/4) is absorbed
by T/log² T. Weighting the pair bound by 1/k and using the
convergent product ∏_s(1+1/(s(s−1))) gives total O(T/log T).
The negative logarithm of survival costs at most twice the
fraction since it is ≤1/2. Markov and the prime number theorem
leave ≫T/log T good labels with bounded initial loss.

Above T⁶ the replacement of v−1 by v and the quadratic terms
cost O(T²∑_{n>T⁶} n^(−2)) together. Hence (2) yields the stated
two-sided probability on that subset and a mean at least a
constant times T/√(log T log P). In the stated range this tends
to infinity, so the probability of no survivors is at most the
reciprocal mean by the covariance bound. This conclusion concerns
the uniform CRT distribution only.

## Two squared primes

Write A₀=S(1+q+r)+q²+qr+r². Every proper divisor belongs to a
unique q^a r^b layer by freshness. Below Pq² a degree-two layer
can use only its unit digit, since every other w-divisor is ≥P.
Degree at least three costs ≥q³>Pq². Taking all the lower layers
and the three units attains A₀, while Pq² itself is a proper
divisor. Thus when ordered these endpoints bound a genuine gap.
A representation of positive E by proper divisors is equivalent
by complementation to one of N, proving the weirdness implication.

Dividing A₀<Pq² by q² gives the first displayed restriction in
Run 244. Saturation gives D(q−1)<2S since r≥q+2. Thus
P>D−D/q+3 and P>t², giving D<P since D<q at the terminal
prefix. In [Run 243](run243.md) equation (2) the multiplier of E
is positive, and its product with Pq² is P(q−1)(r−1)/r²<P/t.
Substitution of A₀ and dropping the negative correction only in
the upper estimate give exactly the two strict δ bounds. The
lower bound is positive and δ is odd since D,q,r are odd.

The [probe](probe244.cpp) checks the lower endpoint, E<zq² and
both deletion bounds. The cap test with d>0 ensures r is in
the prime table. The [log](probe244.log) records six formal rows.
The filled proper sums still have no digit strictly between 1
and P, so the same gap persists. The prescribed S and the scale
restriction prevent an inference of actual examples.

Finally [Abundant244](Abundant244.lean) uses the two half-margin
inequalities to give S(q⁵+r⁴)<q⁴r³. Integer saturation supplies
at least q⁴r³ after scaling, proving strict abundance by the
geometric identity. At the terminal prefix 2Sq<8Bq² and
2Sr<32B²q³ suffice. If both even powers exceed two the abundant
divisor is proper by its r-exponent, contradicting primitivity.
