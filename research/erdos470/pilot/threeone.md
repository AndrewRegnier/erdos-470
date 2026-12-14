# Three remaining factors at a deficiency-one prefix

Let M be odd with s=σ(M)=2M−1, X its full divisor sum set
(including M), and A=H(M) the number of missing integers in [0,s].
Let U=Mv, coprime across the split. Assume as M grows

    Ω(v)=3,   r=min prime of v > s,   v≤s^3.15,
    A≤s^.53,   0<d=2U−σ(U)≤s^.24.

Then H(U)/U ≪ s^(−.29), including repeated primes.
This gives coefficient 8.3 in the two ranges at the end of the note.
The argument is asymptotic and for review.

## Prime scales

Write v=∏ c_i^e_i with distinct increasing prime bases c₁=r,...,c_n.
Put C=∑c_i. The index equation gives

    1=s(σ(v)/v−1)+d/v=s∑1/c_i+O(1/s).

Thus r≤3s+O(1) and every c_i≤s^1.15. Put p₂ equal to the smallest
degree-two divisor of v. Then sC≥p₂(1−O(1/s)), since C≥p₂∑1/c_i
by the degree insertion argument of centralmesh.md. For n=1
we have r≤s+O(1).

First seek a near-full interval of sums at scales 1,c₁,...,c_n.
If r≤s+s^.71, the sparse translate estimate of holegrid.md gives
missing fraction O(s^(−.29)) for X+rX. All other prime scales fit
since their sizes are o(rs). Otherwise put Q=⌈s^.71⌉ and find
reduced positive fractions a_i/b_i by pigeonholing such that

    b_i≤Q,   |b_i c_i−a_i r|≤r/Q,

including 1/1 for r. Let B be their common least denominator.
If r/B≤s+s^.71, the grid construction of centralmesh.md applies.
Here are the quantitative details. The fractions generate the B-grid
modulo one, each representative using coefficients from 0 to b_i−1
and omitting r. Take all points when B≤10 and otherwise round down
six equally spaced points to that grid. The cyclic gaps after scaling
by r are ≤s+O(s^.71) since r≤3s+O(1) and each perturbation is
O(r/Q). Translate all coefficients by a common integer in [0,s−Q].
Only O(A) translations are invalid due to missing digits.

Put C'=C−r. A valid translation a gives starts between aC' and
(a+Q)C'. On [(a+Q)C',aC'+rs] the translates of X+rX lose at most
O(s(s^.71+A)) values by the cyclic gaps and digit deletions.
Take valid a near the endpoints and on a mesh of step floor(rs/(4C')),
moving by O(A+1). These intervals overlap since (Q+A)C'=o(rs).
There are O(1+C'/r) intervals and the ends cost O(C'(Q+A)+s).
The missing fraction is therefore O(s^(−.29)).

## When the residue grid fails

Now R=r/B>s+s^.71, so B≤2 for large s. Put

    k_i=B a_i/b_i,  f_i=c_i−k_i R,  K=∏ k_i^e_i,  W=∑1/k_i.

Then k₁=B, f₁=0, gcd(k_i)=1, |f_i|≪s^.29, K≪s^.15.
The index equation gives R=sW+O(s^.29), hence W>1.
We need the following exact polynomial consequence. With
P(Z)=∏(k_i Z+f_i)^e_i and Q₀(Z) the product replacing each
power z^e by 1+z+…+z^e, there is an affine S of slope 1/W
with S(R)=s and

    (S+1)P−S Q₀=d                                             (1)

identically. We give the rounding details to cover odd deficiency.

Put w_i=1/k_i, u_i=f_i/k_i, J=max(1,max|u_i|). Expand
Q₀/P−1=W/Z+C₂/Z²+C₃/Z³+O(J³/Z⁴) at Z=R, where

    C₂=∑_{i<j}w_i w_j+∑_{e_i≥2}w_i²−∑w_i u_i,
    C₃=∑w_i u_i²+O(1+∑w_i |u_i|).

These follow by multiplying the three or fewer geometric factors.
Take S(Z)=Z/W−C₂/W². The integer B(KW)² clears S(R), and

    |s−S(R)|≪J²/s+d/s²≪s^(−.42)

by the index equation. Thus s=S(R) since the denominator is O(s^.30).
Keeping the cubic term gives C₃−C₂²/W=O(J³/s+d/s)=o(1).
For V=∑w_i u_i² the weighted variance is at least V/(BW) by
Cauchy and u₁=0. Therefore V≪1+√V, giving |f_i|≪k_i^(3/2).
The degree of the left side of (1) is at most one by construction.
After multiplying by B⁴(KW)² it has integral coefficients of size
O(K^3.5), by multiplying coefficient norms and using C₂=O(1).
Its value at R is O(K²s^.24). Both bounds are o(s), so a nonzero
linear coefficient is impossible. This proves (1).

## What parity and the cubic moment force

Translate Z=R+x, so S=s+λx with λ=1/W and bases c_i+k_i x.
The reduction of P−Q₀ at zero is nonzero modulo two as at least
one exponent is odd. Thus λ has odd denominator by (1).
All slopes odd is impossible: λ would be odd for three bases and
have even denominator for two. In the former case the left of (1)
reduces to x(1+x)³+(1+x)x³, nonconstant.

With three bases and at least one even slope, Q₀ reduces to zero.
Thus λ is even, since otherwise xP is nonconstant. With two even
slopes Q₀ is divisible by four, while (S+1)P/2 reduces to
(1+(λ/2)x)(1+x), nonconstant. With just one even slope, the
coefficient of x in (S+1)P/2 modulo two is λ/2 and Q₀/2 contains
x² modulo two. Thus λ is divisible by four and so is the even
slope, since its reciprocal alone has negative 2-adic valuation.
Here we used (s+1)/2=M odd. Since k₁=B≤2, necessarily B=1.

With two bases W>1 forces the smaller slope to be 1, hence B=1
since k_i≥B. The other slope is even and λ even. If the square
has the even slope then Q₀ reduces to x, impossible. Thus the
square is at r. In all cases f_i is now integral, and no f_i
can equal −1 since then P and Q₀ both vanish at Z=0.

We also use a moment test. Write η_i=1 at singles and −1 at a
square, b_i=(f_i+η_i/2)/k_i, μ=∑w_i b_i/W. By (1),

    ∑ w_i(b_i−μ)² = (W³−∑w_i³)/12 + ∑_{e_i=2}w_i³.             (2)

Indeed log((S+1)/S)−log(Q₀/P)=O(Z^(−4)) at positive infinity.
Each geometric factor has log given by the symmetric ratio with
center Z+b_i and half-width w_i/2, plus log(1−(k_i Z+f_i)^−3)
for a square. The left log has center W(S+1/2)=Z+μ by the
formula for C₂ and half-width W/2. Comparing cubic terms proves (2).

## A direction leaving room for the product

Put K₁=∑k_i and p₂=kr²+O(s^1.29) for three bases of slopes 1,k,l
in order. For two bases the slopes are 1,k and p₂=r². Write m₂=k
in the former case and 1 in the latter. We construct a vector T with

    |T_i|≤1,  ∑k_i T_i=0,  |∑ f_i T_i|≥W−1+1/(2K),
    K₁−∑k_i |T_i|≥m₂ W+1/2.                                  (3)

For two bases write b=f₂. It cannot be zero by primality, or −1
by (1). At b=1 the variance in (2) is
w(1+3w)²/(4(1+w))<1 for w=1/k≤1/2, whereas the right side is
at least one. Thus |b|≥3 by oddness. Take T=(−1/2,1/(2k)), with cost one.
This gives (3) since k≥2.

For three bases write b=f₂, e=f₃. Neither vanishes by primality.
Exactly one of k,l is even, divisible by four, so l≥4 and k<l.
Each choice below costs two, leaving K₁−2−kW=l−1−k/l−1≥1.

* If |b|≥2 take T=(−1,1/k,0). The span exceeds W−1 by at
  least 1/k−1/l≥1/(kl).
* Otherwise b=1, k≥4 even, l odd and e an even nonzero integer.
  For e<0 take T=(0,1/k,−1/l), with surplus ≥1/l.
  For ke>k+l take T=(−1,0,1/l), with surplus ≥1/(kl).
* In the remaining case 0<e≤1+l/k, the three centers in (2)
  after subtraction of 1/2 are 0,(3−k)/(2k),(2e+1−l)/(2l).
  Both nonzero entries have magnitude at most 1/2. Hence the
  variance is at most (1/k+1/l)/4, strictly less than the
  right side (1+1/k)(1+1/l)(1/k+1/l)/4. This is impossible.

## Converting the direction to integer sums

Scale T down, choosing its sign so the resulting vector t has
∑ f_i t_i=W−1+1/(4K). Put F=∑k_i|t_i| and H₀=K₁−F.
Each |t_i|≤1−1/(12K) since W≤3 and (3) has slack.
For a real parameter a in [s^.84,s−s^.84] use the digit segment

    z_i=s|t_i|/2+a(1−|t_i|)+u t_i,     |u|≤s/2.

All coordinates have margin ≫s^.69, sufficient for corrections of
size O(K(A+1))=O(s^.68). Select a with
∑k_i z_i=sF/2+aH₀ an integer. Consecutive parameters differ by
1/H₀, and the centers of their starts ∑c_i z_i differ by
r+O(s^.29), since c_i=k_i r+f_i. The span per parameter is
s(W−1+1/(4K)). After adding the full unit interval the overlap
has slack ≫s^.85, by r=sW+O(s^.29).

Sample each segment at its ends and intermediate points with start
spacing ≤s/4, using O(1) samples. Round all but the first coordinate
down and correct the first to the prescribed integer weighted sum.
Move by integer multiples of (−∑_{i>1} k_i,1,...,1) through nA
steps to avoid holes. At most nA choices fail as each coordinate
moves. This stays within the margins and changes the actual start
by O((A+1)s^.29)=O(s^.82), using f₁=0. Thus adding full unit digits
covers between the first and last segment centers. Restoring X there
costs O(sK₁ A) missing values. The distance between the centers is

    (s−2s^.84)(rH₀+O(s^.29))−O(r+s^.29).

Since H₀=O(s^.15), the distance
is srH₀−o(sr), larger than p₂ since H₀≥m₂W+1/2 and
p₂=sr m₂W+o(sr). We have an interval of length at least p₂ with
missing fraction O(K₁ A/s)=O(s^(−.32)).

## Completing the scales

In the last construction append p₂X to the interval using the
sparse translate estimate of holegrid.md. Restoring the ends then
costs at most s(1+C)/(sp₂)=O(s^(−.85)) in relative terms. In
the earlier near-full constructions p₂ fits up to a relative gap
O(1/s), also allowed by that estimate. All other degree-two scales
are at most s^.15 times p₂ by v≤s^3.15 and r>s. Finally the length
before vX is exactly s(σ(v)−v)=v−d, so the relative gap costs
O(d/v). There are boundedly many insertions. This proves the estimate.

## Application

In both logarithmic ranges of onegap.md replace the coefficient 8
by 8.3, retaining any fixed positive slack η. Explicitly for B
large, A₀=2^.5577 and odd U>1, take either

* all primes of U at least B and log U≤(8.3A₀−η)B², or
* U=wh₀ with w the entire part below B, h₀>1, w deficient and
  maximum consecutive gap of its proper-divisor sums less than
  2w−σ(w), using zero at 1. Put Y=B^(2w/σ(w))≥B(log B)³ and
  require log U≤(8.3−η)Y.

Then 0<2U−σ(U)≤2U^(1/18) implies H(U)=o(U^(14/15)).
Hence for odd weird N=U p^i q^j with all proper divisors deficient,
p,q distinct fresh primes and i,j positive, we have N≤10⁶ U^(26/3)
by fourdigits.md and carryholes.md.

In the prefix argument of onegap.md compare through 13B² in the
first range and 9Y in the second, using the initial band [B,10B]
instead of [B,8B]. The comparisons have uniform slack since
log 13<2 log 10 and log 9<(2w/σ(w)) log 10. In linearrough.md
the sieve now runs over sums through 20B with the same estimates.
Take initial interval length 12B by increasing the fixed number
of summands. Append the larger half of primes as before. The
auxiliary sums eventually exceed (10B)², and the replacement step
for larger divisors still gives ≫(B/log B)² weights of size ≫t/B
below t. The auxiliary bands, scale insertions and attachment in
smallpart.md are unchanged. This yields m with U≤m^8.3, and the
block proof in centralmesh.md gives missing fraction m^(−1+o(1))
up to the first deficiency-one prefix M whose next prime exceeds
σ(M), as in onegap.md. If no such prefix occurs, or the initial
prefix reaches U, the earlier bounds suffice.

By separated.md in the first case (2.944>2A₀), and the square of
the starting radical in the second, U≤M^4.15. Thus at most three
factors remain. One or two are handled as in onegap.md with
d≤2M^(4.15/18)≤s^.24. For three we have U>M^4 so m≥M^(4/8.3).
Consequently H(M)≤M^(1−4/8.3+o(1))≤s^.53, and the result here
gives fraction O(M^(−.29))=o(U^(−1/15)) since 4.15/15<.29.

threeone.py checks binary parity restrictions and exact direction
and moment inequalities on finite ranges. These checks do not
verify the analytic proof. There is no effective starting threshold,
Lean verification or unconditional solution of Erdős 470.
