# Seven-prime odd weird squares exceed 10⁹⁰

Subject to [rankseven](rankseven.md) and [sevenfresh](sevenfresh.md), **any odd weird square with at most seven distinct prime factors is greater than 10⁹⁰**. This increases the square bound in [rank36](rank36.md) by thirty orders of magnitude. It gives no new bound for nonsquares. This is a computer-assisted argument, without a Lean certificate. The earlier exclusions were taken as inputs.

Run [ranknext.py](ranknext.py) with assertions enabled and python-flint, compiling [squarefast.cpp](squarefast.cpp) for [squarepair.py](squarepair.py) independently. The following is the macOS command from this directory.

    tmpdir=$(mktemp -d)
    c++ -std=c++17 -O3 -dynamiclib squarefast.cpp -o "$tmpdir/s.dylib"
    PAIRLIB="$tmpdir/s.dylib" ~/.cache/lefttosolve470/python/bin/python -B ranknext.py 90

[Completed counts](ranknext.log), transcribed from the five output lines. The run used 185,699 congruence tests and 181,891 rejected the entire remaining family at their prefix. The pair span counts interval lengths, including composites and possible repetitions across prefixes.

## Prefix search

Use the five surviving (third prime, excess) pairs (11,7), (17,7), (19,7), (17,11), (19,11) after primes 3,5. Each has seven distinct prime factors, every proper divisor deficient, and E absent from the prime support. Use the exponent two on 3 precisely for third prime 11, as in sevenfresh. All exponents are positive even numbers. For each assigned power q^j the geometric sum h must be coprime to N and E, and −2E is a square modulo h because (2√N)²≡−2E. The code tests this by gcd with known factors, the Jacobi symbol, and individual prime factors. Discarding untested composite factors in partial factorizations can only weaken these tests.

At a full-power prefix n let s=σ(n), d=2n−s>0 and k be the number of missing bases. The next prime q satisfies q>s/d by deficiency of nq, and q<2kn/d by saturating all remaining factors and applying (1−1/q)^k≥1−k/q. The product is at least n q^(2k), giving the size test against L=10⁹⁰. The first three bases are prescribed. At k=1, q lies strictly between s/d and 1+s/d, hence equals floor(s/d)+1 if possible. Necessarily q divides s−E and we verify equality directly for every even exponent within the size allowance.

## Complementary roots at a large prefix

Writing N=n z² gives 2n z²≡−E modulo s. When n³>L use M|s consisting of the proven prime factors with their detected multiplicities. Only if M>floor(√(L/n)) is it useful to reject using the least representatives. The congruence for z² has an invertible right-hand side modulo the odd number M. Its two roots at each prime lift uniquely to each power, by the nonvanishing derivative. The code checks the lift explicitly. To combine the signs by the Chinese remainder theorem we form two lists of signed sums of the CRT terms modulo M. For each element a of the first list the smallest possible residue a+b modulo M occurs at the cyclic successor of −a modulo M in the sorted second list. If every such residue exceeds the upper bound, no completion is possible.

## Two remaining primes

Write q<r and α=2n/d. Saturating both primes gives, when q>α,

    r < α(q−1)/(q−α).

Using just q², put S=s(q²+q+1), D=2nq²−S>0. Then

    r₀=1+S/D=α(q−1)/(q−α+(α−1)/q²).

The minimum product nq²r² has excess S+r(S−Dr)≤E. If its excess were larger, every further multiplication by a prime would increase it. Rearrangement gives

    r₀ ≤ r + (1+E/D)/(r+1) ≤ r + (1+E)/q.

The native interval test takes a=⌊2⁴⁸α⌋/2⁴⁸ and b=⌈2⁴⁸α⌉/2⁴⁸. All q≤b pass the index filter. Otherwise R=⌊b(q−1)/(q−b)⌋ bounds r above. Discard R≤q, then require

    a(q−1)/(q−a+⌈2⁴⁸/(q+1)⌉/2⁴⁸) ≤ R+(1+E)/q.

The left side is at most r₀ since (α−1)/q²<1/(q+1). The test uses integer cross-products. The floors of a,b and all q are below 2³⁶, so scaled products by q fit in 120 bits. The possible larger product involving R has an explicit overflow guard that keeps the candidate when the product cannot be evaluated safely. The segmented sieve marks multiples starting no earlier than the prime's square. Range and output-capacity failures are errors, and none occurred in the completed run.

## Source digests

SHA-256 of the three search sources at the run, followed by the recorded counts.

    b6d3fa5fe9d6bdb08bd5727063779e9567f55b55d4500fce878d4dcef13126a4  ranknext.py
    3de864fc29798a498e17fbea36e0a37c58955dae795c1d5261b933707acf6964  squarefast.cpp
    f1f5a3623451bc8d6ac6d6b743845840608f8ecd4f8f7de2d64fd253205b2683  squarepair.py
    d7518fd69b45e4e73f75487f1fc063ff40d8a9c65fd30a6961d1a93de6212a68  ranknext.log

[Small controls](ranknext_control.py) with the same PAIRLIB setting compare direct least roots at the cutoff and one below it for 268 cases, and check that 7,406 candidates passing the exact rational inequalities pass the fixed-point sieve. These tests passed. They do not independently replay the full five rows.
