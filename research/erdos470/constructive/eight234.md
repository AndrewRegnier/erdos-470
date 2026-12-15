# Run 234 — A bound below eight for either parity

Write m for the full part of a weird N on primes below y=440000.
We obtain **I(N)<7.2 for odd N and I(N)<8 for all N**, where
I=σ/id. The odd case uses the twice-implemented [5.45 certificate](replay233.md).
The even case uses a [new finite search](even234.py), currently with
one implementation. The tightened analytic argument below awaits review.
For a deduction using the previous block constants see [bound234.md](bound234.md).

## Reducing the total log-index cost below .270

Use [the audited descent](couple233.md) with grid X=2·10⁶·2^j and
qualifying count 4X^(2/3). We give details of the changes, including
the loss at the two ends of the interval.

Reserve one prime b and take n=⌈3.99X^(2/3)⌉ others in [X,2X).
This fits since .01X^(2/3)>2. For R=X/n,

    R≥X^(1/3)/4>31,    n≥63R²,    log X≤.47R.

The last inequality follows at the left endpoint and then by monotonicity
of (log X)/X^(1/3). Consider **all** n−1 adjacent gaps in order.
Fewer than n/2 exceed 2R. Among the at most R even gap values remaining,
some d occurs at least (n/2−1)/R times. Taking alternate occurrences
gives at least (n/2−1)/(2R)>15R disjoint pairs. Choose ⌈8R⌉.
Their one-endpoint sums form a progression of step d and span W≥8Rd.

While W<X, the same bin and residue argument as in Run 233 gives
a new disjoint pair increasing W by at least W/(8R) and at most W.
Indeed one cell contains at least W/(4Rd)≥2 unused primes when at
least n/2 remain. This costs at most 1+(8R+1)log X trades.
Once W≥X, the most populous class modulo d gives a difference
at least n/2−d≥.49n and below X. To reach (2d+4)X costs at most
1+(2d+4)R/.49 additional trades. The total including the seed is below

    8R+3+(8R+1)·.47R+(4R+4)R/.49 < 13R².

Thus fewer than 26R² primes have been spent, validating the reserve
throughout. As before, d−1 unused primes supply all residues by subset
sums, since each generates the cyclic group. If the progression starts
at a, this fills [a+2dX,a+W] and all remaining primes can be appended.

The essential saving is that each pair contributes only its **smaller**
endpoint to each loss. In fact the sum of all traded digits is exactly
2a+W. If the pool has mass H≤2dX, then the two losses before appending
are a+2dX and a+H. Both are below (26R²+4R)X<.42U for total prime
mass U≥nX. Appending keeps those losses. Use the larger loss L and
then the disjoint copy scaled by b. The span is greater than .16
times the digit mass and exceeds 4X². The loss B=(1+b)L<X³ since
U<2nX and X≥2·10⁶.

After removing higher nonqualifying dyads all primes are below 2X.
The [same two- or three-factor exchanges](couple233.md) apply, since
binom(⌊n/2⌋,2)>80X already at this threshold (use n≥3.99X^(2/3)).
Thus earlier digit mass exceeds 10z whenever z≥4X² and u=v/z≥X.
The relative span .16 suffices. At a failed digit u<3X/n<√X
by A≥vn/(2X), A<z+2B and v≥X^n. In particular the small cut error
2B/v is below 10⁻⁶.

For X₀=2·10⁶, the log cost of all discards above the last qualifying
block and the terminal discard is at most

    log(log X₀/log y) + 1/(2 log² y) + 1/(2 log² X₀)
      + 1/y + 1/(y−1) + 4X₀^(−1/3)/(1−2^(−1/3)) < .2695.

For example, use 12.99453<log y<12.99454,
14.50865<log X₀<14.50866, X₀^(1/3)>125.992 and 2^(−1/3)<.793701.
As in [the audit](audit234.md), each discarded dyad is charged once
and all cuts u≥y together cost <4/y. Thus every partial cost is <.270.

## Even small-prime certificate

For a=v₂(N)≥1 no odd prime p≤2^(a+1)−1 can occur. Otherwise
the proper digits p,2p,…,2^(a−1)p of 2^a p together with the binary
expansion of p represent 2^a p, and the representation scales.

Run `python3 even234.py 605`. The [serial WSL log](even234.log)
records 15,029 nodes for a=1 through 5. For a≥6 the saturated product
on eligible odd primes below y is at most 2.635643361125573168,
and the contribution from 2 is below two. This proves **I(m)<6.05**
once the following finite test is accounted for.

For fixed a, enumerate eligible odd support in increasing order.
At a prefix with odd radical r keep the actual test divisor M=2^a r,
its divisor sum s, and the rational upper index
I(2^a)∏_{p|r} p/(p−1). Bound any continuation by multiplying by
the saturated suffix, rounded up at every step in units of 10⁻¹⁸.
A failed threshold test of that upper bound ends all later siblings.
Reaching the threshold without a represented divisor aborts the run.
Depth and node guards also abort. No cap is counted as an exclusion.

The only other pruning is an actual representation of M. For proper
mass R=s−M the script certifies an interval [L,R−L] as in
[Run 232](run232.md). The bitset tests the lower half by reflection,
then a suffix minimum verifies that each remaining digit fits. The
bitset cap only declines a certificate. If pL≤R−2L+1 and pR≥M the
window propagates to Mp. Indeed scaled proper sums have gaps ≤pL
using 0, the interval and R. Translating the unscaled interval by
these sums fills through (p+1)R−L, and the extra digit M fits.
Only when M≥L and R−M≥L is that branch pruned. This argument
allows every odd exponent because M always divides the original N.

## Conclusion

For T=7.2 in the odd case and T=8 in the even case, suppose I(N)≥T.
Every retained divisor in the descent then has index above T exp(−.270),
which exceeds 5.49 and 6.10 respectively (exp(.270)<1.31).
In particular it is weird and its excess exceeds the block loss.
A terminal discard to m contradicts I(m)<5.45 or I(m)<6.05.
A failed cut u<y gives index below

    ∑_{d|m, d≤u} 1/d + 1/u + 10⁻⁶.

For u≥100 this is below I(m)+.010001. For u<100 it is below 5.32
by H₁₀₀≤25/12+log 25 and monotonicity of H_u+1/u.
Both are impossible. Every other step strictly decreases the divisor,
proving the claimed bounds. The odd targets 3 and 4 remain open.
