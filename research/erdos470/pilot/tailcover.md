# Concentration with a prescribed small-prime part

Let B grow, and let w be any odd deficient integer supported on
primes below B. Write I(n)=σ(n)/n, τ=2/I(w), Y=B^τ and assume
Y/B→∞. This allows **every fixed odd deficient w** as well as
varying w. There is no condition on gaps between sums for w.

Take the odd weird N=wh with all primes of h at least B. Fix any
1<k<2/√3 (for instance 1.1547). The following densities are upper
natural densities among all positive integers N.

* The density is at most exp(−(1−o(1))Y)/w.
* Except for a set of density at most exp(−(k−o(1))Y)/w, every h
  has a full-power divisor m with log m≥(1−o(1))Y. All the selected
  divisors have **one and the same index** I(m). There are at most
  exp(o(Y)) possible m.
* When log w=o(Y), in particular for every fixed w, the reduced
  denominator b of that index is at least exp((1−o(1))Y). Thus a
  single wb divides every nonexceptional N.
* The selection can simultaneously include **every** candidate with
  log(N/(σ(N)−2N))≤kY. There is no size ceiling.

The exceptional estimate is absolute. It does not compare the number
of exceptions to a known positive number of survivors. For fixed
w the exponents τ include 3/2 at w=3, 5/4 at 15, 35/32 at 105,
and 105/104 at 315. For w=1 see the stronger [rough bound](roughdensity.md).

## Index rigidity with a moving target

Choose k<k₁<2/√3. For any fixed large D, consider B-rough m with

    Y/2≤log m≤k₁Y,   |I(m)−τ|≤B^D/m,

and with wm having no perfect or pseudoperfect divisor. These m
all have the same index eventually. In fact if m,n have different
indices, the nonzero determinant σ(m)n−σ(n)m has magnitude at
most B^D(m+n). Apply the [two-tail determinant](taildet.md) with
no valuation restrictions and t=1. The target τ need not have small
denominator. The sum of the two log indices is at least
2 log τ−o(1/log B). The union and intersection costs 1 and 3
give the lower bound (2√3−o(1))Y using X=√3 Y, whereas the
determinant and log sizes give at most (3k₁+o(1))Y.

There are only exp(o(Y)) integers m with this index in the range.
Indeed every nonunit divisor has index strictly between 1 and 3
and different from 2, by monotonicity and the perfect-divisor
condition. The [denominator decoding](starfourier.md) therefore
applies even on the abundant side. Repeatedly take the least prime
of the reduced denominator and record its full exponent, dividing
out the corresponding index. The exponent sum is O(Y/log B),
and all compositions of such sums number exp(o(Y)). For the
common denominator conclusion, the nonzero integer
σ(w)σ(m)−2wm has magnitude ≤2wB^D and is divisible by
gcd(m,σ(m)). Thus b≥m/(2wB^D). When there are no selected m
the divisibility statement is vacuous.

## Obtaining a divisor without joining across gaps of w

Write J=ceil(Y), Z=Y(log B)^5. Apply the simultaneous ordered
moment estimate of [roughdensity](roughdensity.md) to h, replacing
its J by this one. Outside upper density exp(−Ω(Y log B)) in h,

    Σ_{p|h, p≥z} 1/p ≤ 8J/z  for every real z≥2B,

since the same dyadic proof starts at B.
All density bounds in h acquire a factor 1/w on scaling.

Let C be the part of h through Z. Then I(C)≥τ−O(1/log⁵ B).
By comparison with the smallest primes starting at B,
log rad C≥(1−o(1))Y. Indeed for fixed 0<η<1 the saturated
product through (1−η)Y is τ+log(1−η)/log B+o(1/log B) by
the prime number theorem with classical remainder, and the log
prime product there is (1−η+o(1))Y. Here Y/B→∞ is used.
Also τ−1=log(Y/B)/log B, so the reciprocal prime sum in C
is ≫1/log B. Some dyadic band [P,2P) has ≫P/log² B bases.

The [band construction](../rough_pair_digits.md) on the full powers
in this band supplies a proper-divisor interval of radius R≤P⁶
and gap ≤4P². Lift through the rest of C as in roughdensity.
The band product is exponentially large in B/log B, and its
relative proper total is ≫1/log² B, so the first width exceeds
4P² Z. The omitted weights are ≤C/B and fit after lifting.
Thus the proper C sums cover [R,T(C)−R], T(C)=σ(C)−C.

Continue in increasing order through fresh full powers, starting
with m=C. Insert the next prime p to its entire exponent if

    p≤m,    (R+1)p≤T(m)−2R+1.

The proper m interval lifts through the powers since the digit gap
is at most R+1. With exponent a, after those copies the length
is at least T(m)p^a−2R+1, sufficient for the remaining weights
m p^j, 0≤j<a, because T(m)≫m/log B and p≥B. Stop at the first
failure or at h. In the former case every remaining prime exceeds
m/B^O(1), so the simultaneous estimate gives I(h/m)=1+B^O(1)/m
as an upper bound.

Only now include w. Scale the proper m digits by each divisor z
of w in increasing order. At z>1, an earlier scale z/l with l|z
prime contributes T(m)z/l to the total. As l<B, this covers the
gap (R+1)z after radius loss. The resulting interval has radius R
and total L=σ(w)T(m). Do not use the divisors with m-part m.
The signed excess d=σ(wm)−2wm satisfies

    L−d=(2w−σ(w))m≥m.

If d≥R the interval represents it. Complementing in all proper
divisors of wm and scaling contradicts weirdness. Also d≠0. If
d<0, abundance of wh and the bound on I(h/m) give the other side.
Consequently, for some fixed D,

    |I(m)−τ|≤B^D/m,    0<I(N)−2≤B^D/m.                    (1)

For the pointwise conclusion apply [the unrestricted reduction](tailpoint.md).
The lower bound I(N)−2≥exp(−kY) excludes its first alternative and
gives log H≤kY+110 log B<k₁Y. Taking D at least 110 and large
enough for (1), these H are therefore in the very same family.
No density exception is needed for this assertion.

## The exceptional density without any size ceiling

For the density calculation use the original Z=Y(log B)^5.
Only m>exp(k₁Y) remains. There are exp(o(Y))
possible Z-smooth C≤exp(k₁Y), and the sum of 1/C for larger
Z-smooth C is ≤exp(−(k₁−o(1))Y). Both follow by the Euler
product estimate in roughdensity since Z=Y^(1+o(1)).
Discard **all C≥exp(kY)** at cost exp(−(k−o(1))Y).
For smaller C we require care when C is close to exp(kY).

Write c=(log C)/Y≥1−o(1). If c<k, set V_C=exp((k−c)Y).
Then m/C>V_C. Consider the individual full powers in m/C.

* A power p^a≥V_C² with a≥2 costs O(1/(C V_C)) in upper density
  by summing reciprocal powers. For p≥V_C sum from exponent two.
  For p<V_C begin at the first power ≥V_C², giving at most
  2/V_C² per base.
* A prime p≥V_C² occurring once was inserted under the condition
  p≤the preceding prefix, so p²≤m. By (1), for p in [P,2P)
  and fixed h/p, the values I(N)=I(wh/p)(1+1/p) are within
  B^D/P² of 2, with spacing at least 1/(4P²). Thus only O(B^D)
  choices occur. Through cutoff x for h there are at most x/(CP)
  choices of h/p since it is divisible by C. Summing dyadic P
  from V_C² costs O(B^D/(C V_C²)).
* Otherwise multiply the full powers in m/C until first reaching
  V_C. This gives a divisor U in [V_C,V_C³), coprime to h/U.
  For fixed h/U, (1) puts I(U) in an interval of length at most
  B^D exp(−k₁Y). Two distinct such ratios are separated by at
  least V_C^(−6), which is larger since 6(k−1)<k<k₁.
  Hence there is only one ratio, with exp(o(Y)) possible U by
  denominator decoding (all divisors of N have index below 3
  by (1)). The count of h/U through x is ≤x/(C V_C).

In all cases C V_C=exp(kY). Summing over C gives the claimed
exceptional cost. Finally the selected m have size at least
exp((1−o(1))Y) and count exp(o(Y)), giving the first density
bound by counting multiples.

[Finite checks](tailcover.py) · [Output](tailcover.log). These
check decoding, size selection and the one-prime spacing inequality
on finite examples. The proof depends on the linked analytic and
interval arguments. No effective starting B, full independent review
or Lean verification is claimed.

## Extension when Y/B stays away from one

Assume just Y/B≥1+δ for fixed δ>0. Put S=Y−B, and choose

    r=min(√3,1+δ/(1+δ)),   t=(r²−1)/2,
    K=1+[t−(r−1)²(1+δ)/δ]/(2+t).

All four conclusions hold replacing the scale Y by S and taking
1<k<K. For instance Y≥2B allows any k<22/21. Indeed K>1 since
t=(r−1)+(r−1)²/2 and r−1≤δ/(1+δ). Also K≤2/√3 by maximizing
2r/(2+t) on [1,√3].

For clarity, the prime saturation argument for C now compares with
the interval from B through B+(1−η)S. Its upper endpoint divided
by Y is ≤1−ηδ/(1+δ), leaving a fixed positive multiple of 1/log B
in missing index. Its log product is (1−η+o(1))S. The reciprocal
prime sum bound still holds with δ-dependent constants. Keep J and Z
unchanged, since Y and S are comparable. All size cutoffs, exponential
counts and the definitions of c and V_C in the exceptional calculation
use S in place of Y. The pointwise reduction already uses S.

For rigidity choose k<k₁<K and price sizes plus t times determinant
weight as in taildet. The union and intersection cost at least
1 and 1+2t=r² respectively since t≤1. With X=rY and λ=1/(X log X),
both cutoffs X/j for j=1,r² exceed B by a fixed factor. The positive
part sum over p≥B of log(p/(p−1))−λj log p is

    log τ + [log(r/j)−1+jB/X]/log X + o(1/log X).

Indeed the log-prime cost starts at B, so subtract λj(X/j−B)
instead of λX, by the prime number theorem. The two logarithmic
corrections log(r/j) cancel. Subtract the two positive part sums
from the required 2 log τ−o(1/log B) and divide by λ. This gives
a total price at least

    2rY−(1+r²)B−o(S)
      = (2+t)S + tS−(r−1)²Y−o(S)
      ≥ (2+t)KS−o(S).

The upper price is at most (2+t)k₁S+o(S), impossible.
