# Run 215 — Independent small-excess replay

For every odd abundant N in each range below, E=σ(N)−2N exceeds
both P² and Q, where P and Q are its least and greatest prime factors.
The [standalone C++ replay](replay215.cpp) and [its output](replay215.log)
agree with the [Python search](test214.md) on crossing counts,
simultaneous size-test counts, both minima and the minimizing integers.

| P | Upper bound | Crossings | Simultaneous | Maximum Q at crossing | Minimum E |
|---:|---:|---:|---:|---:|---:|
| 5 | 10¹⁷ | 3,752,698 | 16,672 | 115,693 | 7,996,450 |
| 7 | 10³¹ | 12,644,300 | 63,529 | 41,399 | 44,852,709,445,279,826,398 |

The count of simultaneous cases means (p+2)E<2N/pᵃ at every exact
prime power pᵃ of a crossing. This test is implemented by maintaining
the maximum of (p+2)pᵃ and comparing with floor((2N−1)/E). No floor
identity or size test is needed to prune a branch.

## Coverage and alternative bound

At each deficient prefix n let d=2n−σ(n)>0 and s=2n−d. For each
new prime q write gᵢ=2nqⁱ−σ(nqⁱ). Then g₀=d and gᵢ₊₁=qgᵢ−s.
The first nonpositive gap on the path ordered by ascending prime,
then increasing exponent, gives a crossing. Every input has a unique
such ordered path. From n>1 all linear crossings are scanned at once
by enumerating q≤min(s/d,U/n), where U is the input bound. After
that point any completion needs at least q² as a multiplier, either
by adding a second copy or by adding a larger prime. For n=1 only
q=P is allowed, and a single prime cannot give a crossing. The
recursive step on deficient powers skips the call if even multiplying
the current product by q exceeds U.

To bound contributions of future primes at a candidate q, form a
sequence beginning with q and followed by increasing odd integers
greater than q, admitting all through 13 and thereafter those coprime
to 3·5·7·11·13. This superset of all allowable primes is generated
without using their table. Pack the sequence until the next slot
would exceed U/n in product. The initial slots are coordinatewise no
larger than any possible ordered prime completion. Its support thus
has at most the number of packed slots, and its index multiplier is
strictly below the product of u/(u−1) over them. With A=2n and
gap d initially, each slot updates the gap to u·gap−A and then A to
(u−1)A. The resulting gap is 2n∏(u−1)−s∏u. If it never turns negative,
no continuation survives. Larger starting primes cannot improve this
bound. This relaxation is distinct from the direct exact-prime
packing in the original scan.

The implementation checks E>Q and E>P² directly on every crossing,
so in particular no perfect crossing is skipped. For an extension
N=rM of any crossing M, the scaled divisors rd for d dividing M give
σ(N)≥rσ(M). Thus E(N)≥rE(M), and Q(N)≤rQ(M), preserving both
strict bounds. This proves the exclusions for all inputs in range,
including inputs that continue past a crossing.

## Arithmetic and reproduction

The prime table uses incremental trial division through 3,000,000.
The executable checks for table exhaustion, including that a linear
crossing interval ends below the limit. At the table boundary the
optimistic slot bound begins at 3,000,001. All slot products admitted
in the gap computation times n are ≤U, so the gap and A are at most
2U until a negative gap would occur, when the test stops before
subtraction. At most 104 slots fit since U≤10³¹<2¹⁰⁴. Each slot gap
is at most 30,030 by periodicity. Thus all slot multipliers are
below 6,200,000. The other products include (q+2)qᵃ,
nq and qgᵢ with gᵢ at most the current product, all bounded by
6,200,000·2·10³¹<2¹²⁸. The q² check uses division to avoid overflow.
The input 945 gives a positive control with E=30 and exactly one
crossing among P=3, N≤1000.

On desktop WSL Ubuntu use the following single-process commands
with assertions enabled. The program consumes no saved search tables.

    nice -n 15 g++ -std=c++17 -O2 -Wall -Wextra -Werror -o replay replay215.cpp
    nice -n 15 ./replay

The [manifest](replay215.sha256) includes the replay and the primary
files used for comparison. Timings depend on hardware and load.
