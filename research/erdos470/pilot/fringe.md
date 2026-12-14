# Odd multiples with unrestricted tail exponents

For example, suppose an odd weird integer has 3, 13, 29, 47 and 61
each to at least the second power, with the exponents of 3, 13, 47
and 61 congruent to 2 modulo **3**. It must have at least
**1,131,929 further distinct prime factors**. There is no size bound,
square assumption or restriction on the other exponents.

More generally [fringe.py](fringe.py) gives 2,823 sufficient sets
of hypotheses across 169 of the [379 seeds](squareall.md).
They overlap. Use any entry in [the table](fringe-data.json).
All seed primes L must occur to exponent at least two. Only those in
the chosen forced list F must have exponent 2 mod 3. In 124 seeds a
single forced base suffices for some bound. This is an ordinary proof
with finite checks, unverified in Lean.

## An interval with two shifts

Put m=∏_{p in L} p² and g=gcd(m,∏_{p in F}(1+p+p²)).
At any prefix b containing the full seed powers and full powers
of any selected outside primes, g divides both b and σ(b), by
geometric series. Write T=σ(b)−b and W=T−2c+1.

At m the program merges exact proper-divisor subset sums. Their
runs have at least two elements, consecutive attained values differ
by at most G, and the central run is [c,T−c]. All multiples of g
below c occur. We have 4≤G≤16, c≤400, W≥2m/5,
m>25,000,000 and m>7000(g+800). Raising seed exponents preserves
the central interval with updated T by the scaled list test of
[squareanchors](squareanchors.md), checked afresh here. This test
works one exponent at a time. W/b cannot decrease. Keep just the
original low sums below c, the central interval and their reflected
high sums, ignoring any extra sums. This template retains the run
and gap bounds. A nondeficient prefix then represents its excess
T−b, since this is a multiple of g and ≤T−c. Taking complements
and scaling settles all multiples.

For a deficient b adjoin a fresh prime q to any positive power if

    Gq ≤ W    or    (Gq ≤ b+W and b−q ≤ W).

This extends the [two-shift argument](../deficient_perfect_anchor.md).
Indeed at each exponent step the proper divisors consist of the
divisors of b and q times the previous proper divisors. Thus each
attained high digit y supplies an interval of width W starting at
c+qy and another shifted by b. In the first case unshifted intervals
join throughout and the shifted copy overlaps since qT≥b. In the
second case q≤(b+W)/4≤W and q<b. Two successive digits give
offsets 0,q,b,b+q, so the intervals join within every run. Between
runs the jump from the last shifted start to the next unshifted start
is at most Gq−b≤W. This gives the updated central interval. The
fringes persist by inclusion and reflection as before.

## Counting after failure

Use increasing order outside L. At the first failed step let k count
remaining distinct primes including q, and D=b−T. Then g divides D,
0<D<b. Abundance forces Dq<2bk by saturation and the union bound
on the reciprocal product. Since q>W/G≥b/40, we have k>D/80.
If b−q>W then D>q−799>b/40−799>20g, giving k>g/G.

Otherwise Gq>2b−D−2c+1. Put A=2c−1+2G≤831.
For D<3A the first bound gives

    kG > D − D(D+2c−1)/(2b) > D−1,

since 2493(2493+799)<50,000,000. Thus kG≥g.
For D≥3A use the spacing of distinct odd numbers. Squaring the
reciprocal product gives

    ((2b−D)/(2b))² > ∏(1−1/r)² ≥ (q−2)/(q+2k−2),

where r runs over remaining primes. The last bound telescopes using
r≥q+2i from i=0 and (1−1/r)²>1−2/r. Rearranging gives

    kG > D (2b−D−A)(4b−D)/(2(2b−D)²) ≥ D.

Indeed the numerator factor minus the denominator is
D(2b−D)−A(4b−D)≥0 since 4b−D≤3(2b−D).
Thus in every case at least ceil(g/G) primes remain. In the example
g=5,659,641 and G=5. Arbitrarily long tails after failure and
numbers lacking these seed conditions remain open.

Replay with python-flint and assertions enabled via python3 -B fringe.py.
Support generation and the interval merge are shared with the square work.
