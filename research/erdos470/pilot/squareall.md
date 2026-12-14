# No odd weird square through 10^60

Every odd weird number N≤10^60 has even excess. Equivalently,
**no odd weird square lies in that range**, since σ(N) is odd
exactly for squares among odd N. This is a computer-assisted proof
using the earlier [small excess](oddprimegap.md) and [15 and 21](squareanchors.md)
results. It has no Lean verification and makes no priority claim.
It leaves nonsquares, including excess two, open.

There is also a separate result below with no size cutoff, using
the same finite seeds. Its hypotheses restrict prime powers and
the gaps between primes.

## The remaining primes

Put X=10^60. The cases 15|N and 21|N are already excluded.
[squareall.py](squareall.py) starts either with 3 followed by primes
from 11 on, or with no 3 and primes from 5 on. Its recursive rows
function lists possible initial prime sets L in increasing order.
At any internal node the product of the saturated indices p/(p−1)
is at most two, checked directly. Thus the support must grow.
For a proposed next prime q append q and successive primes as long
as their squared product with the previous minimum fits X. The
resulting saturated index bounds the actual index above because
the actual bases are at least as large, coordinate by coordinate.
If it is at most two, or the proposed q cannot fit, stop at q.
All larger starting primes fail the same test. No exponent cutoff
other than size or external support bound is needed.

Stop a branch at a successful seed m=∏_{p∈L}p². With 3 present
there are 97, 150, 93 and 4 seeds of lengths 4 through 7 respectively.
Without 3 there are 35 seeds of length 4. Every m exceeds 25,000,000.

## Why most excesses disappear

As in [the interval proof](squareanchors.md), put T=σ(m)−m.
The subset sums of the proper divisors have maximum consecutive
difference at most 16 and contain [c,T−c] with c≤400 and
width T−2c+1 at least 2m/5. The code first uses a bitset up to
a running divisor total of at least 300,000 or exhaustion, then
tests that each remaining weight fits the current interval and
extends it. The difference bound is checked on the sorted weights
by subtracting the preceding total. Each list of new divisors
for increasing a seed exponent passes the scaled insertion check
of squareanchors. Hence after increasing the seed exponents to
their actual values the same c, width ratio and gap bound hold.
At a subsequent square prefix b, a fresh q≤b/40 satisfies
16q≤2b/5. Thus the same interval persists on adjoining its full
power, by translating at all scales q through that power.

Suppose N were weird. Stop at the first abundant prefix after
the seed exponents have been assigned, adding the other primes
with full powers. Such a prefix must itself be weird, since a
proper-divisor representation scales to every multiple.
Every preceding square prefix is deficient by parity. If a step
failed q≤b/40, with k remaining primes starting at q and
D=2b−σ(b), abundance would give

    Dq < 2kb,    X ≥ b q^(2k).

The first inequality follows from saturation and the product
inequality ∏(1−1/r)≥1−∑1/r. Thus b³<1600X, so b<10^22.
Since b>25,000,000 and q>625,000, k≤4. Hence D<320.
The [deficiency search](fifteen.py) go with ceiling 10^22 and
cap 320 excludes such b. With 3 present, try each positive even
exponent below 48 and 3 through 10 larger bases from 11 on.
Without 3, try 4 through 15 bases from 5 on. The omitted sizes
already exceed the ceiling by the explicit integer tests. The
final-prime identity and all truncation rules are proved in
[squareanchors](squareanchors.md). Only the ceiling and cap change.

So all steps succeed. At the abundant prefix b, the excess
E=σ(b)−2b is below T(b)−c since b>c, and it cannot be
represented by proper divisors. Hence it is a missing seed sum
below c. It is odd and exceeds 31 by [oddprimegap](oddprimegap.md).
This leaves 1,334 seed and excess pairs with 3, and 172 without.

## The remaining exact equations

For each seed prime p, enumerate all positive even powers p^a≤X.
Write h=σ(p^a). Then h divides σ(b) and (2√b)²≡−2E modulo h.
The function local strips primes of E and uses the Jacobi symbol
and individual known primes as necessary tests. Also gcd(m,h)|E.
Take the smallest remaining power for each base as a size lower
bound and saturate all seed bases and the smallest further primes
that fit. This leaves 216 and 38 pairs respectively.

The function extend enumerates compatible powers, requiring
gcd(n,σ(n))|E for each assigned product n. This follows since n
and σ(n) divide b and σ(b) respectively. It uses exact indices for
assigned powers, saturated indices for the remainder and a lower
bound using squares of the remaining seed primes. Then visit in
[fifteen.py](fifteen.py) checks the exact tail, including the
square-root congruence and final prime rule detailed in
[squareanchors](squareanchors.md). Here E<400<m, sufficient for
the same proof. All 4,089 tail nodes finished without a witness.

## A theorem without the size limit

Use any of the 379 sets L from rows, with the two exceptions
listed below. Let N be **any** odd square such that

* Every p in L occurs to an exponent congruent to 2 modulo 6.
* Starting from the product of those full powers, the remaining
  primes can be ordered so each is at most one fortieth of the
  preceding product, adjoining each prime to its full power.

Then N is not weird. There is no bound on its size, the number
of additional primes or their exponents beyond squareness. The
seed bases need not even be the smallest primes in N.

Indeed the same interval argument forces a weird abundant prefix b
to have an odd excess E in the missing seed sums below c. Here
we include **all** those sums, even 1 through 31. Put S=σ(m).
The exponent condition makes S divide σ(b), by grouping geometric
series in blocks of three. Consequently gcd(m,S)|E and −2E is
a square modulo every prime factor of S, allowing zero. If E|S
then E|2b and thus E|b. It is a proper divisor since E<c<b,
a contradiction. [squarerelay.py](squarerelay.py) checks these
three tests by trial division and independently builds the entire
subset-sum set as merged intervals, without a bitset cutoff.
It checks the widths, gaps, exponent insertion lists and all
missing odd sums above 31 against the main traversal. Only

* L={3,17,29,41,43}, E=15, and
* L={5,11,17,23}, E=153

survive the three tests. These are unresolved in the unlimited
argument. No actual solution is inferred. For the other 377 seeds,
a hypothetical weird multiple with the stated seed exponents
must encounter a prime larger than b/40 before or at the first
abundant prefix. In increasing order that forces more than
(2b−σ(b))/80 additional distinct primes there. This last conclusion
uses no numerical search for small deficiencies.

## Replay

Use Python with python-flint and assertions enabled. The earlier
exclusions have their own replays linked above.

    python3 -B squareall.py
    python3 -B squarerelay.py

[Support, deficiency and tail counts](squareall.log) ·
[Independent interval checks and residual cases](squarerelay.log).
The two programs share support generation. The independent check
covers the seed intervals and local tests, not the whole search.
