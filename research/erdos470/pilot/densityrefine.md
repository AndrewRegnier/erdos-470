# Upper density below 0.01251% among odd integers

Let W(X) count odd weird numbers through X. Using the existing
[61-smooth exclusion](../smooth_odd.py) and [ordered moments](../progression_density.md),
the refined bound is

    limsup W(X)/X ≤ 625408935371 / 10^16.

Among odd integers the corresponding upper percentage is
0.01250817870742%. This is an asymptotic upper bound. It gives no
positive lower bound, no finite cutoff and no probability that the
problem has been solved. The [multiplier argument](../density.md)
shows that even one odd weird number forces positive lower density.
A bound tending to zero would therefore settle nonexistence. This
fixed estimate does not.

## Estimator

For a cutoff Q≥61 let μ(Q) bound the sum of 1/p² over primes p>Q.
Use all primes through one million, rounding each term upward to units
of 10^−16, plus 1/1000000 by integrating the remaining integer tail.
For a deficient prefix of index A put δ=1−A/2. Starting at 1, multiply
by μ(Q)/(δ−i/(Q+1)) for i=0,1,... while the denominator exceeds μ(Q).
Call this score g(A,Q). By the ordered distinct-prime moment argument
linked above this bounds the fraction reaching abundance under the
remaining unrestricted valuations above Q. It is increasing in A
in the weak sense, being the minimum over admissible stopping depths.

Integrate g(A,61) over the exact 61-smooth parts of odd integers,
setting it to zero at A≥2 by the earlier exclusion. We reuse the
valuation-box algorithm in smooth_density.py at 10^−16 precision.
It starts at weight 1/2. For each free prime at current minimum
exponent a, fix a or increase its minimum, with conditional weights
(p−1)/p and 1/p. Exact and saturated factors bound A. A box straddling
2 is charged fully for the upper sum. With 100000 splits the upper
sum is 4350365855855 units. The earlier smooth theorem is an input,
not independently re-proved here.

## Replacing contributions at exact cores

For each selected odd 61-smooth m≤1000000, write s=σ(m)<2m.
Its weight is ∏_{p≤61}(1−1/p)/m, including prime 2. Its exact
integrand is known. The visit recursion may stop at any nondeficient
divisor, since its multiples cannot be deficient. Selection thresholds
merely skip corrections. A score computation below one unit may
stop with one unit as an upper bound. In particular the original
score is evaluated exactly on every selected core, since selection
requires it to exceed 10^−6.

Starting above 61, exclude consecutive primes p as long as
s−(2m−s)p is a subset sum of divisors of m. This is the excess
of mp, hence complementing and scaling excludes every multiple.
The cutoff Q is capped at 5000 and the test may be skipped for
large weights. Multiply the survival factors (1−1/p) for all
excluded primes and apply the score above Q.

Then split on the least prime p above Q, through a variable endpoint
bounded by min(5000, floor(6m/(2m−s))). At each step, relative to
survivors, charge 1/p² for exponent at least two and (p−1)/p²
times a conditional bound for exact exponent one. The latter is one
if mp is nondeficient. Otherwise apply the same consecutive-prime
exclusion and score to mp starting above p. Charge the no-prime
remainder by the original core's score above the endpoint times
the survival product. Each split is exhaustive by CRT, so taking the
best upper bound, including the original estimate, is valid.

Subtract the weighted gain rounded down separately per core, with
head charges rounded up. These events are disjoint. The 1589 selected
cores save 3724956920484 units, giving the stated bound.

## Replay

From this directory with python-flint and assertions enabled run

    python3 -B densityrefine.py 1000000
    python3 -B densityaudit.py

[Main run](densitymillion.log) · [Audit](densityaudit.log).
The audit reuses the score and traversal but checks the 33056 prime
exclusions in 666 layers with merged intervals instead of bitsets,
recomputes their survival products and checks the total saving.
This computer-assisted result has no Lean verification.
