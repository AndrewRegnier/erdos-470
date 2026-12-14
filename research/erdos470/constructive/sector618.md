# One remaining case at rank seven

Subject to [threecases.md](threecases.md) and its prerequisites, an odd
weird number N with at most seven distinct prime factors must have exactly
seven, its three smallest prime factors must be **3, 5, 17**, and
**σ(N) = 2N + 2**. The remaining implication is necessary only. The
existence question at rank seven and for unrestricted N remains open.

The new computer-assisted exclusion concerns the two rows with first
primes 3,7,13,19 and E = σ(N)−2N in {6,18}. Both traversals finished
with no candidate. No size or exponent cutoff is assumed. There is no
Lean certificate. The two implementations use different prefix splits,
prime generators and lattice selectors. They share GMP, mathematical
bounds, parts of the interval code, and the earlier reductions.

## Why the joint search works

By the inputs all proper divisors are deficient and the first four
powers are at least 9,7,13,19. Use the exponent boxes in
[squareclosure.md](squareclosure.md). A slot (p,w,j) denotes w=p^a
fixed for j=0, otherwise allowing w times any nonnegative power of p^j.
Let n,s be the minimum product and divisor sum, d=2n−s, F the product
of fixed local sums, and U/V the upper index obtained by saturating
open slots. Write g=2V−U. Any gcd required to divide E must divide
18. Every necessary upper bound on minimum excess can use 18. In
particular a lower bound on a linear last prime can use (s−18)/d.
Every fresh prime is greater than 19, so cannot divide F at a solution.
The primary may advance a failing minimum and restrict an open slot
to even exponents if gcd(2n,F(p+1)) does not divide 18. The replay
advances one power at a time.

A nondeficient minimum is tested for both equalities at full support
and has no possible strict extension by the deficiency assumption.
The primary's single-open-power equation tries both right sides
F+E(p−1). For a fixed five-prime prefix the terminal determinant bound
in [seven.md](seven.md) increases with E, so 18 suffices for the bound.
Both the linear and the repeated last prime are then tested with 6
and 18 separately. The replay uses exponent splitting instead. The
single-target residue lock is disabled. Neither traversal uses the
earlier census caps 50 and 91.

## Accounting for every interval

At a two-prime enumeration visit write l,h for the inclusive limits on
the sixth prime q. The primary uses q>s/d and q<1+2U/g, the replay
uses q>s/d and q<4V/g. Both impose prime order. The two prefix programs
emit each box with its slot data before pair enumeration. The first
range is traversed directly with the same prefix code, using the visit
number modulo 5 or 4. The ticket count in each part agrees with the
corresponding stream. A pair descendant has at most one fresh prime,
so results cannot affect subsequent ticket assignment. The other two
ranges use the emitted boxes in stream order. integrity618.py rereads
both complete streams and checks each split line byte for byte.

| Upper endpoint h | Primary boxes | Replay boxes |
|---|---:|---:|
| h < 2^23 | 6,057,218 | 5,645,978 |
| 2^23 ≤ h < 2^31 | 666,278 | 647,220 |
| 2^31 ≤ h | 4,937 | 4,840 |
| Total | 6,728,433 | 6,298,038 |

[Input reconciliation](sector/integrity.log) gives 47,131,060,983,085
and 45,936,654,918,588 integer positions, respectively, counting
multiplicity. These are search costs, not counts of possible N. In
each stream exactly four large boxes have the first four powers fixed
to 3^9 7^3 13^6 19² and fifth prime 1251247. All positive exponents
there were handled in both implementations in threecases.md. Their
widths are included once in the census totals. All other large boxes
have individual completion records keyed by zero-based row ID.

[Final checks](sector/verified.log) cover all 9 small partitions, all
128 medium batches, and 4,933 + 4,836 new large-box records. The summed
node counters are 405,884,014 primary and 1,473,364,673 replay, including
repeated prefix visits. Solver counters total about 16.34 CPU hours,
excluding preparation, the earlier prefix, controls and timing trials.
The local phase used 12 CPU slots and took about 96 minutes including
implementation. Some late shards used idle slots to finish their far
ends. Only atomically published completion records count.

## Pair predicates

Use the outward enclosure proved in [fourrows.md](fourrows.md) and
[threecases.md](threecases.md). For q above the rounded upper radius,
let X=q+1 for a linear q and q otherwise, and Y be the analogous
coordinate for the last prime. With A≤2n/d and B≥2V/g, we need

    A(X−1)/(X−A+δ) ≤ Y + C/q,     Y ≤ B(X−1)/(X−B),

where δ is zero or larger for a linear power and at least 1/q for
a repeated power. The minimum inserted deficiency D is at least d.
The errors before multiplication by q are bounded by 18/d for
linear Y and (1+18/D)/(q+1) for repeated Y. Consequently
C=2+floor(18h/d) suffices. Small scans use C=2 if d≥18h, or use
the looser 19/min(q,d) error or retain the candidate. Uncertain
floating-point proposals survive unless the upper integer bound is
certified by exact multiplication.

* Below 2^23 the programs use the small sieves and two-power tests
  from the preceding reductions. Small intervals can go directly to
  exact arithmetic.
* Below 2^31 the medium programs independently sieve, using an odd
  bit array or a segmented prime vector. The scale is 2^32.
* From 2^31 through h<2^36 the programs use a common four-GiB prime
  table. dualsieve.cpp first generates it with trial-divided base
  primes and persistent marking positions. A separate segmented byte
  sieve with independently generated base primes verifies every odd
  entry. Both counted 2,874,398,514 odd primes below 2^36. See the
  [first run](sector/sieve.log), [replay](sector/resieve.log) and
  [digest](sector/sieve.sha256). The coarse scale is 2^27 with
  q>2^30, so one grid unit suffices for the repeated correction.
  Surviving primes get a second test at scale 2^44.
* At h≥2^36 the continued-fraction and Euclidean strip selectors in
  threecases.md use scales 2^42 and 2^44. Here h<2^39, and the
  maximum difference between the exact upper and lower radii was
  below 2.1·10^−10 (rangecheck.py). These checks use the same product
  guards as the previous calculation. In the coarse medium and wide
  tests q times the scale is below 2^63, and the proposed integer is
  below 2^62. The fine test uses an explicit overflow guard.

After the medium and wide filters, test q at exponents 1, 2 and ≥3
separately. For a fixed exponent e use the exact local index. For
the last class use exponent three for the minimum and q/(q−1) for
the upper index. For each class with minimum sum S and deficiency
D>0 and upper index J/K, retain it if G=2K−J≤0. Otherwise the largest
possible linear last prime is bounded by t=floor((J−1)/G), and the
largest repeated prime by t+1. Apply S−Dt≤18 for linear and
r>S/D, S+r(S−Dr)≤18 at r=t+1 for repeated, with the prime-order
tests. These expressions decrease over the required ranges. Any
survivor returns to the full exponent traversal, starting q at one.

[Controls](sector/controls.log) forced 62,498 exact equalities across
48 strata of range, excess and exponent type. Both selectors retained
12,228 forced strip hits each. These test the predicates on synthetic
products and sums without asserting that the sums come from actual
factorizations.

## Cost of the remaining 3,5,17 case

This is a timing experiment, separate from the exclusions. The earlier
12,461 billion-wide boxes have total width 1,051,038,668,458,234.
A direct sample of the far chord filters projected roughly 44 hours
on 12 cores. Uncertainty in earlier powers dominates the number of
survivors. A hypothetical single-bin control reduced the Euclidean
sample from 235,424,104 survivors to 13,888.

A realizable refinement uses β=2V/g. Moving a set of open powers
from saturation to their minima reduces the radius by at most

    β(β−1) ∑ 1/p^(a+1).

Indeed the index loses a relative fraction at most the sum by the
product inequality. Substitution in the rational radius formula gives
the bound. Split each earlier progression into individual powers
and one remaining tail so each of k open slots contributes at most
1/(kD). Each final box then has width in radius at most 1/D, also
checked by integer cross multiplication. At D=10^6 this gives 64,325
boxes and 1,483,974,501,050,075 positions. The [sample](sector/splittrial-1000000.log)
had 70,204 Euclidean survivors. The two timings were 15.65 and 10.95
CPU seconds with a stride of 32,768 local chord lengths. Scaling by
that stride and dividing by 12 gives **about 20 hours for far filtering**
under ideal parallelism. This is neither a completion time nor a rigorous
lower bound. Sampling, changing chord lengths and hardware load affect
the estimate. Near-pole sieving, exact survivor tests, and intervals
below the extraction threshold are additional work. No new exclusion
for the 3,5,17 case is inferred from these timings.

## Reproduction and evidence

Run from the constructive directory in a fresh research copy with an
empty sector directory and the GMP setup in squareclosure.md. Use
64-bit unsigned long, 128-bit integer support, Python 3 and enabled
assertions. Retain the earlier phase2 inputs and verified results.
The temporary sieve can be regenerated from its digest and both
program modes. The commands below assume the default build directory.

~~~sh
set -eu
mkdir -p sector
python3 sector.py
python3 tierinput.py >sector/split.log
python3 small618.py
python3 largegen.py
python3 medgen.py
python3 widegen.py
python3 rangecheck.py
python3 control618.py >sector/controls.log
clang++ -O3 -std=c++17 dualsieve.cpp -o /tmp/r7build/dualsieve
/tmp/r7build/dualsieve 0 /tmp/r7build/sieve36 >sector/sieve.log
/tmp/r7build/dualsieve 1 /tmp/r7build/sieve36 >sector/resieve.log
shasum -a 256 /tmp/r7build/sieve36 >sector/sieve.sha256
python3 runtier.py smallmain618 5
python3 runtier.py smallcheck618 4
python3 bigjobs.py main618 8 0 >sector/bigmain0.log
python3 bigjobs.py check618 8 0 >sector/bigcheck0.log
python3 medjobs.py main618 0 8 >sector/medmain0.log
python3 sectorpool.py >sector/pool.log
python3 verifysector.py --final >sector/verified.log
python3 integrity618.py >sector/integrity.log
~~~

The above ordering is sufficient. The original run overlapped launch
groups. switchwide.py routed later calls of already running drivers
to the wide solver once the table was verified. The current bigjobs.py
already makes this selection. trialwide.py, assistwide.py and endwide.py
were runtime optimizations. The checkers validate the expected solver
record format at each endpoint and require exactly the expected IDs.
For the optional benchmarks, run forecast.py, forecast_tight.py,
pairedtiming.py, prefixcost.py, and splittrial.py with arguments
1000000 32768. These programs use sampling and must never supply
exclusion evidence.

Verify the archived files with python3 manifest618.py --check or
shasum -a 256 -c sector618.sha256. Timings will differ on a fresh run.
