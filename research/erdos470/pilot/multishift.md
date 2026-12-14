# A uniform logarithmic saving for weird numbers of small excess

Fix 0<c<1/2. Uniformly for X≥3 and Y≥1, the number of abundant
n≤X with no perfect divisor and σ(n)−2n≤Y is

    ≪_c Y √X / (log X)^c.

This includes every weird number in the range, of either parity.
In particular for any fixed 0≤a<1/2, the weird numbers n≤X with
excess at most √X (log X)^a number o(X), by choosing c>a.
It replaces the subpower loss in [radicalmesh](radicalmesh.md) by
a saving and raises the .10 in [twosided](twosided.md) to any
fixed exponent below 1/2 for odd solutions of σ(n)=2n+2.
For the latter, a perfect divisor is impossible by complementation
since distinct odd divisors cannot sum to two. The constant is
not practical. This count still allows infinitely many odd weird
numbers and says little for Y much larger than √X. Ordinary proof
for review, without a priority claim.

## Summing the congruences

First work on X/2<n≤X with every proper divisor deficient. Write
L=log X, D=log L and take X sufficiently large. For a unitary
divisor d (coprime to n/d) suppose b is any fixed positive integer
dividing σ(n/d). Then bσ(d) divides 2n+E, where 1≤E≤Y.
With g=gcd(2d,bσ(d)), only multiples of g can occur. Each such E
fixes n/d modulo bσ(d)/g, so the total number of completions is

    ≤ Y (1 + X/(b d²)).                                       (1)

Here and below b may depend on d or be chosen from a short list.
This cancellation is why the argument can allow common factors.

Let H be the product of the full powers of exponent ≥2, and let
k be the number of linear primes (exponent one, possibly including 2).
If H≥√X, either some full power exceeds X^.8 or there is a powerful
unitary divisor d between X^.4 and X^.8. Indeed take one power in
that interval or multiply smaller powers until crossing X^.4.
In the latter divisor range the count is O(Y X^.4 L) by (1) and
O(√Z) powerful integers through Z, obtained by writing them as
squares times cubes. In the huge-power case enumerate the complement
≤X^.2, the exponent and E. The equation is a nonzero polynomial
in the prime of degree O(L), with positive linear coefficient since
the exponent is ≥2. This costs O(Y X^.2 L²).

## Binary crossing

Now H<√X, H in [B,2B) dyadically. Choose c<c₀<1/2. Put

    W=√(XB) L^(−a),    a=3 if B>L^500, otherwise a=c₀.

Then H<W<n. Visit H times subsets of the linear primes in binary
order, smallest prime the low bit. At first crossing W write

    V=HRw<W≤U=HRp,   t=n/V,   u=n/U=tw/p.

Here w contains exactly the linear primes below p, R only larger
ones. Let G=gcd(Hw,σ(Hw)). Since the positive deficiency of Hw
is ≥G and all remaining indices together have reciprocal at least
(1−1/p)^k, we have

    J=U/V=p/w < 2Hk/G,     V≥WG/(4Bk).                        (2)

The number of possible V on a scale [Z,2Z) is O(Z/√B) by summing
multiples of powerful H. Thus for each B the unit term in (1) for
V<W costs O(Y√X L^(−a)), summed geometrically. It need only be
charged once for all classes using b=1 on V: assign each such V
to one witnessing completion when choosing scales for the estimate.
A bounded number of extra charges or L^o(1) for small B is harmless.

For B≤L^500 first handle k≥20D. In a group K≤k<2K with K doubling
from 20D, j=ω(V/H) is known, and all but at most one of the
remaining linear primes are odd. Thus we can take a power of two
with 1/b≤2^(j+1−K). The sum of 2^j on the scale Z is O(Z L/√B)
by the mean divisor bound. By (2) the second term of (1) costs
O(Y√X L^(a+1) K 2^(−K)) per group. For the unit term assign V to
the least group actually realized, using its b for all completions
with k≥20D. This gives the desired bound.

## A prefix estimate allowing common factors

We detail the treatment of p>L^200, including all k when B>L^500.
On dyadic scales P for p and G₀ for G, the number of possible V
on scale Z is at most

    O(L^8 G₀ P^(−.15) Z/√B).                                 (3)

Indeed V contains all full powers below p. It is deficient with
2−I(V)≪L/P by saturation, where I(v)=σ(v)/v. Every prefix before
a prime q has size at least q/(C L) by the same argument. Visit
the full powers of V in binary subset order until reaching a product
A≥P^.30. The crossing base q is below p since the full prefix
below p exceeds this threshold. Write A=R₀ q^e and the previous
product R₀ w₀<P^.30, where w₀ is the full prefix before q.
Thus q≪L P^.30. Crucially A is a unitary divisor of Hw, and so
is R₀. For either F=A or R₀ we have gcd(F,σ(F))≤G by divisibility.
Thus each reduced ratio I(F) recovers F up to at most 2G₀ choices.

Removing a unitary factor of scale T from V saves √T in counting
the rest: if its repeated part has scale C₁≤2T the remaining
repeated part has scale comparable to B/C₁, giving at most
O((Z/T)√(C₁/B)) possibilities. Bin both sizes dyadically.

* If q^e≥P^.30 remove it alone. Given the rest and e the index
  of q^e lies in an interval of length O(L/P). Its derivative
  in q has magnitude ≥1/q², leaving O(1) choices.
* Otherwise A≤P^.60. Remove A. For A≪L√P the possible I(A)
  are separated by ≫1/(L²P) by their denominators, giving O(L³)
  ratios in the required interval and O(G₀ L³) choices.
* Above a sufficiently large constant times L√P we must have e≥3:
  for e≤2 use q≪L w₀ and q^(e−1)≤P^.15. Guess q≤P^.10 and e.
  The same spacing argument recovers R₀ up to O(G₀ L³) choices.
  The net saving in P is at least .25−.10.

The O(L²) scale choices and O(L) exponent choices fit in (3).
Using (2), the second term of (1) with b=1 summed over Z costs

    ≪ Y√X L^(9+a) P^(−.15)

per B,P,G₀. The G₀ loss has cancelled. Even O(L³) bins suffice.
For B>L^500 and p≤L^200 simply use V≥W/L^200 and the baseline
count, costing O(Y√X L^(a+200)/B) for the second term. The unit
terms summed over large B cost O(Y√X L^(−2)).

## Using many fixed primes at once

It remains to consider B≤L^500, k<20D and p≤L^200. Now V,U,t,u
all have sizes √X times L^O(1), in only O(D) dyadic scales each.
Choose a finite set S of primes, independent of X. For d define

    M(d)=∏_{r>L^200, r prime of exact exponent one in d}
          ∏_{ℓ in S, ℓ divides r+1} ℓ.

Then M(d) divides σ(d). For d in {V,U,t,u} there are at most
(1+20D)^|S|=L^o(1) possible values. Moreover

    M(V)=M(U),    M(t)=M(u),

since only primes ≤p switch sides. Call d sparse if M(d)≤L^600.

For any fixed η>0 we can choose S so that on each of these scales Z
the number of sparse integers (even without the restriction on k) is

    ≤ Z L^(−1+η+o(1)).                                        (4)

Choose λ>0 with 600λ<η/2. The multiplicative function
f(d)=M(d)^(−λ) lies in [0,1]. The prime number theorem in fixed
progressions and CRT give

    ∑_{r≤2Z prime} f(r)/r = (μ+o(1))D,
    μ=∏_{ℓ in S} (1−(1−ℓ^(−λ))/(ℓ−1)).

Indeed among units modulo the product of S the events r≡−1 mod ℓ
are independent with probabilities 1/(ℓ−1), and primes through
L^200 cost O(log D). By divergence of the prime reciprocal sum
take S large enough for μ<η/2. For the dyadic sum of f multiply by
log d and expand over exact prime powers r^j. Given the cofactor m,
the inner sum of j log r through r^j≤2Z/m is O(Z/m) by Chebyshev
and the elementary bound for higher powers. Consequently

    ∑_{Z≤d<2Z} f(d) ≪ (Z/log Z) ∑_{m≤2Z} f(m)/m
                       ≪ (Z/log Z) exp(∑_{r≤2Z} f(r)/r).

Higher powers in the Euler product cost a bounded factor. Multiplying
by L^(600λ) proves (4). No uniform prime theorem in growing moduli
is used. The size of S can be enormous.

Take 0<η<1−2c₀. There are three cases.

1. If V is sparse, sum (1) with b=1 using (4) and
   W/(80BD)≤V<W. The second term costs at most
   Y√X L^(c₀−1+η+o(1)) √B, which by itself need not suffice.
   Instead count **V/H** in (4). It has the same M since H contains
   no linear primes and is coprime to V/H. Its scale is still
   √X L^O(1). Summing over powerful H improves the baseline
   Z/√B by L^(−1+η+o(1)), cancelling the √B loss. The unit term
   was already sufficient.
2. If V and t are both nonsparse, use (1) on V with b=M(t)>L^600,
   summing over L^o(1) possible b. This saves L^600 on the second
   term, and the baseline unit term costs Y√X L^(−c₀+o(1)).
3. If V is nonsparse and t sparse, then u is sparse and M(U)>L^600.
   Use (1) on u with b=M(U) and (4). Since
   W≤U=Vp/w≤W L^200, the cost is at most

       Y L^(−1+η+o(1)) (X/W + W L^(200−600)).

   The second summand is at most √X L^(250+200−600−c₀).
   The first is at most √X L^c₀.

This proves the claimed saving after summing O(D) small B bins.

## Descent and verification

Summing dyadic intervals preserves the estimate by geometric decay.
For an abundant n with no perfect divisor take a minimal abundant
divisor m, necessarily with all proper divisors deficient. If n=tm
then E(n)≥t E(m) by scaling divisors. Apply the preceding result
at X/t,Y/t and sum over t≤Y. For t≤√X the logarithm is comparable
and ∑ t^(−3/2) converges. For larger t discard the logarithmic saving
and use ∑_{t>√X} t^(−3/2)≪X^(−1/4), extending the primitive bound
trivially over bounded arguments. Weird numbers have no perfect
divisor by scaling. This finishes the proof.

multishift.py checks the finite CRT means, the congruence count,
shared factors and transfers on small primitive examples of both
parities. See multishift.log. The checks do not certify the
asymptotic estimates. No Lean verification.
