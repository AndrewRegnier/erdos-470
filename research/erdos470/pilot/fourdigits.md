# Missing divisor sums forced by a fourth power and a square

Use the [primitive pair](primitivepair.md) hypotheses with N=U p⁴ q²,
p<q. Write s=σ(U), d=2U−s, E=dp−2U and L=2U(p−1)−Eq.
Assume E>0 and p≥1000(d²+E²). Then

* 1≤L<E, LE≤d² and d is outside {1,2,3,4,6,8}.
* If N is weird, more than p/(100(d+E)) integers in [0,s] are
  missing from the sums of distinct divisors of U, allowing U itself.

In particular these conditions are necessary for the exceptional
case N>10⁶ U^(26/3) with U≥10⁶ in primitivepair. Indeed q<8U²
gives p>2U^(11/12), hence p⁴>s and E>0 by that note. Then q<2Up
gives p>2U^(17/18), and p<4U gives q>60U^(11/6). Consequently
E<2Up/q<U^(1/6), d=(2U+E)/p<2U^(1/18) and
1000(d²+E²)<5000 U^(1/3)<p. In this range the number of missing
sums therefore exceeds U^(7/9)/150. The conclusion does not rule
out such a number of holes.

## Size and arithmetic

Put G=p³+p²+p+1, B=p⁴+G, S=q²+q+1, e=σ(N)−2N,
C=dq−2U, D=2Up⁴−sB=EG+d, F=2Up⁴−Dq=LG−C.
By minimality e<sB and e<sS. We have e=F(q+1)−D and
sB−e=q(D−F)>0. Since q<dp²/E, C<d²p²/E<G−d, so L≤E.
Equality would force p|Eq via

    Eq=dp²−(d+E)p+E−L,

impossible. In particular dp²/(2E)<q<dp²/E. With
J=psS−2Uq²(p−1), expansion gives Jp⁴=sS+(p−1)e<psS
and Lq²=ps+J(q−1). Therefore

    L < dp²/q²+d q/p² < 4E²/(dp²)+d²/E.

Since 4E³<dp², integrality gives LE≤d².

For each d through 12, enumerate these finite E,L pairs. Reject
a square discriminant Δ=(d−E)²+4dL. Otherwise stated, if Δ is
square then

    (2dp−d−E−√Δ)(2dp−d−E+√Δ)=4dEq.

Both factors exceed 4dE under the size hypothesis, hence both are
below q, impossible. For remaining pairs enumerate p modulo 8E,
requiring a unit, dp−E≡2 mod 4 and (dp−E)(p−1)−L≡E mod 2E.
For d odd, s is odd and U is a square by divisor pairing, so also
require (dp−E)/2 square modulo 4E. [Exact enumeration](fourdigits.log)
leaves no pair for the six stated deficiencies. In particular d≥5
and s≥p. The tests are necessary only.

## Building the excess from divisor layers

From the formulas for F and D,

    e=(L(q+1)−E)G−C(q+1)−d > 0.9 q p³.

Indeed E/q<.001, C/p³≤d²/(Ep)≤.001, and d/(qp³)<.001.
Write A for the allowed sums and H for the number of holes. Suppose
H≤p/(100(d+E)). We seek

    e = (x₀+qb₀)+p(x₁+qb₁)+p²(x+py+p²z+qb),

all eight coefficients in A. The eight scales are distinct and
coprime to U, so all selected divisors are distinct and proper.

At each of the first two stages choose b_i in [p/8,p/4] and take
x_i the least nonnegative residue of the current target minus qb_i
modulo p. The residues are distinct, so at most 2H choices fail.
Subtract x_i+qb_i and divide by p. Call the resulting target after
both steps t. For each integer b in the same interval write

    t−qb=x+py+p²z,   0≤x,y<p.

Here 0≤z≤s. The first two subtractions in original units cost
at most (1+p)(p+qp/4)<qp², and p²qb≤qp³/4.
For the upper bound e<sB implies z<s+2s/p−q/(8p)≤s
since q>dp²/(2E) and s<dp.

A missing value eliminates at most one choice each via b and x.
For z the multiplicity is at most 1+p²/q≤1+2E/d. For y, group b
by residue modulo E. In a group, increasing b by E changes
floor((t−qb)/p) by −dp+d+E or one less, by the Eq identity.
After removing the multiple of p this gives a strictly increasing
sequence of span at most (d+E)p/(8E). Each residue occurs at most
1+(d+E)/(8E) times per group, hence at most d+2E times overall.
Thus at most (3+2E/d+d+2E)H≤5(d+E)H≤p/20 choices fail.
The interval contains at least p/8−1 choices. A representation
survives, and complementing it among the proper divisors represents N.

## Controls and limitations

[Script](fourdigits.py) · [Replay](fourdigits.log). Eight synthetic
prefix tests use the stated algebraic s, without requiring σ(U)=s.
They check all last-stage choices, digit multiplicities and the exact
expansion, first with initial holes and then stressing the final
stage with the most frequent digits removed. Some synthetic prefixes
fail the square constraint. They are tests of the construction only.
The argument is outside Lean and has no independent review.
