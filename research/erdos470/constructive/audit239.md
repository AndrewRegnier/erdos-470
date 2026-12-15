# Run 239 — Independent audit of Run 238

**Pass.** I found no mathematical error in [Run 238](run238.md).
This review assumes [Run 237](run237.md) and checks the written
argument, the cited Lean statements, the probe source and its saved
log. I ran no computation or build.

## Lines 3–24 and 28–42

Choose the longest prefix among those meeting Run 237's opening
conditions, before imposing its terminal conclusions. A proper
abundant divisor would be weird by scaling any representation up
to N, violating primitivity. A perfect divisor also scales directly.
Thus D≥1. The index bound rules out prime w, so 1 and P occur as
consecutive positive sums. The endpoints 0,R and the window give
G≤B. Since q>w^.998/2, the ratios of D+10B to q and to w are
both bounded by 120w^(−.330)+20w^(−.996), far below .01 at the
given log size. In particular R>.99w and S>1.99w.

Every divisor splits uniquely into a base and tail part. Only
the top of the t layer is excluded. Complementation exchanges N
and E within the total N+E. The d=1 layer therefore gives precisely
the two stated forbidden windows after any fixed higher contribution.
If S<E<q, the entire first layer is too small and every positive
higher contribution too large. The example has σ(N)=7·12·20=1680.
The [probe](probe238.py) uses the stated strict bounds, and its
[log](probe238.log) reports 76 hits. The general primitivity argument
below also covers the even examples.

## Lines 46–72

For t=q, abundance gives qD<S and hence D<4B. Below B only A
contributes, with the stated strict bounds on q and congruence.
Otherwise qD>B excludes the upper endpoint region. In the middle
gap, D≥2 gives qD<w+B, whence

    E−q > R−B−(w+B)/2 > B,
    E−q < w+B−q < R−B.

The digit q is disjoint from A. For D=1, σ(w) is odd and w is
odd, forcing all exponents even. Equality q=w is impossible.
Above w, E=R−x<min(q,w), so complementing within A proves the
test. Abundance gives x+1<w as required by [One216](One216.lean).
For E≥B, x≤R−B, leaving only x<B for a miss.

Below w, E=w+x−1>w, and x>B puts E in the upper window.
For x≤B, 2q−E=w−3x+1>0. The only possible scaled contributions
are 0 and q. In the first case E>R forces w, in the second the
residual 2x−1<w forbids w. This gives the two exact tests.
The even offset 2 succeeds via 1, and 2x−1≤2B−1<R−B gives the
claimed strict cutoff. These tests retain the size assumptions
even when maximality is dropped.

For a higher power, saturation gives c>0 and deficiency at wq
gives c<D. Expanding the geometric sum gives the stated identity.
Already c(q+1)−D>B, forcing e=2. The interval 0<c<D excludes
D=1 and parity excludes D=2. Now S−E=(D−c)(q+1)>B. In the
middle gap the same subtraction works with lower bound
R−B−2w/3>B and unchanged upper bound.

## Lines 76–87

Write h=q^(j−1). The hypothesized bound and G≥P−1 imply
q≤2w/(P−1)<R−2B+1. The old mass R(W)≥hR therefore pays hq
with radius B. Then hq>hD+2B≥W−R(W)+2B pays W. Finally

    σ(W)−2B+1 ≥ h(S−2B+1) ≥ hqG.

Deleting 1 increases gaps by at most one by rounding a full
attainable sum down after deletion. Thus the remaining scaled
digits fit, including equality in the span-plus-one test. These
are exactly the new proper digits together with hq and W.
Only after the last copy is maximality invoked. The same proof
applies to k=1, even if the extension ends at N with E<B.

## Lines 91–129

Ordering distinct primes gives pᵢ≥q+i starting at i=0.
Abundance and the decreasing saturation factors imply
D(q−1)<kS, so D≥kG gives qG<S+G. The previous strict lower
bound gives qG>.99·2w. If r>1.1q, the reciprocal sum multiplied
by q/k is at most (1+1/1.1)/2<.96 for every k≥2, impossible.
Also q<S/G+1<R−2B+1.

After q, w fits by q>D+2B. Then r≤1.1q fits since
S−2B+1>.1q. For the remaining q layer the margin over q(G+1)
is greater than r−G−2B+1>0. For the remaining r layer it is
S+qR−2B+1−rG>0, using rG<1.1(S+G)<2.3w. Both layers omit 1
before scaling. Since (q+r)R>1.98qw, wq fits and wr alone
remains pending.

All further divisors exceed r since r<q². For mixed d the two
quotients are distinct and at least d/r. For q^i, the second
witness rq^(i−2) is smaller than d by r<q² and exceeds d/r
by r²>q². For r^i, qr^(i−1) lies strictly between d/r and d.
Each witness divides u even when the other prime has exponent
one. At most one witness lacks its top. Thus the mass exceeds
dG by at least (R+S−rG)d/r>.6w>2B. The complete d layer of
proper base digits fits. For the preceding pending e<d,
(d+e)R−we>.98ew>2B. Paying we leaves exactly wd pending.
At u the missing digit is wu. Both powers are full and adjacent
in prime order, so index and size increase and B remains eligible.
This proves D<kG and hence the stated consequence for k≤P−1.

## Lines 133–152

If q>S then q−1≥S, so D(q−1)<kS forces D<k. For t=qr this
leaves D=1. Expansion yields E−S=S²−xy, and 0<E−S<x is
exactly Euclidean division with positive remainder. Conversely
the shifted primes exceed S≥w and are distinct. The empty
interval proves weirdness. Deleting a tail prime gives the stated
positive deficiency. For p^a exactly dividing w, subtracting
pσ(N/p) from σ(N) leaves σ(N/p^a), giving
pD(N/p)=σ(N/p^a)−E≥qr−E>0. Every proper divisor divides some
N/p and the index is monotone under divisibility. This finishes
primitivity without assuming anything about the parity of w.

[Pool238](Pool238.lean) states deletion with unscaled loss J and
pooling with used mass K+rJ and fit rB+2L≤K+1. The attribution
and the boundary of formal verification are accurate.
