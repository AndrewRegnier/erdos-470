# Arbitrarily spaced prime powers after a dense prefix

Let U=mL be odd and coprime across the split. Write H(n) for the
number of missing integers in [0,σ(n)] among sums of distinct
divisors, including n. Fix γ>0, ε>0 and let m grow. Assume

    H(m)/m ≤ m^(−γ),   h=Ω(L)=o(log m/log log m),
    0<2U−σ(U)≤U^(1/2−ε).

If m is nonsquare then

    H(U)/U ≤ m^(−min(1,γ)+o(1)).

There are no size, spacing or clustering conditions on the remaining
primes. More generally m may be square provided every intermediate
prefix M (starting with m and adjoining complete prime powers in
increasing order of their primes) with at least two remaining prime
factors counted with multiplicity and next prime >σ(M) has deficiency
other than one.
For that more general assertion add O(U^(−ε)) on the right for a
possible last single factor as explained below.

The idea is to discard both ends of the first layer of sums. With
two or more large primes a central interval suffices to insert the
first product scale. This avoids a polynomial identity or a restriction
to a single distant prime. This is an asymptotic proof for review.

## A spacing inequality

For distinct reduced fractions c_i/k_i with odd numerators and positive
denominators put W=∑1/k_i. For every real α,

    ∑ |c_i−k_i α| ≥ W−97/60.                                  (1)

Indeed sum just the positive parts of 1/k−|c−kα| over all eligible
fractions. For k<16, symmetry and periodicity reduce α to [0,1].
The maximum occurs at 0, 1 or a tent center, since all other slope
changes are upward. The maximum is 67/60 at 7/12 by the exact finite
calculation in centralmesh.py. For reproducibility, loop over the
reduced odd-numerator fractions in [0,1] of denominator <16 and 0.
For each k take c=2 floor(kα/2)+1 and add the positive part if
gcd(c,k)=1. Any other odd numerator contributes zero.

In K≤k<2K at most two fractions contributing positively lie on each
side of α, counting equality on either side. Two on the same side
differ by less than the larger reciprocal squared denominator, so
their absolute cross determinant is <2 and hence one. Three pairwise
determinants one would force the middle fraction's vector to be the
sum of the outer two, impossible by its denominator. Summing 4/K
over K=16,32,... gives the remaining 1/2.

In particular there is a vector t with |t_i|≤1, ∑ k_i t_i=0 and
∑ c_i t_i≥W−97/60. Choose α a weighted median of c_i/k_i with
weights k_i. Take t_i=sign(c_i−k_i α), adjusting a tie within
[−1,1] to balance the weighted sum. This attains the left side of (1).

## When a large prime will not fit

At a prefix M write s=σ(M), X its full sum set, A=H(M).
All prefixes are deficient by monotonicity. Throughout, poly(h)
means a fixed polynomial in h+1 with absolute constants. We may
assume (A+1)/s is smaller than any inverse polynomial in h by
the induction at the end. Write r for the least remaining prime.
If r≤s, insert its full power by successive copies r^i X. The
previous total is at least sr^(i−1), so the sparse translate
inequality in holegrid.md costs at most a constant factor per
step in missing fraction. Continue with the new prefix.

If r>s and 2M−s=1, the hypotheses allow only U=Mr. Then
d=2U−σ(U)=r−s. The gap term of holegrid.md costs O(d/r) in
relative terms, which is O(U^(−ε)) since r≥M. More precisely
r=s+O(U^(1/2−ε)) gives r∼s and cost O(M^(−2ε)).
Thus in this case use an additional O(U^(−ε)) term. This case
does not arise for nonsquare m.

Assume now r>s and 2M−s≥2. Take all remaining prime bases
c₁=r<...<c_n≤1000(h+1)²s, with full exponents, as a block v.
In fact

    s∑_{i=1}^n 1/c_i ≥ 2−.002/(h+1).                                (2)

Indeed with L'=U/M and d=2U−σ(U) we have
2M−s=s(σ(L')/L'−1)+d/L'. Here d/L'≤M^(−2ε) because L'>M.
Expanding the products gives a total error O(h²/s) after the
first reciprocals since all primes exceed s. Discarded primes
cost at most .001/(h+1). Thus n≥2 and r≤hs.

Let C=∑ c_i and b be the smallest divisor of v of degree two,
with degree counted by Ω. Then

    b ≤ c₁c₂,   C ≥ c₁c₂ ∑1/c_i,   b≤sC/1.998.

The middle inequality pairs the first two terms and uses
c_i²≥c₁c₂ for all others. We will exhibit an interval inside
[0,s(1+C)] of length ≥b missing at most poly(h)s(A+1) values
from X+∑ c_i X. Each copy represents disjoint divisors.

## Sorting the possible residues

Put Q=floor(s/(10⁹(h+1)^5)). By pigeonholing multiples modulo r,
for each i>1 take reduced positive a_i/b_i with

    b_i≤Q,   |b_i c_i−a_i r|≤r/Q.

Include 1/1 for r. Let B be the lcm of the denominators.
If B≥r/(.95s), stop taking denominators once this threshold is
reached. The generated residues of the fractions modulo one form
the entire grid of that denominator, by the lcm property. Choose
poly(h) points of this grid with cyclic gaps ≤.97s/r. For instance
round down equally spaced points of step at most .01s/r to the
grid, keeping distinct results. Each is a sum of a_i/b_i with
nonnegative coefficients <b_i, omitting r. At actual scale, replacing
the fractions times r by c_i shifts each position by ≤hr/Q.
The resulting cyclic gaps are <s.

Translate every chosen coefficient vector by the same integer a
in every coordinate except r. For 0≤a≤s−Q all but poly(h)A choices
keep all coordinates in X by the union bound. Put C'=C−r.
For each good a the starts lie between aC' and (a+Q)C'.
On [(a+Q)C',aC'+rs] the translates of full digits at 1,r cover
all integers by the cyclic gaps (each start is at most the target
and within rs). Replacing those digits by X loses ≤2(s+1)A
per vector. Choose good a near both endpoints and at steps
floor(rs/(4C')), moving by at most poly(h)(A+1). These intervals
overlap as QC'≤.001rs and the movements are o(rs/C').
There are poly(h) intervals, leaving at most
2QC'+poly(h)(A+1)C'+O(s) length at the ends. Hence their union
has length ≥b and the required hole bound.

## Small common denominator

Otherwise set R=r/B>.95s, k_i=B a_i/b_i, f_i=c_i−k_i R,
K=∑ k_i. Then gcd(k_i)=1 by minimality of B and all k_i, K,
|f_i| are poly(h). The fractions c_i/k_i are reduced and distinct
since c_i are distinct primes larger than every k_i. We obtain

    W=∑1/k_i,    R/s≤ W/2+.002,

using W≤h and (2) with s∑1/c_i=sW/R+o(1/(h+1)).
In particular W>1.89.

Take t as in (1), and λ=.5−.04/(h+1). For each integer w with

    λs/2 + .005s/(h+1) ≤ w/K ≤ s−λs/2−.005s/(h+1),

consider the line z_i=w/K+u t_i for |u|≤λs/2. Its coordinates
have margin .005s/(h+1) from the ends and ∑ k_i z_i=w.
The starts ∑ c_i z_i span a segment centered at Cw/K, of length
at least λs(W−97/60)≥s(W/2−.85). Consecutive centers differ by
C/K=R+O(poly(h)). Thus adding the unit digit interval of length s
would give overlap with slack >.1s for large m.

Each real vector on this line can be moved by poly(h)(A+1) in
each coordinate to a vector of X digits with the same k-sum.
First round down and correct the integer shortfall (<K) using
a bounded Bezout representation. Explicitly, modulo k₁ the
other k_i generate all residues, each coefficient can be taken
in [0,k₁−1], then correct the first coordinate exactly. Now move
in the integer kernel direction (−∑_{i>1} k_i,k₁,...,k₁).
All coordinates change, so among steps 0 through nA some step
avoids all holes. The margin suffices. Since the k-sum was fixed,
the error in the actual start is bounded by poly(h)(A+1) using
only the f_i, hence o(s).

Sample the start segment including endpoints at spacings ≤s/4,
using poly(h) samples since ∑c_i t_i=∑f_i t_i. The preceding
rounding and overlap give coverage with full unit digits across
the centers. Restoring X costs poly(h)sA since there are at most
Ks+1 integer w. The distance between the first and last centers
is at least

    (.5+.03/(h+1))sC−2C/K > b,

by the sharper bound on s∑1/c_i. This proves the interval claim.

## Restoring the ends and iterating

Translate this interval to start at zero. Use the sparse translate
bound of holegrid.md to append bX. Its proof needs no endpoints
present in the old set, since it first restores all missing old
values. The previous length is ≥b, so this costs at most a constant
factor in missing fraction plus O(A/s). Restoring the original
location leaves ends of total length ≤s(1+C), a fraction at most
poly(h)/s of the new length since b>s². Hence the full interval
now has missing fraction ≤poly(h)(A+1)/s.

Insert the rest of v by degrees as in rationalcover.md. For clarity,
at each degree j≥3 the smallest scale b_j is the product of the
j smallest factors with repetitions. The sum of degree j−1 scales
is at least b_j∑1/c_i: use b_j/c_i when c_i divides b_j and the
product of the first j−2 factors times c_i otherwise. These are
distinct and the latter are ≥b_j/c_i. Thus (2) gives room.
At each degree including two, insert the largest next if different.
Its ratio to the smallest is at most (1000(h+1)²)^h=o(s).
For the remaining scales use the endpoint batch of rationalcover.md,
which costs only a constant factor per degree. This gives a factor
poly(h) times an absolute constant to the power Ω(v) for the block,
acting on (A+1)/s. The same bound includes 1/σ(Mv).

Across at most h blocks and h total degree steps the cost is
exp(O(h log(2h+2)))=m^o(1), validating the induction and proving
the estimate, with the separate last-prime cost when applicable.

## Application to two final powers at arbitrary excess

Take B sufficiently large, A₀=2^.5577 and fixed η>0. For odd U>1
use either of the following two ranges:

* U has all primes ≥B and log U≤(6A₀−η)B².
* Write U=wh₀ with w the entire part below B, h₀>1, w deficient,
  and largest consecutive gap of its proper-divisor sums less than
  2w−σ(w), using gap zero at 1. Put Y=B^(2w/σ(w))≥B(log B)³.
  Require log U≤(6−η)Y.

Then 0<2U−σ(U)≤2U^(1/18) implies H(U)=o(U^(14/15)).
Consequently if N=U p^i q^j is odd weird with every proper divisor
deficient and p,q distinct fresh primes, i,j positive, then

    N≤10⁶ U^(26/3).

Indeed a violation forces the displayed deficiency range and
H(U)>U^(14/15)/500 by fourdigits.md and carryholes.md. This extends
the two coefficients in widerfour.md from 5.15625 to just below 6.

For the hole estimate take the prefix m of adaptivegap.md. The
small-band prime comparison now uses primes through 10B² or 7Y
respectively. These exceed the budgets by fixed margins and
log 10<2 log 8, log 7<(2w/σ(w)) log 8 with uniform slack. The
auxiliary bands and attachment of w in linearrough.md and smallpart.md
are unchanged. As there, the starting radical has log size at least
(1−o(1))B² or (1−o(1))Y. If the prefix reaches U, H(U)≤O(B)+d
with d=2U−σ(U), which suffices. Otherwise all remaining primes are
≫m/B, so their count with multiplicity is bounded and d/(U/m)=o(1).
The same saturation estimate gives H(m),2m−σ(m)=O(B). In the first
range the near-abundance argument of roughglobal.md with shiftpair.md
gives log m≥(A₀−o(1))B², since gcd(m,σ(m)) divides the deficiency.
In both cases U≤m^6 eventually.

Any intermediate prefix M of deficiency one is square. In the first
range separated.md gives log M≥(2.944−o(1))B², with 2.944>2A₀.
In the second range its square structure gives log M≥(2−o(1))Y
by the starting radical. If two or more factors remain and the next
prime is >σ(M), then U>M³, contradicting the budget. Thus whenever
the large-prime step is needed with at least two factors remaining,
the deficiency is at least two. That is the only place where the
intermediate hypothesis is used. Apply the proof above with γ=.9
and ε=1/3. Its bound m^(−.9+o(1))+O(U^(−1/3)) is o(U^(−1/15)).

## Checks and limitations

centralmesh.py checks the exact finite part of (1), the projection
formula by independent vertex enumeration, and finite prime-layer
examples with holes. It does not verify the asymptotic estimates or
the cited analytic inputs. The proof is outside Lean. No unconditional
solution for odd weird numbers or effective starting B is asserted.
