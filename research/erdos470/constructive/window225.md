# Run 225 — What radius survives a change of prefix

Use the [Run 224](run224.md) low-rank hypotheses for a minimal
abundant full-power subproduct N with exponents in {2,4} or
uniformly 6. Let P be its least prime, n≤P^(2+c), c≤0.01, and
E=σ(N)−2N. Put R(X)=σ(X)−X, D(X)=2X−σ(X), I(X)=σ(X)/X.
A radius C on X means every integer in [C,R(X)−C] is a sum of
distinct proper X-divisors. We use the original failed prefix m,
its radius B≤P^1.05 and D=D(m)>P^1.09/8. All statements below
refer to the selected input.

## Restrict the exchange to a single batch

There is a problem with the unrestricted composite exchange in
Run 224. When b′>s², the proposed earlier scale zs/b′ can be
smaller than z/s. For example at z=11·137, s=7, the proposed
scale 77 is less than z/7. Here b′ is the larger of the two
selected prime factors. The same issue arises at zs/(ab′) when
ab′>s² if the other branch is used without checking order.
For a≤b′≤s one has ab′≤s², so that latter branch is safe.
The relative bound can be obtained without the unrestricted step.

Take just the primes S≤4mk/D of the tail and their full powers W.
As in Run 224, A=∑_{s∈S}1/s>D/(4m), |S|≫D/B and max S<p²,
where p is the least tail prime. Set H=R(m)−2B. The unscaled and
p-scaled central start for p≤H has radius L=(1+p)B. For p>H the
pooled start has L≪k²m². In both cases the diameter is ≥m/2
times the sum of inserted scales. The remaining prime scales of
W fit with unchanged L, since B max S=o(mp).

For any composite z dividing **W**, choose two prime factors
a≤b′ with multiplicity. For s∈S use z/s if s|z, otherwise zs/b′
if s<b′, and zs/(ab′) in the remaining case. They are distinct
earlier W-divisors. Here b′≤max S<p²≤s², so the middle branch is
valid. In the final branch ab′≤s² and ab′≥p²>s. Therefore the
earlier mass ≥zA pays a width ≥Dz/8>Bz as D/B tends to infinity.
Each proper m-block can be inserted with fixed L, using the gap
bound B for its proper sums. This proves coverage of

    [L,R(m)σ(W)−L].

To obtain the full proper window on M=mW, add the missing tops
mw for all w|W with w<W. They are distinct unused proper digits
and at most M/p. The available diameter is already ≥M/2, so
each fits. The upper endpoint becomes R(M)−L. In particular

    L≪k²m²,   L/M ≤ m^(−Ω(D/B)),   L=M^o(1).

The last estimate uses |S|→∞ and p≫m/B. One cannot infer that
L is small compared with D(M) from these bounds alone. In fact
if the first tail prime p exceeds σ(m)+1, the value p−1 is
missing on M because only m-divisors are available below p.
Every possible M-radius must then be at least p, since M≫p.
This is a conditional obstruction to retaining the old B.

## Central propagation preserves a relative bound

Suppose X is a full prefix at or after M with radius C=o(X).
All such prefixes have R(X)∼X by monotonicity of the index,
deficiency of proper full prefixes and I(N)<2+2/(Q−1), with
Q the largest prime. If the next tail prime t satisfies
t≤R(X)−2C, take all proper X-divisor blocks at scales
1,t,…,t^a. Their central windows overlap under successive
addition since at scale t^j the existing diameter is at least
(R(X)−2C)t^(j−1). Add all missing tops Xt^i, 0≤i<a.
They are at most Xt^a/t, well below the diameter. This gives

    C_new=Cσ(t^a),    C_new/(Xt^a)=(C/X) I(t^a).

Cumulative multiplication of these ratios costs at most
I(N)/I(M)=1+o(1). If Q≤M/(2B), every subsequent prime passes
this test. Thus weirdness implies E/N≤(1+o(1))L/M, because N
itself is larger than the final radius. Otherwise deletion of
the full power at Q gives E/N<2/(Q−1)≪B/M. In either case

    E/N ≤ m^(−Ω(D/B)).

This proof does not imply E<L at completion. The central steps
increase the lower endpoint. For instance at a single prime step
one can retain C if tC≤R(X)−2C+1 by the spacing method, but the
central test alone gives only C(1+t) for exponent one.

## Iterating a normalized window

At a later full prefix X with radius C=o(X), take a new batch
whenever its next prime t>X/(2B), using the **original** B only
for this decision. Let j be the remaining prime count. Then

    D(X)<2jX/t<4jB,   D(X)>P^1.09/8.

The second inequality follows from the same [degree argument](higher223.md)
since X is near index two with the same exponent set, rank cap and
least prime. The next batch of primes through 4Xj/D(X) contains
≫D(X)/B primes, all less than t². Let Y denote their full product
with multiplicities. For t≤R(X)−2C the initial two central
blocks suffice. Otherwise apply the Run 217 paired start, using
D(X)≫log j and C=o(X). This gives a starting interval of radius
L₀≪j²X² and width ≥X/2 times the initial scale sum. The remaining
single scales fit by central insertion since their value is
O(jX)=o(Xt). For composite scales z|Y the restricted exchange
above gives earlier width ≥D(X)z/8>z. Accordingly each central
insertion costs Cz on the lower endpoint and gains (R(X)−2C)z
in width. All missing tops again fit. The resulting radius satisfies

    C_new ≤ L₀+Cσ(Y),
    C_new/(XY) ≤ (C/X) I(Y) + O(j²X/Y).

For this bound it does not matter whether C is much greater than
D(X). Every batch consumes ≫P^0.04 primes and Y≥(X/(2B))^(Ω(P^0.04)).
There are at most n batches. All error terms together are bounded by
m^(−Ω(P^0.04)) since X≥M≥m, n polynomial in P, and each product of
subsequent index factors is ≤I(N)/I(M). This justifies C=o(X)
throughout by induction, starting at M. Between batches use the
ordinary central propagation above.

Thus one can carry a normalized interval through every later jump.
Exhaustion of the tail guarantees a central window, while the
positive absolute lower endpoint leaves E below it possible. In
particular the argument does not exclude small excess or prove a
new superquadratic rank theorem. All estimates here are written
deductions and use no numerical search.
