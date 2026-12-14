# Switching the translating prime in the deficiency-one case

Use s=σ(M)=2M−1 with M odd, U=Mrtl, s<r≤t≤l fresh primes,
and d=2U−σ(U). Write H for the missing count among sums of distinct
divisors, including the number itself. In the range

    s^3.15 < rtl ≤ s^(4−ε),   0<d≤s^.28,
    A=H(M)=s^o(1) in upper bound,   0<ε<.5 fixed,

we have H(U)/U ≪ s^(−β), β=1/3−ε/20, as M grows. This complements threeone.md
and raises the two size coefficients there from 8.3 to 10 with fixed
slack. The proof is for review.

## Sizes and repetitions

Write t=kr+b, l=Lr+e with nearest integers k,L. Then
1≤k≤L. The index equation gives

    1=s∑1/c+O(1/s),

over distinct bases c of rtl. Hence r≤3s+O(1), kL≪s^(1−ε),
L≫s^.075, k≪s^.5. Put x=r−s. For distinct bases we have

    x/s=r/t+r/l+O(1/s),    x ≍ s/k.

The case r=t=l is excluded by the lower size bound. If r<t=l,
then x t²=s(r+1)(t+1)+d, so x≡d modulo t+1. Since both lie
between zero and t this forces x=d, impossible since x≫s²/t≫s^.5.
If r=t<l then x/s=r/l+O(1/s), so x ≍ s/L and d≡x(e+1)
modulo r.

If x/s≤10s^(−β), start directly with X+rX for X the divisor
sums of M. The sparse translate estimate of holegrid.md gives
missing fraction O(s^(−β)+A/s). All other prime scales fit since
l=o(s²). The first two-factor scale rt fits up to relative error
O(1/s) by s∑c≥rt(1−O(1/s)), summing over distinct bases as in
threeone.md. The remaining insertions are as at the end below.
Hence we may assume x/s>10s^(−β), so k≪s^β, k³=o(s) and x≫d.
In the case r=t we now have |e|≥2: it cannot be zero by primality, −1 would
force r|d, and 2x lies strictly between d and r for large s.

## Finding a shift with margin

We claim that for one prime c among t,l distinct from r, with
δ its positive distance to a multiple of r, we have

    (c/r)(x/s) ≤ (1−c₀/k)δ                                  (1)

for some absolute c₀>0. In the case r=t use l as the left side
is 1+O(L/s). Otherwise try t first. The left side for t is
1+t/l+O(k/s), so |b|≥3 suffices. If |b|=2 and L>k then
1−t/l≫1/k since t=kr±2 and l≥(L−1/2)r. This also suffices.

If |b|=2 and k=L, then k grows. The left side for l is 2+o(1),
so use l if |e|≥3. Otherwise d≡x(b+1)(e+1) modulo r. The product
has magnitude o(r) and, unless zero, magnitude ≫s/k≫d, impossible.
Zero also contradicts 0<d<r. Finally b=0 is impossible, and b=−1
would give r|d. This leaves b=1 and k even.

For b=1 the left side for l is 1+l/t+O(L/s). If |e|>2(1+L/k)
there is already room, since l/t≤L/k+1/(2k). Otherwise write
D=kL+k+L. Then

    x/r=(k+L)/D+O(1/s),    I=(e+1)x/r−d/(2r) is an integer.

The first follows by replacing r/t and r/l with 1/k and 1/L,
using |e|≤2(1+L/k). The second uses d≡2x(e+1) modulo r,
d even and r odd. Since x≫d, I is nonzero and has the sign of
e+1. Here e=−1 is impossible. Put h=(k+1)I−(e+1). Then

    h=(e+1)k²/D+O(k(|e|+1+d)/s).

The error is o(1/k) since kL≪s^(1−ε) and k²d=o(s).

### Excluding zero

If h=0 put y=(k+1)x−r=kr−(k+1)s. The integer equation above
gives e+1=(k+1)I and d=2Iy. Also

    (r(y+1)−2s)l=s(r+1)(kr+2)+d.

Thus y ≍ sk/L, y/k²→∞, I≥1 and y≤d. Substituting l=Lr+e,
cancelling the constant terms via 2s(e+1)+d=2Ikr and dividing
by r yields

    (Cr+2y)L=P(r),    C=(k+1)(y+1)−2k,
    P(z)=(kz−y)(kz+k+2)+2Ik(k+1)−(y+1)e(k+1).

Here we multiplied by k+1 and used (k+1)s=kr−y.
Consequently Cr+2y divides the integer C²P(−2y/C). This integer
is negative: the first product is negative since 2ky/C=O(1)
and eventually less than k+2, and (y+1)e>2Ik. Its magnitude is
O(k⁴ y² d) since C≍ky and e≤I(k+1). Dividing by Cr+2y gives
O(k³yd/s)=O(d^(7/2)/s)=o(1), impossible.

### The second congruence

Suppose the claimed margin is unavailable for l along a sequence,
so |e|≤(1+L/k)(1+o(1/k)). This follows on taking a sequence
with k times the relative margin tending to zero or negative,
since l/t=L/k+O((1+L/k)/(ks)) and L/s=o(1/k).
Then

    1≤|h|≤(2+L/k)k²/D+o(1/k).

This implies L=O(k²), since the main term is at most
k/(k+1)+2k/L. Thus k→∞. From I nonzero and x/r≍1/k
we get |e|≫k, hence L≍k² and I bounded. Therefore |h|=1.
Write J=|I|. From the error o(1/k) in h and the exact definition
h=(k+1)I−(e+1) we get

    L=Jk²−k+o(k).

Indeed |e+1|=J(k+1)−1 and D=|e+1|k²+o(k²).
If h=−1 then e=−J(k+1), violating the assumed bound
|e|≤Jk+o(1). Thus h=1, I=J, e=I(k+1)−2. Write
w=Ik²−k−L=o(k). Modulo t=kr+1 we have

    t | k²d+s(k−1)(Ik+w)

because k(l+1)≡ke+k−L=Ik+w. But the quotient is
    (Ik+w)(1−1/k)(1−1/(k+1−1/I))+o(1/k)
    = Ik+w−2I+(2I−1−2w)/k+o(1/k).

For the first line use s/r=1−(I+d/(2r))/(e+1) and
k²d/t=O(kd/s)=o(1/k). For the second use w=o(k).
The correction tends to zero but its numerator is odd, impossible
for an integer quotient. This proves (1).

## The central interval

Put j=ceil(x/δ). Since kc≪s kL≪s^(2−ε), (1) gives

    W=rs−cj ≫ rs/k.

Use shifts at indices 0, floor((j−1)/2), j−1 and j times c.
Their cyclic gaps modulo r are ≤s. For r≤2s, use the proof of
onegap.md: δ≤r/2 and (j−1)δ<x≤s. If r>2s, then necessarily
r<t<l and r/t→1 since r/l→0. We use t in this case, as
k=1, 2≤b=o(s) and L>1. Then r≤2s+o(s), δ=o(s). The middle
index splits the length (j−1)δ into two parts ≤s, the last
increment is δ and the wrap gap is ≤s since jδ≥x.

Write X for the divisor sums of M. For all but 4A indices i in
[0,s−j] these four indices translated by i are in X. At each good
index the corresponding translates of X+rX lose at most 8(s+1)A
values on [c(i+j),ci+rs], by cyclic spacing with full digits
followed by restoring the holes. Use good indices near both ends
and at steps floor(W/(4c)), moving by O(A+1). This is possible
since c(A+1)/W≪kL(A+1)/s=o(1), and s−j≥W/r≫s/k.
The intervals overlap. Their union has length

    s(r+c)−2cj+O(c(A+1)),

at least W. The number of intervals is
O(1+c(s−j)/W), so the missing fraction in the union is
O(sA/W)=O(kA/s), by comparing with its length W+c(s−j)+O(c(A+1)).

If a third distinct base is still unused, add it now as an entire
scaled copy of X. Its scale is o(W), so the sparse translate
estimate of holegrid.md preserves the missing fraction up to an
absolute factor. This gives a central interval of length at least

    s∑c_i−2rs−O(c(A+1)),

where the sum is over all distinct bases. This is greater than rt
eventually: rt≤s(t+r+rt/l)+O(rt/s) for distinct bases by the
index equation, and rt/l≤r=o(l). For r=t use r²=O(s²)=o(sl).
Add rtX using the same estimate. Restoring both ends now costs
at most O(rs/(srt))=O(1/s) in fraction. All other two-factor
scales fit since their ratio to rt is O(s^(1−ε)). Finally the length
before rtlX is rtl−d. The last relative gap cost is O(d/(rtl)).
The claimed estimate follows by the bounded number of insertions.

## Application

In the two ranges of threeone.md replace 8.3 by 10. In detail
take B large, A₀=2^.5577, η>0 fixed and odd U>1. Require either

* all primes of U at least B and log U≤(10A₀−η)B², or
* U=wh₀ with w the entire part below B, h₀>1, w deficient and
  maximum consecutive gap of its proper-divisor sums less than
  2w−σ(w), using zero at 1. Put Y=B^(2w/σ(w))≥B(log B)³ and
  require log U≤(10−η)Y.

Then 0<2U−σ(U)≤2U^(1/18) implies H(U)=o(U^(14/15)).
Consequently if N=U p^i q^j is odd weird with every proper divisor
deficient and p,q distinct fresh primes then N≤10⁶ U^(26/3),
by fourdigits.md and carryholes.md.

Use the prefix proof of threeone.md with comparisons through
16B² and 11Y and initial band [B,12B], since log 16<2 log 12
and log 11<(2w/σ(w)) log 12. In the linearrough.md argument
use sums through 24B and initial interval length 14B. The same
fixed-constant modifications described in threeone.md apply.
This gives U≤m^10 and missing fraction m^(−1+o(1)) through
the first deficiency-one prefix M at which the next prime exceeds
σ(M). If none occurs the earlier argument suffices. As before
U≤M^(5−2ε) for some fixed 0<ε<.5, by separated.md or the
square of the starting radical. Thus at most three factors remain.
For one or two use onegap.md with d≤s^.28.

For three remaining factors we must have M=m. Indeed M is square
and m contains full prime powers. If M>m it includes at least a
square of a prime ≫m/B, so M≥m^(3−o(1)), contradicting U>M^4
and U≤m^10. Hence H(M)=O(B)=M^o(1). For rtl≤s^3.15 use
threeone.md with d≤s^.24 and U≪M^4.15. Otherwise apply this
note with d≤s^.28 and rtl≤s^(4−ε). Since β>(5−2ε)/15 the
resulting missing fraction is o(U^(−1/15)).

## Scope

wideshift.py gives synthetic controls of the congruences, quotient
rounding and cyclic gaps. These do not verify the entire proof.
There is no Lean verification or effective starting threshold.
The argument does not handle all products of three primes without
a size restriction or settle the unrestricted odd weird problem.
