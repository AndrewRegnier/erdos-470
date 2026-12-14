# A size bound with seven distinct prime factors

Subject to [the seven-prime reduction](rankseven.md), an odd weird N with at most seven distinct primes must exceed **10³⁶**. This is an ordinary computational argument. The reduction uses earlier computer-assisted results including the six-prime exclusion and Fang's bound. We take those inputs as given. The condition on the number of primes matters. The result does not exclude higher ranks below this bound or seven-prime candidates above it.

If N is a square the lower bound improves to **10⁶⁰**. Indeed σ(N) is odd for an odd square, so only E=7,11 need be considered. Conversely either odd excess requires a square. Both these bounds are inclusive exclusions.

## Partition

Write E=σ(N)−2N. All proper divisors of these candidates are deficient. We use the [last two prime equations](size18.md) throughout with 18 replaced by E. The gcd filter for a prefix n of full prime powers tests whether gcd(2n,σ(n)) divides E. Since 2 divides 6 and 22, filtering first for either multiple retains every excess-two possibility. The final target is always tested separately.

* With second prime 7, [sizeseven.py](sizeseven.py) checks both E=2 and 6 for each of the third and fourth prime pairs (11,19), (11,23), (11,29), (13,19), (13,23), (17,19). This includes an extra test at (11,29). [size18.py](size18.py) covers the only remaining E=18 pair (13,19). These checks start all four exponents at one. For the third-to-last prime the lower bound is the next prime after the fourth or the deficiency threshold, whichever is stricter. The repeated-power scan in sizeseven.py uses binary search for the integer cube root and sieves long intervals of odd integers starting at the larger of each small prime's square and its first odd multiple in the interval.
* With second prime 5, the third prime and targets come from the table in rankseven.md. Both the exponent of 3 and that of 5 are at least two, the latter even. [fivecost36.py](fivecost36.py) enumerates these triples, using q^j≡(−1)^j modulo q+1 to check exponent parity. If m is the triple product with D=2m−σ(m), the fourth prime r satisfies r>σ(m)/D, Dr<8m and mr⁴≤10³⁶. These follow by deficiency, saturation and the four remaining primes. The fourth-power bound strengthens to mr⁸≤10³⁶ for squares.
* For E=7 or 11, parity makes N a square. In the surviving rows E does not divide N. Every local divisor sum must be coprime to N and E. At every prime l dividing such a sum we require −2E to be a square, since it equals (2√N)² modulo l. [squaresize.py](squaresize.py) uses these tests and the analogous deficiency, saturation and size bounds with k remaining primes. At the last step the prime must lie strictly between σ(m)/D and 1+σ(m)/D at a six-prime prefix m. All its possible exponents are checked.
* For E=2 or 22, [fiveevenlimit.py](fiveevenlimit.py) inserts the fourth prime. [fast36.py](fast36.py) then inserts the fifth prime, and solves the remaining pair as in size18.md. The floating-point cost estimates in the planning code play no role in exclusions.

## Two accelerations

When both remaining exponents are one and the sum progression is long, use

    (Du−b)(Dv−b)=2ab−ED,    D=2a−b, b=σ(a),

where a is the five-prime product. Factor the right side, check the factors for primality and the product for equality, then enumerate its divisors up to D times the upper bound for u minus b. Both factors are positive by deficiency. Test the implied pair directly.

For at least one repeated exponent we only need u³≤B=floor(10³⁶/a). [powers36.cpp](powers36.cpp) filters long intervals. Its preliminary sieve marks multiples of integers from 2 through 127 starting no earlier than their squares, so it can retain composites without losing primes. For w=u^i and H=1+…+u^i put S=bH, d=2aw−S. It returns every u with a possible linear last prime by testing d|(S−E) when i≥2. For the higher last powers it requires v=floor(S/d)+1>u, wv²≤B and v|(S−E). Python checks each returned prime, repeating the exact last-power equations. The compiled code uses unsigned 128-bit integers for w,H,S,d and v. Since w≤B/u and H<1.5w, S<3aw≤10³⁶ and v≤S+1. Python enforces a<2⁶² before the native call, so 2a fits 64 bits. The test for v² uses division. The largest u allowed is 10¹² and its cube fits 128 bits.

## Reproduction

Use Python with python-flint and assertions enabled from this directory. The native library filename is fixed by the loader. On macOS build with

    c++ -O3 -std=c++17 -dynamiclib powers36.cpp -o powers36.dylib

Then run each script with the listed arguments. Standard output is saved under the corresponding log names.

    python -B size18.py 36 > size18.log
    python -B sizeseven.py 36 > sizeseven.log
    python -B squaresize.py 36 > squaresize36.log
    python -B squaresize.py 60 > squaresize.log
    python -B fast36.py 36 run 31 29 19 23 11 13 17 > fast36.log
    python -B rank36audit.py

The first experimental native run was discarded because a rounded upper test for a linear last prime could reject eligible candidates. The corrected code tests only divisibility in that branch. All reported native rows use the corrected build. The reconciliation checks saved outputs, local source digests and finite controls. It does not formally verify the code or regenerate all searches.

The completed even-target runs visited 9,392,821 five-prime rows in total, counting visits rather than distinct prefixes. The extended square runs visited 13,021,304 six-prime rows. The controls include 150 comparisons with direct Python scans, 60 planted prime-power hits and 12 planted factor-pair hits in [nativeaudit.py](nativeaudit.py). The [manifest](rank36-manifest.json) was taken after the runs and identifies the source and log versions at reconciliation. It is not a build attestation.
