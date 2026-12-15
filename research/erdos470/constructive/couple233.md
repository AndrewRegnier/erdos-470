# Run 233 — When high abundancy must already occur at small primes

Let N be weird, even or odd, and m its part on primes below y=440000,
including their full powers. Write I(v)=σ(v)/v and E(v)=σ(v)−2v.
This written argument gives two reductions.

* If m is deficient then **I(N)<3**.
* If I(m)≤5/2 then **I(N)<4**.

Thus a counterexample to the first bound must have a weird divisor
supported below y. For the second it needs such a divisor of index
above 5/2. These conclusions allow arbitrarily many prime powers
above y. They handle both seed examples in [the replay](replay233.md).
They leave the case N=m open.

## A smaller prime block with explicit constants

Fix X≥10⁷ in the grid 10⁷·2^j for integers j≥0. Suppose at least
7X^(2/3) distinct primes in [X,2X) divide v. Reserve one of them, b,
and choose n=⌈6.99X^(2/3)⌉ others. Put R=X/n. Then R≥30,
n≥340R² and log X≤0.54R. The last bound follows from
R≥X^(1/3)/7 and monotonicity of (log X)/X^(1/3).
We sharpen the construction of [Run 228](elementary228.md).

Pair adjacent primes in sorted order. Fewer than n/4 gaps exceed 4R
since the disjoint gaps sum to less than X. At most 2R even positive
gap values remain, so one gap d≤4R occurs on at least
(n/4−1)/(2R)>40R pairs. Use ⌈8R⌉ of them. Taking one endpoint
per pair gives a progression of step d and span W≥8Rd.

While W<X, partition [X,2X) into at most 2X/W bins of width at most W,
and subdivide by residue modulo d. With at least n/2 unused primes
some cell contains at least W/(4Rd)≥2 primes. Its extremes give a
fresh difference divisible by d, at most W and at least W/(8R).
Choosing one endpoint extends the progression by that difference,
since the two translates overlap or abut in steps of d. This stage
takes at most 1+(8R+1)log X trades by log(1+x)≥x/(1+x).

Once W≥X, continue to W≥(2d+4)X using the extreme primes in a most
populous unused residue class. Each gain is at least n/2−d≥n/3
and at most X. This takes at most 1+3(2d+4)R trades. Including the
initial pairs, the total is below 31R² by R≥30 and log X≤0.54R.
Thus the assumed n/2 reserve holds throughout by induction.

Choose d−1 more unused primes. Their subset sums meet every residue
modulo d, since each prime is a unit and translation by a generator
enlarges the union with any nonempty proper set. If the progression
starts at a, all integers from a+2dX to a+W are now covered. The
chosen residue costs at most 2dX. Append all unused primes by overlap.
For total prime sum U, both endpoint losses are at most the mass of
the committed digits plus 2dX, at most (124R²+4d)X < .4U.
Consequently the n primes cover [L,U−L] for some L<.4U.
Here the right loss is bounded because the last progression term is
nonnegative and the unused digits extend the right endpoint by their sum.

Append the disjoint copy scaled by b as in [Run 232](bound232.md).
The original span exceeds 2X, so this yields radius B=(1+b)L<X³,
span greater than 4X² and greater than .2 times the digit mass.
The bound on B follows from U<2nX, b<2X and X≥10⁷.

## Descent with a fixed small part

Assume a counterexample in either case. Start with v=N. In each step
keep full prime powers. If there is a qualifying dyad as above, take
the **last** one and discard all primes ≥2X. If none exists discard
everything ≥y and stop. Over all steps the total log-index cost of
these discards is less than

    log(log(10⁷)/log y) + 1/(2 log² y) + 1/(2 log²(10⁷))
      + 1/y + 1/(y−1) + 7·(10⁷)^(−1/3)/(1−2^(−1/3)) < .379.

Indeed [Rosser–Schoenfeld](threshold230.md) handles [y,10⁷).
Each discarded dyad contributes at most 7X^(−1/3) in reciprocal
mass and is charged only once, even if an earlier cut truncated it.
The term 1/(y−1) pays all Euler corrections. Other cuts will cost
less than .001 in total log index. Thus every retained v has index
above 3 exp(−.38)>2.05 or 4 exp(−.38)>2.73 respectively, including
at any proposed terminal step. Stopping with m is impossible.

For a retained block, v≥X^n, so E(v)>B. The divisor v is itself weird
by scaling. Process unused proper digits in order, preserving radius B.
As in [the exchange argument](bound232.md), any z≥4X² with u=v/z≥X
has enough earlier mass. Explicitly, when at least n/2 selected primes
are absent from z, take a factor of z first crossing 4X², hence below
8X³. Replace it by each pair of absent primes. Otherwise take a factor
of u first crossing X, hence below 2X², and replace each pair of present
primes by it if the factor is below X², or each triple otherwise.
Each image is a distinct smaller divisor at least z/(8X).
Their total exceeds 10z since binom(⌊n/2⌋,2)>80X. The span stays
above .2 times the current mass, so these payments fit.

Exhaustion or accumulated mass A≥E(v)+B would represent E(v) and
then v by complementation. A first failed digit z=v/u therefore has

    1<u<X,    A<z+2B,    A<E(v)+B,    A≥vn/(2X).

The last bound counts v/s for the selected primes s. Hence u<3X/n<√X.
For J(u)=∑_{d|v,d≤u}1/d all complements of divisors above u are
already counted, giving I(v)≤J(u)+A/v.

If u<y and m is deficient, J(u)≤I(m)≤2−1/m. This gives
A≥E(v)+v/m>E(v)+B since v/m≥X^n. In the second case, if 5≤u<y,
then I(v)<2.5+1/5+2B/v<2.73. For u=2,3,4 the harmonic sum
through u plus 1/u is at most 7/3, again impossible.

Otherwise retain the part v′ on primes ≤u, preserving m. The index
loss is at most A/v<2/u since all discarded divisors exceed u.
This also bounds the log-index loss as I(v′)≥1. Successive such u
decrease at least by square roots, since the next block starts at
X′≤u. Summing backwards costs at most 4/y<.001, including for
any partial descent. This justifies the budget before each next step.
Strict decrease proves the claims.
