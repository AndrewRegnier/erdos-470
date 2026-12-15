# Run 226 — Inverting the last prime at tiny excess

Let N be odd with least prime P and 2≤E=σ(N)−2N<P. There is
no bound on the size of N in the following computations.

| P | Exponents | Necessary rank ω(N) |
|---:|---|---:|
| 5 | arbitrary | ≥10 |
| 7 | arbitrary | ≥16 |
| 11 | one or two | ≥34 |

These are exclusions at **fixed** P. They do not show the smallest
possible E beyond the listed ranks. [The earlier size-limited
minima](small216.md) remain separate. The new search targets
the open interval directly. All arithmetic below is integral or
rational. The two algorithms test different ranges and are each
single implementations.

## A finite inverse search with unbounded powers

First gcd(N,σ(N))=1 since a common prime would divide E.
Every proper divisor C of N is deficient. Indeed the scaled
divisors of C alone contribute (N/C)σ(C), and if σ(C)>2C
this gives E≥N/C≥P. For perfect C,
take any prime p|N/C. When p∤C the additional excess at Cp
is σ(C)>P.
For p|C, write C=p^a u with p∤u. The excess at Cp equals σ(u).
The prime power p^a is deficient, so u>1 and σ(u)>P. Scaling
again is impossible. A solution
would automatically be weird, since the only divisor below P is 1
and complementation would otherwise represent E.

The [inverse program](search226.py) uses I=σ/id normalized by two.
On a support whose fixed powers form C, let T be the set of
unassigned primes and put

    w=∏_{p∈T}p,    v=∏_{p∈T}(p−1),    s=σ(C)w,    u=2Cv.
    I/2=(s/u)∏_{p∈T}(1−1/x_p),    x_p=p^(a_p+1), a_p≥1.

Expose the x_p in strictly increasing order. At each assignment
discard σ(p^a) sharing a prime with the known support. Current
unassigned x_p are at least cut. To make a deficient prefix when
s>u, the smallest remaining x satisfies

    x≤s·|T|/(s−u)

by 1−∏(1−1/x_p)≤|T|/x. When s<u the current upper ratio s/u
already bounds all assignments. The program asserts s≠u on
these nodes. With free primes the largest free prime divides s
but not u. Without them an exact perfect prefix has already been
excluded.

Build supports up to the penultimate prime by increasing primes.
When a saturated support exceeds one in normalized index,
`upper` uses the preceding finite rule on that support to bound
all deficient realizations. If the largest resulting floor of
1/(1−s/u) is Y, then Y/(Y+1) bounds their normalized index.
For each possible next prime, saturate it and the smallest
following primes needed to fill the rank. Failure there excludes
that prime and all larger ones. Empty sieve ranges abort rather
than certify anything. The smallest saturated supports also rule
out ranks ≤6 at P=5 and ≤14 at P=7.

### Inverse final-prime windows

For the penultimate support R, leave the largest prime q and its
exponent completely unspecified. While s>u the deficiency rule
applies as before. If s<u put y=u/(u−s) and Y=⌊y⌋.
Abundance requires q<y. Either a remaining x_p is ≤|T|(Y+1)²,
in which case expose the smallest, or the exact normalized index
r of R satisfies

    0≤s/u−r≤1/(Y+1)²,  0≤y−1/(1−r)≤1.

This includes the case of no free powers. For the exact prefix
M on R put d=2M−σ(M). At Mq its excess is
2M−(q+1)d, which is ≤E by increasing the exponent of q
(if positive, scaling suffices). Hence

    q≥1/(1−r)−1−(P−1)/d ≥ y−P−1.

The program tests the slightly wider integer window [Y−P−2,Y],
enforcing q>max R and q<y. Only the large-x branch uses this
window. On it all free powers, including q's, have x_p≥q².
The test for q dividing a previously fixed σ-factor uses s/w.
Primality uses a sieve and full trial division with a range assertion.

### Final exponent inversion

Now q is known. Rebuild the free set T including q. Abundance
requires s>u and the exact identity gives

    s−u=s(1−∏(1−1/x_p))+Ewv/∏x_p.

Thus (s−u)x≤s·|T|+(P−1)wv/cut^(|T|−1). Enumerate the
smallest free power through this bound. With one free prime p,
the only possible denominator is

    x_p=(s+Ep(p−1))/(s−u).

Check integrality and exact positive powers for every target E.
The [ledger](search226.log) reports node counts. At P=5 and rank
nine, the largest Y was 3,348,712,470. The narrow windows and
power inversions avoid a forward scan up to that endpoint.

## Cubefree supports at P=11

For any selected support with radical t, a prime p may carry
exponent one only if gcd(t,p+1)=1 and exponent two only if
gcd(t,p²+p+1)=1. If neither works, no extension is possible.
Multiply the largest allowed index for each selected prime,
then saturate the smallest prospective primes through the rank
cap. A larger support can only remove existing exponent choices.
The [cubefree program](cubefree226.py) aborts if this process
needs a larger sieve or encounters an abundant admissible
assignment before the cap, preventing any unchecked continuation.

For the final supports split the exponent choices into two
halves balanced by the number of options. If x,s are the number
and divisor sum on the left, the right index must lie in

    (2x/s, (2t+P−1)x/(ts)].

This follows from N≥t. Binary search in the sorted exact right
fractions finds every possible pair, then the actual E is checked.

The [cubefree ledger](cubefree226.log) counts 9,076 final supports
and 49,323,008 admissible exponent assignments. None of the right
fractions fell in the target interval. The counter named interval
is omitted by Python's Counter when zero.

## Reproduction

Run serially with standard Python 3 and assertions enabled.

    python3 search226.py 5:7 5:8 5:9 7:15
    python3 cubefree226.py 11:33

Both runs used desktop WSL at nice 17. CPU times may differ.
The [manifest](search226.sha256) covers both ledgers and scripts.
