# Run 234 — Independent audit of the Run 233 coupling argument

**Verdict.** Both strict inequalities in [couple233.md](couple233.md)
pass. This is a written proof review, using the reciprocal-prime
estimate quoted in [threshold230.md](threshold230.md) as an external
input. Neither parity nor a restriction on prime exponents is needed.

## The reserve and progression

Write w=X^(1/3)>215. The rounding slack .01w²>2 pays for both
the ceiling and b. Hence w/7≤R≤w/6.99 and n/R²≥6.99³>340.
At X=10⁷ we have 7 log X<7·16.119<.54·215, and log X/w
decreases thereafter.

There are floor(n/2) disjoint adjacent pairs. After discarding the
large gaps, more than n/4−1 pairs survive. The gaps are positive
and even, so some gap occurs more than 42R times by n≥340R²
and R≥30. Only the pairs actually selected consume primes.
A progression from k equal gaps has k+1 terms by independently
choosing the larger member in any number of pairs.

When W<X, ceiling(X/W)≤2X/W, so a cell has size
r≥W/(4Rd)≥2. Its extreme difference is at least
(r−1)d≥rd/2≥W/(8R). Its upper bound W makes the two translates
overlap on the same lattice. Thus before the final trade at this
stage the growth factor is at least (1+1/(8R)) per trade,
giving the asserted count. At W≥X, a largest residue class
has spread at least (n/(2d)−1)d≥n/3 and less than X.
The total number of pairs, including ceilings, is at most

    8R+1 + 1+(8R+1)·.54R + 1+3(2d+4)R
    ≤ 28.32R²+20.54R+3 < 31R².

This bound applies to any initial sequence through its last
successful choice. A first drop below n/2 unused primes is
impossible since fewer than 62R² primes have then been consumed.
There is ample room for d−1 additional primes.

## Endpoints and two copies

Every residue digit is prime and exceeds d. Translation by that
digit cycles through the entire residue group, so a nonempty
proper subset grows after union with its translate. Starting at
{0} suffices. For a target in [a+2dX,a+W], choose the residue
sum congruent to the target minus a. Its cost is below 2dX,
so subtraction lands on the progression. The interval has span
at least (2d+4)X−2dX>2X. Each remaining prime extends it.

If C is the mass of all committed primes, the endpoint losses
after extension are a+2dX and C−a−W. Both are at most
C+2dX≤(124R²+4d)X<136R²X≤.4U. Taking their maximum as L
gives the symmetric interval. Since U−2L>.2nX>2X>b,
the shifts by b times consecutive integers cover without gaps.
The copies are disjoint by primality, and all digits are proper
since the support contains more than two primes. The combined
span exceeds .2nX²>4X². Also

    B < 3X·.8nX = (2.4/R)X³ < X³.

## Cost of discards

Each grid interval removed by a cut above the last qualifying
block was nonqualifying in the current support. It cannot
contribute to another such cut. A previously truncated interval
is charged only for its remaining primes. At the no-block step
all remaining grid intervals are nonqualifying. The additional
range [y,10⁷) is charged only once. For full powers the log cost
is bounded by the sum of −log(1−1/p), whose correction beyond
1/p is at most 1/(p(p−1)). Summing this correction over integers
from y costs 1/(y−1).

For explicit slack, 12.994<log y and 16.118<log(10⁷)<16.119.
The log ratio is below .2158 since the cubic Taylor lower bound
for exp(.2158) exceeds 16.119/12.994. The two reciprocal-prime
errors are below .00297 and .00193. The endpoint and correction
together cost less than .000005. Using 2^(−1/3)<.794, the grid
cost is below 7/(215·.206)<.1581. The sum is below .378805.
Also exp(.38)<1.463 by summing through degree five and bounding
the remaining series by its first term times 1/(1−.38/7).
Thus 3 exp(−.38)>2.05 and 4 exp(−.38)>2.73.

## Payments and failed digit

After the grid cut all prime factors are below 2X. For a retained
block v≥X^n, so .05v>B and 2B/v<min(1,n/6)/X.
Every abundant divisor inherits weirdness since scaling preserves
distinct proper divisors. If A is the mass of digits already used,
the interval [B,A−B] persists when z≤A−2B+1, and its span
as a fraction of A can only increase.

For an unused z≥4X² with u=v/z≥X, fix the crossing factor t
before varying the replacement product D. In the absent case
4X²≤t<8X³ and X²≤D<4X², so (z/t)D lies in [z/(8X),z)
and divides v since D divides u. In the present case t divides
u and D divides z, so (z/D)t divides v even with common prime
factors. For X≤t<X² use X²≤D<4X², and for X²≤t<2X² use
X³≤D<8X³. Both give the required strict decrease and lower
bound. Each map is injective for fixed t. The smaller of the
available pair and triple counts is at least
binom(floor(n/2),2)>n²/9>80X. All images have already been
counted exactly once, whether as initial digits or earlier
payments. Hence .2A>z.

At exhaustion A=v+E(v). As v>B and E(v)>B, exhaustion or
A≥E(v)+B would represent E(v), and its complement among all
proper divisors would represent v. A first failure must therefore
have 1<u<X. Every selected s has v/s<z. Consequently

    n/(2X) ≤ A/v < 1/u+2B/v < 1/u+n/(6X),

giving u<3X/n<√X. Every divisor above u likewise contributes
its complement, hence I(v)−J(u)≤A/v. This one-sided inequality
also allows initial digits outside the ordered prefix.

## Terminal cases and induction

For u<y every divisor through u divides m. In the deficient case
the integer gap gives A≥E(v)+v/m and v/m≥X^n>B. In the other
case u≥5 gives I(v)<2.5+.2+1/X. For u=2,3,4 the respective
bounds before adding 2B/v are 2, 13/6 and 7/3. All contradict
the relevant retained lower bound.

For u≥y the cut keeps m and deletes only divisors above u.
The loss of index is at most A/v<2/u and dominates the loss
of log index since the new index is at least one. Each next
block has X′≤u, whence u′<√u. Reading any finite sequence of
such cuts backwards bounds its log cost by

    2∑_{j≥0} y^(−2^j) ≤ 2/(y−1) < 4/y.

The estimates apply before testing each new block, including
the proposed terminal discard to m. Thus there is no assumption
of future successful steps in the budget. The cut at u removes
the entire selected block, forcing termination. Reaching m
contradicts its assumed index in either case.

A perfect m is excluded by scaling. Hence a counterexample
requires an abundant weird m, with I(m)>5/2 for the second
claim. The proof supplies no unconditional exclusion of such m.
