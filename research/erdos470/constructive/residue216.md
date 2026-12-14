# Run 216 — Bounded tails by two prime residues

In the [failed-jump setting](run216.md) with k≥2 bounded, B≥1,
let N=mT be primitive weird. The following stronger alternative
holds as the least prime grows. Put S=σ(m), R=S−m, D=m−R,
H=R−2B and write p<q for the first two tail primes.

* Either E/N≪_k B²/m²,
* or p>H and **D=1 or D<k/2**.

Thus for k=2,3,4 only deficiency one survives outside the first
case. Exponents are arbitrary. This is a written proof using
[Central216](Central216.lean) and the earlier exchange lemma.
The asymptotic residue estimates themselves are outside Lean.

## Reduction

If false, pass to a sequence with k fixed and
λ=(E/N)m²/B² tending to infinity, violating the second branch.
By Section 3 of [the report](run216.md) we may suppose p>H and
2≤D≤2k−1 with D≥k/2. Recall B=m^o(1). Let Q be the largest
tail prime. Primitive deletion gives Q<2m²/(λB²)=o(m²/B²).
Thus Q<p². Put x=p/m, y=q/m. Saturation and abundance imply

    ∑_{t|T prime} 1/t ≥ D/(2m) + Ω(λB²/m²).                  (4)

Indeed the sum is at least 1−1/I(T)=(D/m+E/N)/(2+E/N),
and E/N=o(1) by primitive deletion. In particular H∑1/t>1.
Also x≤2k/D−Ω_k(λB²/m), so x≤4 and (4−x)m/B tends to infinity.
If k=2 then (2−x)m/B tends to infinity as well.

When x>2, necessarily k≥3. From (4),

    x/y ≥ (Dx/2−1)/(k−1) ≥ (x−1)/3.

For k=3 use D≥2, and for k≥4 use D≥k/2 and x≤4.
In particular q=O_k(m) here.

## Two full prime blocks

Full scale z means using z times all divisors of m, including m.
Available coefficients include every integer in

    [B,R−B] ∪ [m+B,S−B].

This excludes at most D+2B integers from [B,S−B]. Put
F=(p−2m)₊, C=100(k+1), J=(F+CB)q and U=1+p+q.
We show full scales 1,p,q cover [J,SU−J]. By reflection it
suffices to treat J≤t≤SU/2. Choose an integer b in

    [B,S−B] ∩ [(t−B−p(S−B))/q, (t−B−pB)/q].

Set a=floor((t−B−bq)/p) and d=t−bq−ap. Then a lies in
[B,S−B] and d lies in [B,B+p−1]. On at most p consecutive
choices of b, the a values strictly decrease, and the d values
are distinct because q is coprime to p. At most D+2B choices
each fail the coefficient test for a or b. At most
D+2B+max(0,p−S+2B) fail it for d. In total this costs at most
F+4D+8B choices.

Here are the length checks for the intersection. Its real length
is the minimum of

    S−2B,   p(S−2B)/q,   (t−B−pB)/q−B,   S−B−(t−B−p(S−B))/q.

The third is ≥F+(C−3)B. The fourth is ≥m(1+x/y)−O_k(B)
by t≤SU/2. When x≤2, F=0 and the second length is ≫m²/Q,
which divided by B tends to infinity. When x>2, the first,
second and fourth exceed F by quantities growing faster than B:
the leading margins divided by m are 4−x, 2x/y−(x−2) and
1+x/y−(x−2), respectively. The latter two are at least
(4−x)/3 and 2(4−x)/3 by the bound on x/y. Also p−F≫m.
Thus even after rounding we have enough consecutive choices,
proving the assertion. In particular the starting width
W=SU−2J+1 is positive and W/(Bq) tends to infinity:
for x≤2 this is immediate, and for x>2 use
2(1+x/y)−2(x−2)≥4(4−x)/3.

## Growing the width

We need width at least H times the total of the scales already
inserted. A new full prime scale z=O_k(m) fits whenever
W≥(D+2B)z: the proper block translates by z times consecutive
coefficients, then its top mz fits. This increases the radius
by Bz and the width by (S−2B)z. The starting width is more than
enough for the following extra scales when required.

* If x≤2.4 keep just p,q.
* If 2.4<x≤3.3 add the third prime.
* If 3.3<x≤4 add the third and fourth primes.

In the second case (4) leaves reciprocal sum at least
(1−2/2.4)/m beyond the first two. In the third case it leaves
at least (1−3/3.3)/m beyond the first three. This guarantees
the required primes exist and are O_k(m).

With l=2,3,4 prime scales now used, the width minus H times
the sum of the scales is at least

    m q [l−1+x/y−2(x−2)₊] − O_k(Bq).

Indeed S−H=m+2B for initial scales and S−2B−H=m for new ones.
The bracket is bounded below by a positive constant for l=2,3
in the indicated ranges. For l=4 it is at least 5(4−x)/3,
again enough. This obtains the required width.

## Remaining digits

Process the other proper scales z of T in increasing order,
adding only the proper m-block. Each costs Bz in radius and adds
Hz in width. A prime costs at most Q=o(m²) in needed width.
For composite z all smaller scales are already present. By the
[Run 211 exchange](Weighted211.lean) for Q<p² their sum is
at least z∑1/t. Explicitly choose two prime factors a≤b of z
with multiplicity. Assign z/t when t divides z. Otherwise assign
zt/b for t<b and zt/(ab) for t≥b. These are earlier divisors
paying at least z/t each and distinguished by their new primes.
Equation (4) therefore pays every step.

At the end the width is at least HZ, where Z=σ(T)−T≥2T/Q.
If the top digit mT/Q is unused it fits, since 2H≥m. The final
radius is at most J+BZ. The upper endpoint reaches 2mT/Q:
the mass is at least RZ+mT/Q and the width is at least HZ,
so their half-sum minus 1/2 suffices for large m. This covers
the upper side by primitive deletion.

Finally BZ/N=O_k(B/m²) since p>H. The part CBq/N is also
O_k(B/m²) since T≥pq. When F>0, k≥3, q=O_k(m), and
Fq/N=O_k(1/m²) because T≥p³. Thus E>J+BZ along the assumed
sequence, contradicting weirdness. This proves the alternative.
