# All three remaining primes via a shift matched to the gap

Let B grow and fix ε>0. Write H(U) for the number of missing integers
in [0,σ(U)] among the subset sums of all divisors of an odd U>1.
In either of the following ranges,

    0 < 2U−σ(U) ≤ U^(1/5)    implies    H(U) ≪ U^(23/25).

* Every prime factor of U is at least B and log U≤(5A−ε) B²,
  where A=2^.5577. This replaces 4.2A in threebridge.md.
* Write U=wh where w is the entire part below B, h>1. Require w
  deficient, the largest successive gap in its proper-divisor subset
  sums strictly less than 2w−σ(w), and Y=B^(2w/σ(w))≥B(log B)³.
  Require log U≤(5−ε)Y. The gap of 1 is taken as zero. This replaces
  the coefficient 4 of smallpart.md for the stated deficiency range.

Consequently in either range a primitive odd weird N=U p^i q^j with
p<q distinct fresh primes and i,j positive satisfies

    N ≤ 10⁶ U^(26/3).

Here primitive means every proper divisor is deficient. No separate
assumption on the deficiency of U is needed for the consequence.
Indeed fourdigits.md and carryholes.md force deficiency below
2U^(1/18) and H(U)>U^(14/15)/500 in any sufficiently large
counterexample. Since 23/25<14/15 and U≥B these are incompatible.
This controls a pair of powers at arbitrary excess. It does not bound
the entire number independently of U or resolve Erdős 470.

## Reduction to a prefix

Use threebridge.md and its cited proofs in the first range. For the
larger budget, compare the prime product through 8B² instead of 7B².
The budget is below 8B², and log 8<2 log 8 still forces ≫B/log B
primes in [B,8B]. In the second range use smallpart.md, comparing
through 6Y instead of 5Y. Here log 6<τ log 8 for τ=2w/σ(w)>1,
with uniform slack. The cost in log index above B³ remains
O(1/(B log B)) since both budgets are O(B²), and the initial error
in index is at most U^(−4/5). Thus the same auxiliary bands and
the same attachment of w apply.

Put d=2U−σ(U). The earlier construction gives a prefix m of full
powers with H(m)≤O(B)+D where D=2m−σ(m)>0. If m=U this suffices.
Otherwise U=mv and every remaining prime is ≫m/B. We have
log m≥(1−o(1))B² or ≥(1−o(1))Y respectively. Thus only boundedly
many prime factors with multiplicity remain, and saturation gives

    D ≤ 2m(1−1/I(v))+d/v ≪ B,    I(v)=σ(v)/v.

Indeed d/v≤m^(1/5)v^(−4/5). In the first range the shifted-prime
estimate in roughglobal.md and shiftpair.md improves log m to
at least (A−o(1))B² as gcd(m,σ(m)) divides D. Hence in both cases

    B=m^o(1),   H(m)=O(B),   U≤m^(5−η)

for some fixed 0<η<.1. At most three prime factors remain. With one
or two the proof of holegrid.md gives O(B U^(3/4)) holes. In the
two-factor case D cannot equal one. In the first range this follows
from the lower bound (2.944−o(1))B² for log m in separated.md,
multiplied by three for log U. In the second, a square m would
already contain the square of the starting radical of log size
≥(1−o(1))Y, forcing log U≥(6−o(1))Y.

## The first gap controls how far to shift

Write v=rtl, r≤t≤l primes, with repetitions allowed. Then
l≤m^(2−η/2) eventually. Odd D would force m square, hence log U
at least (8−o(1)) times B² or Y by the radical argument. Thus D
is even and at least two. Write s=σ(m). As in threebridge.md,

    D=s(σ(v)/v−1)+d/v,       r=O(m).

If r≤s+m^.6, the first grid X+rX, with X the full sum set for m,
has hole fraction O(m^(−.4)) by the sparse translate estimate
of holegrid.md. Indeed its losses are O((1+r)B+s m^.6), and
the gap term occurs only for r>s. We treat this case further below.

Suppose r>s+m^.6. As before D=2, the primes are distinct,
r≤3s/2+O(1) and t≤2r+O(1). The key extra inequality is

    2(r−s)tl ≤ s(rt+r+t+l+1)+d,

by expanding 2rtl=s(rt+rl+tl+r+t+l+1)+d and using r≤t.
Let k be the nearest integer to l/r. Then

    r−s ≪ m/k,     k ≪ m^.4.

Indeed divide by 2tl and use r,t comparable to m, d=o(m),
and l comparable to kr. The second inequality uses r−s>m^.6.

At least one of c=t,l has distance δ≥m^.45/k from a multiple
of r. To prove this, otherwise t cannot be near 2r, since
2≤s/r+2s/t+O(1/m) would yield r−s=O(m^.45).
Write t=r+a, l=kr+b, with 2≤a<m^.45/k and |b|<m^.45/k.
Use the tangent identity (1) and notation in threebridge.md.
Its log error is still o(m^(−3)) because d≤U^(1/5)=o(m).
Now a, |u| and |μ| are O(m^.45/k), so

    |Z−Z₀| ≪ m^(−.1)/k².

Indeed the sum of reciprocal terms differs from 2/Z₀ by
O(m^.9/(k²m³)), which also dominates the cubic terms.
Since (2k+1)² Z₀ is integral this forces exact equality.
The same variance contradiction applies. The variance is at least
2 for k≥2 against a limiting upper bound 9/8, and at least 8 for
k=1 against 2. This proves the distance assertion.

Take j=ceil((r−s)/δ), so j=O(m^.55) and cj=O(m^1.95)=o(rs).
The offsets of the grids translated by ci and c(i+j) are separated
modulo r by jδ in one direction. This is at least r−s and at most
s+O(1). Indeed if δ≥r−s then j=1 and δ≤r/2. Otherwise
jδ<2(r−s)≤s+O(1). These inequalities suffice for the paired
grid construction of threebridge.md. It is unnecessary to shift
by a fixed fraction of r when l/r is large.

Specifically, all but O(B) indices i in [0,s−j] have both i and
i+j in X. Choose valid indices near the endpoints and on a mesh
of step floor(rs/(4c)), perturbing by O(B). This step is ≫m^.6.
The intervals [c(i+j),ci+rs] overlap across successive pairs.
Each misses O(mB) values using X+rX and the two translates, by
the grid separation and the cost of restoring O(B) missing digits.
Thus X+rX+cX misses O(c(j+B)+s+(1+c/r)mB) values, a fraction
O(m^(−.4)) of its range.

## Later scales

Adjoin all other distinct prime scales first. They fit since
l=o(sr). The first two-factor scale is rt. For the bridged case
the same inequality rt≤s(r+t) as in threebridge.md holds.
For r≤s it is immediate. For s<r≤s+m^.6 and t>r, the index
identity gives 2≤s/r+2s/t+O(1/m), hence t=O(m) and
(r−s)t≤sr. For r=t<l use r²≤s(1+r+l), and for r=t=l
the one-prime index forces r≤s/2+O(1).

Every other two-factor scale is at most tl=o(srt), since l=o(sr).
The final scale rtl fits because the preceding total is Dv−d≥v.
At each insertion of bX when b is no larger than the preceding
length plus one, the sparse translate lemma increases the missing
fraction by at most a constant factor plus O(B/m). There are
boundedly many insertions and the layers are disjoint. Thus
H(U)≪U m^(−.4)≤U^(23/25), as claimed.

## Checks and scope

adaptivegap.py tested the shorter shift on 4,899 overlapping pairs
of finite grids and checked the gap inequality on 149,839 synthetic
three-factor deficiency equations. See adaptivegap.log. Replays of
threebridge.py, smallpart.py and holegrid.py matched the saved logs.
These arithmetic checks do not verify the analytic results. The proof
is outside Lean and gives no effective starting threshold. A fourth
remaining factor can enter beyond these budgets.
