# Run 232 — Adversarial audit of the Run 231 relative excess bound

**Verdict.** The bound in [Run 231](run231.md), both numbered
consequences and the finite separation application survive review.
Keep the original P fixed throughout the descent. In the separation
application p denotes the **least selected prime**, as defined in
[the cited theorem](cluster230.md). “Every prime power” in the floor
statement uses the exact exponent in N. The strongest potential
circularity is at lines 121–128, where a proposed next divisor could
in principle be 1. The budget below handles this case before using
its largest prime.

Line references are to run231.md. This is a written audit. It takes
Rosser–Schoenfeld (1962), Theorem 5, in the form quoted in
[threshold230.md](threshold230.md), and the cited Lean lemmas as
inputs. I checked their applications and the Lean statements by
inspection. I did not run a build or a search.

## Lines 3–39 — Uniform supply after passing to divisors

An abundant divisor v must be weird, since multiplying a proper
representation by N/v preserves distinctness and properness. The
same argument excludes perfect divisors. Finite Euler factors are
strictly less than the corresponding infinite factors. For each
support prime s the logarithmic correction beyond 1/s is at most
1/(s(s−1)), giving a total at most 1/(P−1) by telescoping.
With l=log P, the cost of [P,X₀) is at most

    log(2−2log(2)/l) + 1/l² + 1/P.

Indeed X₀>P>286 and the possible prime at P needs the extra 1/P.
Multiplying the resulting lower bound on the surviving mass by l
gives at least log 2−1/l−l/P−l/(P−1)>.649 since l>23 and both
last ratios decrease. This leaves slack over .63. Each surviving
prime contributes at most 1/X₀. Even deleting any one of them leaves

    log(cofactor)/P² ≥ (.63/4)(2−log(4)/l) − log(X₀)/P² > .30.

Here log(X₀)/P²<.001 throughout. This verifies both weaker size
claims even when a deleted power contributes almost all of log v.

## Lines 41–72 — Base case, initial window and propagation

The geometric coefficients are 1000/(1−2^(−1/3))<4850 and
128/(1−1/2)=256. After multiplication by l the first error decreases
as l exp(−2l/3), and at the endpoint is below 4850·23.026/(2.92·10⁶)
<.039. The other error is .01024/(2−log(4)/l)<.0053.
The first qualifying dyad leaves mass >.57/l at or above X, since
all earlier dyads failed. This choice matters for the stop test.

For either block search, X≥X₀ and n≥999X^(2/3). The ceiling costs
at most one, so R≤1.261X^(1/3)<X and 2X≤R³<2.01X.
Thus n>20R² and [Window229.cube](Window229.lean) applies to the
unreserved primes. Its loss satisfies

    L < 9·1.261²·2.01 X^(5/3) < 30 X^(5/3).

Their sum U is at least nX. The span U−2L exceeds 939X^(5/3)
and hence b. Translations by b times each integer in [L,U−L]
overlap. The two sets of digits are disjoint by primality and all
digits are proper since h>2. The combined span exceeds 939X^(8/3),
while B=(1+b)L<100X^(8/3)<X³≤q³. For any processed mass A the
guaranteed interval is [B,A−B]. Its span starts above 2B and
therefore stays above A/2 as fitting digits are added.

Here is a direct check of the [Run 230](run230.md) exchange,
including equality at z=4X² and u=X. Select r≥n/2 unreserved
primes all absent from z or all present. In the absent case take
the first partial product t of prime factors of z reaching 4X².
Then t<4X²q. Replace t by any product W of i distinct selected
primes, i=floor(log t/log(2X)). The image (z/t)W divides v and
is strictly smaller than z since W<(2X)^i≤t. In the present case
take the first partial product t of factors of u reaching X, so
t<Xq. With i=floor(log t/log X)+1 the image (z/W)t divides v
because v=zu and t divides u. This remains true for shared prime
factors of t and W. Now W≥X^i>t. In either construction the
images are distinct by unique factorization, each at least
z/(2^(i+1)X), and

    2 ≤ i ≤ 3+log q/log X ≤ n/16 ≤ r/8.

The last supply condition follows from the 128T/log X term in
the base case, and from log q≤X^(1/6) in the descent. Since
binom(r,i)≥(r/i)^i and t log(r/(2t)) increases up to r/8,
the mass exceeds 2z by (r/4)²/(2X)≥(n/8)²/(2X)>2.
Images already in the starting set count once in A. This pays z.
Smaller z fit by the original span.

When u<X, every v/s with s≥X in the support is strictly earlier.
Their mass exceeds .57v/l>8v/P≥2E(v)≥E(v)+B under the base-case
contradiction hypothesis. At exhaustion A=v+E(v) also suffices,
since B≤E(v)≤4v/P<v. The complement of a representation of E(v)
among proper divisors represents v. This proves the strict bound.

## Lines 76–106 — Descent and first failed payment

Minimality at the threshold 2+δ implies every one-prime deletion
is strictly below that threshold. Adding a prime factor multiplies
the index by at most 1+1/P even on repeating a prime. Since
δ<1/P, the initial index is below 2+4/P. Index monotonicity
follows directly from I(v)=∑_{d|v}1/d.

Write y=log q>T≥10¹⁵. Then 6 log y<y/2, so H<q.
Include the last dyad whose left endpoint is at most q, even
if q is its only support prime. With no qualifying block, the
discarded prime mass is at most 4850 H^(−1/3). Removing their
full powers preserves at least the fraction ∏(1−1/s) of the
index. Hence the loss is below 3·4850 H^(−1/3), safely below
the stated allowance even if all primes were discarded.

With a block, X≥exp T, v≥X^h and h≥1000. Therefore
δv/2≥X^(h−1/5)/2>B and 2B/v<200X^(8/3−h)<h/(6X).
At exhaustion A−B=v+E(v)−B≥E(v), so some unused digit must
fail. The span test fails only if z>A−2B+1. Also A−B<E(v)
by weirdness. The exchange excludes u≥X, and properness excludes
u=1. The h distinct digits v/s now precede z, whence

    h/(2X) ≤ A/v < 1/u+2B/v < 1/u+h/(6X).

Thus 1/u>h/(3X)>2B/v and u<3X/h≤.003X^(1/3)<√q.
Keeping full powers through u retains every divisor ≤u. Every
divisor d>u has complement v/d<z already counted in A, including
d=v. Consequently the loss is ≤A/v<2/u, stronger than needed.
No equality between A and the complementary mass is required.

## Lines 108–130 — Small cutoff and cumulative losses

For u≤exp(T/4) the retained divisor v′ has the same divisor list
through u as v. Hence A≥v(I(v)−J). Deficiency gives J≤2−1/v′
by integrality. Perfection is impossible. If abundant, v′ inherits
the upper index bound and its largest prime is at most u. The
already proved base case applies with the original P. We have
log v′>.15P²=15000T>log 2+5 log u. Multiplying its prime factors
with multiplicity until the product strictly exceeds u gives an
omitted term at least 1/u², even if an intermediate product equals
u. Thus (E(v′)+1)/v′<1/u² gives J<2−1/v′. In every case

    A ≥ E(v)+v/v′ ≥ E(v)+X^h > E(v)+B,

contradicting failure. The cutoff equality belongs to this argument.

To check the induction, take any finite list of steps including
the proposed step, with the lower index hypothesis established
only at the sources. Treat a destination of 1 or one with greatest
prime ≤exp T as terminal. That step costs at most
10⁵ exp(−T/3)+3 exp(−T/4) directly, without using q′. For any
other destination, a no-block step must have H=y⁶ and q′<H<√q.
A block step has q′≤u<√q. In either case the cost is at most
10⁵(q′)^(−1/3). Reading these destinations backwards and putting
x=exp(−T/3) bounds the sum by

    10⁵ ∑_{k≥0} x^(2^k) ≤ 10⁵ x/(1−x) < 2·10⁵ x.

After division by δ the total is bounded by
3·10⁵ exp(−2T/15)+3 exp(−T/20)<1/2. This proves abundance at
the new destination and rules out 1. Strict decrease forces
termination, including the possibility of zero steps. At the
base case e(v)<exp((3−15000)T)<δ/2, a contradiction.

## Lines 134–161 — Consequences

The identity E(rM)=rE(M)+σ(C) holds also at exponent zero.
The least prime of rM is at least P, so the result for rM
implies r^(a+1)>exp(T/5). Here T/5>P. For an exact power p^a
in N satisfying the power cutoff, E<C/p and (p+2)/p<2.
Under log Q≤T the relative bound supplies e(N)<4/P and the
base case gives E<Q³. Now (p+2)E<2 exp(4T)<2C independently
of a. [Rigid213.rigid](Rigid213.lean) uses exponent a+1 in
its own notation, so its zero case corresponds to exponent one
in the paper. The two floors and E<D(C) follow. The identity
pE(N/p)=E−σ(C)<0 uses signed excess. Divisibility monotonicity
then gives strict deficiency at every proper divisor.

For the [finite separation](cluster230.md) application, narrowness
would imply w+1<√(p/18)<.01p. To check its constants, shift the
linear primes by one. The ordered shifts majorize consecutive
points of the same mean because their gaps are at least one.
For f(t)=log(t/(t−1)), half the second derivative lies between
.96/p³ and 1.01/p³ throughout the hull. Subtracting the matching
quadratics bounds the scaled log correction p³Δ between
.96V−1.001h and 1.01V, where h counts nonlinear powers and V
is the variance excess in unnormalized sums. Each nonlinear
log correction costs at most p^(−3)/(1−p^(−3)).
The pairwise lower bound for V is

    ∑_{k=1}^{j−1}(j−k)((2k−1)²−k²)/j
       = (j−1)(j−2)(3j+1)/12.

For j≥4 this gives p³Δ/j³≥.96·.75·.5/4−1.001/16>.01.
For j=3 the adjacent gaps sum to at least three, giving V≥8/3
if h≤2 and V≥6 if h=3. Both suffice. The consecutive product
telescopes to the comparison in cluster230.md. Above its critical
mean the mean gap is at least 1/(2jD), so the log decrease exceeds
.49/(Dp²), whereas Δ≤1.01j(w+1)²/p³<1.01/(6Dp²). This precludes
abundance. At or below the critical mean, E/N≥2Δ>j³/(50p³).
The stated cutoff makes this at least δ, impossible even at
equality. The application needs no failed-prefix assumption.

## Lines 17–20 — Separate sharper threshold

I also checked the independent [exp(110) argument](threshold231.md)
used for the sharper Q^(4/5) conclusion. For a=log P≥110 and
e=log E≥88 the endpoint errors apply even at E^.435>286.
At the worst endpoints the three losses are below .0394, .3977
and .1943. For the tight third comparison the logarithm's argument
is below 1.21352, its logarithm below .1936, and the remaining
terms total less than .00069. The failed dyads cost less than
.001045/.04073 + 80·.01228/114.4 < .0343. Subtraction from
log 2−1/(P−1) leaves more than .027. The excluded transition
range forces the claimed two alternatives for X.

The shifted labels are in [0,X) even for nonintegral X. The seed
deletes at most 2R² labels, with X/R≤X^.94/4. Phase keys number
at most X/R+dg<2X/R<3n/4. Each collision produces a nonzero
quotient gap divisible by g and below Rg. The progression doubles
its guaranteed increment count after R trades. Once its span
reaches X, the extreme trades fit and gain at least 3n/4−d≥n/2.
The commitment estimate uses 16·4.01/.99<65 and
(12·114.4+21)exp(−.06·114.4)<2, with the latter decreasing.
Thus fewer than n/4 primes are used, validating the supply at
each step. For the lift, subtracting the representative in the
needed residue from any target in [c+dM,c+dw] lands within
the progression. The lower loss is bounded by the pair mass
plus dM, hence by 2X times the commitment count. The upper loss
is bounded by the committed mass. Rounding 140X^1.12 upward
still gives L≤150X^1.12.

In the high range .0592·88>log 150 and .0088·88>log(1/.9).
In the low range .0778·88>log 450, so the scaled copy starts
below E and its span exceeds 4X² and 2B. The above exchange
works with n/16≥3+P/log X, using n≥40P/log X−1 when
P/log X>5 and n≥.99X^.94 otherwise. The stop mass .027N
exceeds 2E when e(N)≤.01. Run 231 independently supplies this
last condition under the stronger least-prime threshold. The
separate minimal-divisor proof also works since both the minimal
divisor and its one-prime extension have index below 2.01 and
the retained cofactor has log size greater than P. For the
alternative E≤exp(P) branch, J≤2+P/log X≤n/8. The reserved prime
ensures properness of all added products, the same binomial
monotonicity pays successive degrees and X^J≥2E finishes.
The additional cube thresholds in that note are independent
of the Run 231 conclusions.

## Lines 163–178 — Formal scope

[Prime231.primitive](Prime231.lean) explicitly takes the
[End230.exclude](End230.lean) payment disjunction with the
unscaled prime set and radius L. The cofactor argument keeps
at least 20R²−1≥12 primes, giving C≥(R+1)^12>(R³+2)L.
The deletion argument does not require p≤R³. The floor argument
does require that cap to convert E<L into (p+2)E<2C. The
scaled-copy payment proof and analytic descent above remain
written mathematics. No inference concerning unrestricted
existence or rank follows from this review.
