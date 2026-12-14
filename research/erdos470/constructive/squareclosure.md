# Seven-prime square exclusion and the support 3,7,11,29

**Computer-assisted theorem, subject to the earlier inputs.** An odd weird
square has at least eight distinct prime factors. An odd weird integer with
exactly seven distinct prime factors cannot start with 3,7,11,29 in increasing
prime order. Both assertions allow arbitrary exponents and size.

The inputs are the reduction and its cited prerequisites in
[rankseven](../pilot/rankseven.md) and the exclusion of the square with
third prime 11 in [seven](seven.md). Neither these inputs nor the
computations below are claimed to have Lean certificates. The case with
second prime 7 and excess 18 remains open. No conclusion about arbitrary
rank follows.

Write E = σ(N) − 2N. By the inputs, every proper divisor of a putative
seven-prime example is deficient. Parity of σ at odd N makes the squares
exactly the odd-E rows. The four remaining square rows have ordered first
three primes 3,5,P. The only remaining E for the initial support 3,7,11,29
is 6. Removing these five rows from the 26 in seven.md leaves 21 rows,
with E in {2,6,18,22}.

## Square inputs and completed searches

| P | E | open exponent minima for 3,5,P | primary boxes | replay boxes |
|---|---|---|---:|---:|
|17|7|12,10,2|7,478,369|20,489,288|
|17|11|16,2,2|18,619,483|50,006,087|
|19|7|12,10,4|474,008|1,072,735|
|19|11|16,2,6|894,814|2,016,721|

Here E is a prime absent from N. Every local sum h = σ(p^a) is odd
and coprime to NE, and (2√N)² ≡ −2E modulo h. Hence at every odd
factor of h the Jacobi symbol must be 1. This test applies to every
geometric sublength dividing a+1 as well. For small bases the optional
[table](roots.txt) supplies explicit bad factors, checked on input by
both executables. A composite factor with Jacobi −1 suffices. A zero
symbol contradicts coprimality with E. The products of bad small primes
used by the programs are additional local tests.

[floorcheck.py](floorcheck.py) verifies these obstructions at every
omitted positive even exponent except 2 on 3. [low.cpp](low.cpp)
independently starts with that exponent fixed and both other exponents
open from 2 in every row. Its four searches finished in 204,484 boxes
combined, without using the supplied factors or the list of small primes.
It even retains odd composites in long pair scans, a conservative enlargement.
See [floorcheck.log](floorcheck.log) and [low.log](low.log).

The main [solver](sevenbox.cpp) visited 27,466,674 boxes. The total
length of the long intervals actually sieved was 1,052,129,800,728
including repetitions across boxes and composite entries. Equal outward
enclosures reuse the same list with the original endpoints checked anew.
The [replay](replaybox.cpp) uses a separate traversal, reversed exponent
branch order, different local prime list and skip count, a weaker upper
bound, its own odd segmented sieve, no reuse of rounded lists, and no
determinant shortcut. Both use GMP, the same underlying mathematical
inequalities and the checked local table. These are independent
implementations with shared assumptions.

## Exponent boxes

Each assigned prime has a fixed exponent or a minimum and an allowed
step. Splits separate the minimum from all successors. Skipping an
impossible minimum never removes a higher exponent. Each normalizer
can stop early and retain an invalid minimum as a lower bound. Any
candidate flagged by the search would require separate verification.
The primality routines need only retain true primes, since retaining a
composite enlarges the search. All interval ranges and widths used below
are integers. No program uses an exponent cutoff as a proof.

Let n be the minimum product, s = σ(n), d = 2n − s, and U/V the
index with all open powers saturated at p/(p−1). If d ≤ 0 test full
equality and stop. Every proper divisor of a solution is deficient.
For k = 0 require U > 2V when d > 0. For k > 0 and U < 2V the
next fresh prime q satisfies

    (q−1)(2V−U) < kU.

Indeed the k primes are at least q through q+k−1 respectively, so
their saturated index product is at most (q+k−1)/(q−1). The replay
may use q(2V−U) < 2kV instead by Bernoulli's inequality. In the
square case nq is proper, hence q > s/d. At k = 1 we need
s + q(s−dq) ≤ E by considering nq². This decreases for q > s/d.

For k = 2 set S = s(q²+q+1), D = 2nq²−S > 0, and B = 2V(q−1)−Uq.
The last prime r must satisfy

    r > max(q,S/D),   S + r(S−Dr) ≤ E,
    r ≤ floor((2V(q−1)−1)/B)   if B > 0.

These use deficiency of nq²r, the excess of nq²r², and saturation.
The quadratic decreases in the required range. These tests remain
necessary for open exponents. For a fully fixed five-prime prefix the
primary solver may use the exact finite power test proved in the
last-two-prime section of [seven](seven.md). It considers only even
exponents in the square case. The replay continues splitting even
exponents instead. The finite traversals ended without any candidate.

## Outward pair filter

Put α = 2n/d, β = 2V/(2V−U), and round α down to a and β up to b.
The primary mesh is 2^−j where j is the bit length of ceil(β).
The replay uses 2^−42. No rounded test rejects q ≤ b. Otherwise

    r ≤ R = floor(b(q−1)/(q−b)),
    1 + S/D = α(q−1)/(q−α+(α−1)/q²)
            ≤ r + (1+E/D)/(r+1) ≤ R + (1+E)/q.

The first inequality in the second line is the minimum excess test
rearranged. Since α < q, the denominator correction (α−1)/q² is
smaller than 1/(q+1). Thus replacing α by a and this correction by
an upward rounding of 1/q or 1/(q+1) only lowers the fraction.
The replay allows 16/q in place of (1+E)/q. Rejecting on this relaxed
test cannot discard a possible pair. The primary scan from floor(a) to
floor(2b) covers every required q by q > α−1 and q < 2β.

The primary guard j ≤ 39 gives q < 2^40 and scaled a,b at most 2^78.
The replay requires the endpoint below 2^41 with 42 fractional bits.
Thus scaled numerators times q fit in unsigned 128 bits in both programs.
Multiplication by R has an overflow guard. The additive slack is bounded
by 16 times the scaled denominator before division by q. The primary
checks for overflow of that addition too, retaining the candidate on
overflow. Prime sieves mark from at least the prime square or, in the
primary high segments, beyond 300 million where every sieving prime is
smaller than the segment start. The replay's sieve limit 1.6 million
exceeds √(2^41). Assertions were enabled throughout.

[probes.py](probes.py) extracted both native comparisons and tested
20,333 exact constructed equalities at large scales. It chooses q,r
then solves 2n(qr)² + E = s(q²+q+1)(r²+r+1) for positive n,s.
These are arithmetic controls only, with no requirement that s = σ(n).
All survived both filters.

## Nonsquare with first four primes 3,7,11,29

[mixed.cpp](mixed.cpp) and [replay6.cpp](replay6.cpp) start with
exponents ≥ 2,1,1,1 respectively. All subsequent primes start at
exponent one. The exact fixed local product F must satisfy gcd(2n,F) | E.
A proposed power is tested by adjoining its local sum to F. At an odd
exponent p+1 divides that sum, so failure for p+1 permits a restriction
to even powers. The replay omits this stride optimization. For these rows
any fresh q exceeds E, so q dividing F is impossible.

When only the last prime r is missing, require s−dr ≤ E. For exponent
at least two also require deficiency of nr and the quadratic test above.
With two missing primes q,r, separately bound q at exponent one and at
exponents at least two. In the first case the new minimum is nq and
the upper index is U(q+1)/(Vq). In the second use nq² and Uq/(V(q−1)).
For either case write S,D for the new sum and deficiency and J/K for
the upper index. Require D > 0. When G = 2K−J > 0, a linear r needs

    S−Dr ≤ E,   Gr < J,

while a repeated r needs r > S/D, S+r(S−Dr) ≤ E and Gr < 2K.
These conditions use that r is the last prime. A survivor of either
case is returned to general exponent splitting or to the exact terminal
solver for a fixed prefix. With one free power x of p at full support,
the other product m and sum F force (pF−2m(p−1))x = F+E(p−1).

The [primary run](mixed6.log) completed 12,984,071 boxes and 63,521,744
pair trials. The [replay](replay6.log) used 31,445,820 boxes and
67,489,231 pair trials, without the terminal solver. Both gave no match.

For 3,7,13,19 and E = 18, [mixed18.log](mixed18.log) is **open**.
[mixedsize.py](mixedsize.py) replaces pair enumeration with width
accounting. It measured 2,880,208 intervals totaling 21,014,391,932,016
integer positions. The widest had 139,119,874,886 positions at
3⁹·7³·13⁶·19²·1251247^a with a ≥ 3. This measures the traversal's
cost only. It does not show these branches contain solutions.

## Reproduction

Use a 64-bit unsigned long, Clang C++17 and GMP 6.3.0 configured with
--enable-cxx --disable-shared. The scripts expect the built tree at
/tmp/r7build/gmp-6.3.0 or GMP_DIR and put binaries under /tmp/r7build.
Python controls use python-flint. Keep assertions enabled.

~~~sh
set -eu
mkdir -p /tmp/r7build
for script in buildbox buildreplay buildlow buildmixed build6; do sh "$script.sh"; done
python3 floorcheck.py
python3 probes.py
/tmp/r7build/low
for p in 17 19; do
  for e in 7 11; do
    /tmp/r7build/solver "$p" "$e" <roots.txt
    /tmp/r7build/replay "$p" "$e" <roots.txt
  done
done
/tmp/r7build/mixed 6
/tmp/r7build/replay6
python3 mixedsize.py
~~~

The logs boxP-E.log and replayP-E.log must each end with complete.
The manifest squareclosure.sha256 records the source and output files.
