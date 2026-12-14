# A lower bound on the complementary factor at small excess

Let N be any odd positive integer with 1 ≤ E = σ(N)−2N ≤ 26. For an exact prime power Q=p^a in N, put m=N/Q and S=σ(Q). If **m is a square** and **p≤10⁷**, then

    2m + Ep ≥ 103 S.

There is no bound on N, its exponents or the number of prime divisors. Neither primitivity nor weirdness is assumed. This is an ordinary computer-assisted argument using the real Matveev theorem. It has no Lean verification.

For a≥2 we obtain 2m>103Q since S≥Q+p and E≤26. In particular every odd N with odd excess through 25 satisfies this for each of its exact powers with p≤10⁷, since N itself must be a square. For even E the square-cofactor hypothesis requires exactly one odd exponent and the theorem applies at that prime only. At a=1 the conclusion becomes 2m≥(103−E)p+103. These restrictions leave all larger prime bases open in the general statement.

## Divisor identities and height

As S divides 2mQ+E and pQ≡1 modulo S, j=(2m+Ep)/S is a positive integer. Substitution using (p−1)S=pQ−1 gives

    2m = jS − Ep,       σ(m)=jQ−E(p−1).

Thus j is odd precisely when m is square, and p does not divide j. Suppose j≤101. The parity of S gives a=2k−1+(E mod 2). The [quadratic norm and logarithmic height argument](pellheight.md) gives a<10^83. Its input is the first identity alone with m square. The finite computation uses both identities.

## Excluding all exponent classes

[quotient.cpp](quotient.cpp) handles the 26 choices of E, 51 odd j and every odd prime p≤10⁷ not dividing j. For an odd prime r≤1201 different from p, or r=16, iterate the pair

    A=1+…+p^(2k−1), B=p^(2k), starting at (0,1)
    (A,B) ← (A+(1+p)B, p²B) modulo r.

Then S≡A+(E mod 2)B. Require jS−Ep to be twice a square, with an odd square root at 16. A return to (0,1) proves a period. An independent geometric quotient or direct summation verifies every mask used and its wrap. Retain only tests whose periods divide a stage in the nested list 8,24,120,360,2520,5040,55440,720720. Lift every surviving residue to all its children at each stage. The sorted list of surviving k modulo L=720720 is recorded by its count and first and last entries, sufficient to reconstruct lists of size one and two.

[cyclelift.cpp](cyclelift.cpp) handles every surviving triple. If more than two classes remain, it starts over with all k modulo L for that triple. For auxiliary primes r=1+d with d dividing 2L, test 2(jS−Ep) for being a square modulo r. Skip p≡0,1 modulo r. This test depends only on k modulo L by Fermat's theorem. For the remaining classes write k=k₀+Lh. With t a prime between 17 and 307 not dividing L, auxiliary primes r=1+dt with d dividing 2L give tests depending only on h modulo t. The code computes the geometric sum from p^(2k₀+(E mod 2)) and successive powers of p^(2L). For k₀>16 it seeks a t excluding all h. For smaller k₀ it tests every nonzero h modulo t. Eliminating all nonzero classes forces t to divide h. Distinct successful primes multiply, so 2L times their product divides the difference between a and its small representative.

Five additional classes differing by L/2 in k from a small representative require attention. These are labelled with a question mark and handled in [cycleverify.py](cycleverify.py). For those rows use a=a₀+Lh and r=1+dt with d dividing L, using [cycles.py](cycles.py) directly. The resulting divisibility by L times the successful primes works for both classes together.

Every resulting exponent gap exceeds 10^121. Therefore a equals its small representative, since a is positive and below 10^83. Discard nonpositive representatives. For each remaining one reconstruct m, check parity and squareness, factor m, verify the factorization and test the second divisor identity exactly. None passes.

The first stage covered 881,228,608 triples. The second checked 23,378 surviving triples. These counts are of parameter combinations, not individual numbers below a cutoff. The Python verifier checks the row accounting, products and final divisor sums. It relies on the modular eliminations in the two C++ programs. Its five fallback tests recompute their own periods. A separate review checked the loop bounds and arithmetic sizes. The largest auxiliary prime is at most 2·720720·307+1, so residue products fit signed 64-bit arithmetic.

## Replay

Run python -B cycleverify.py all with python-flint and assertions enabled. To reconstruct the logs from scratch, use a separate output directory with the scripts and the following commands. The first-stage groups partition the excesses exactly.

    c++ -O3 -std=c++17 quotient.cpp -o screen
    c++ -O3 -std=c++17 cyclelift.cpp -o refine
    python -B universalq.py ./screen > universalq.log
    python -B evenq.py ./screen > evenq.log
    python -B otherq.py ./screen 1 3 5 9 13 15 > oddextra.log
    python -B otherq.py ./screen 17 19 21 23 25 > oddextra2.log
    python -B otherq.py ./screen 4 8 10 12 16 20 24 > evenextra.log
    awk '$1=="hit"{print $2,$3,$4,$5,$6,$7}' universalq.log evenq.log | ./refine > cyclebase.log
    awk '$1=="hit"{print $2,$3,$4,$5,$6,$7}' oddextra.log oddextra2.log evenextra.log | ./refine > cycleextra.log
    python -B cycleverify.py all

The archived extra refinements were assembled in batches. The verifier keys them by (E,j,p), checks uniqueness and requires exact coverage regardless of ordering.

## Conditional extension for seven-prime squares

Assume [rankseven.md](rankseven.md) and the fourth, fifth and sixth ranked floors 19,29,47. For such a weird square the only excesses are 7 and 11. If a≤40 the same inequality 2m+Ep≥103S holds even for p>10⁷.

Indeed p is outside the required prefix 3,5,c. For each of its primes q, q cannot divide j since q divides m and is coprime to Ep. Also E cannot divide j since E is prime and absent from N. The j=1 case would force dominance for p>10⁷, impossible through exponent 120 by [dominant7.md](dominant7.md). The remaining pairs are generated by quotient_run.pairs(). For F(X)=j(1+…+X^a)−EX and T(X)=jX^a−E(X−1), require F(p)≡2 modulo 16 and F(p)≡0 modulo each q². This leaves 315 rows.

Use the cofactor search in dominant7.md with the modified F,T, lower prime bound 10000001, and n≤m<j p^a. The latter follows from S<2p^a. Every required test is unchanged after replacing the polynomials. The refinement combines lifted root sets for coprime prime powers by the Chinese remainder theorem before taking the least admissible p. It can discard constraints if the product of the two list sizes exceeds 256, which enlarges the search. All 315 rows passed in 5,835,233 completed boxes. Run quotient_large.py 40, then quotient_crt.py on its output saved as quotient_large.log. Save the retry output as quotient_crt.log and run quotient_reconcile.py to rederive the initial rows by direct recurrence and verify the partition.
