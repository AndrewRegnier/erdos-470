# Lower bounds for the two dominant linear constructions

Suppose M>1 is odd and σ(M)=2M−1. The [all-rank search](almosttree.py) with its [cost refinement](almostcost.py)
shows that

* if 3 divides M, then M>10^80,
* if 3 does not divide M, then M>10^180.

These are finite computer-assisted exclusions. Neither uses a previous
bound on the number of primes, a perfect-number conjecture or a
primality hypothesis on 2M±1. There is no Lean verification.

For an odd excess-two solution N=pM with p prime and p>M>1,
the [dominant prime identity](../dominant_prime_power.md) gives
p=2M−3, σ(M)=2M−1 and 3∤M. Thus N>10^360.

For the [prime-neighbor construction](minuspower.md), suppose
m is odd, σ(m)=2m−2 and m−2 is prime. When m=pM with p prime
and p>M, the same calculation with opposite sign gives p=2M+1,
σ(M)=2M−1. Here M>1 since m=3 fails the neighbor test, and
3|M since otherwise the square M would make p divisible by 3.
Thus N=m(m−2)>10^320. Together with the dominant higher-power
result of minuspower this latter bound holds whenever **any**
full power in m exceeds √m. Neither construction covers arbitrary
odd weird numbers.

## Search without a rank cutoff

M must be a square by parity of σ(M). Also gcd(M,σ(M))=1 and
every prime dividing σ(M) is ±1 modulo 8 since 2 is a quadratic
residue there. A prime power by itself is impossible because even
its saturated index is ≤3/2 while 2−1/M≥2−1/9.

Let X be the size limit. Maintain an increasing prefix n=x² of full
prime powers, s=σ(n), d=2n−s. Begin at n=1. Every prefix is
deficient by monotonicity of σ(n)/n under divisibility. At n>1
an exact match triggers an assertion. Let L=floor(√X/x). A
completion M=n z² has z≤L. Each next prime q must exceed s/d
since nq is deficient. With just one prime left, [the exact
last-prime interval](almostbox.md) gives q=floor(2n/d), and
q divides s+1 by reducing the equation modulo q. Check all positive
even exponents of this prime directly within the size bound.

For at least two more primes, take successive primes starting at
the proposed q. After j steps let P be their product and U/V the
index of n times the product of their saturated factors r/(r−1).
At the actual count of remaining primes one necessarily has

    U/V > 2−1/(n P²),     P ≤ L.

Indeed the actual primes are coordinatewise at least these primes
and their powers have exponent at least two. Stop at the first j≥2
satisfying the strict index inequality. If P exceeds L first, all
larger choices of q fail too. At each fixed j the left side only
decreases and the required product only increases. Otherwise a
choice q^(2a) requires q^a (P/q)≤L. Visit all these powers until
the prefix becomes nondeficient. Impose coprimality of the new base
with s and the new local sum with n. Check the necessary ±1
residue of each local sum and its known prime factors. The FLINT
partial factorization can leave composite factors untested. Only
proven primes contribute to the modular tests.

## Rejecting whole tails

Let H be the product of the known prime powers in s, combining
repeated prime factors across local sums. The suffix must satisfy

    (2xz)² ≡ 2 modulo H.

At each odd prime power in H, start with a square root of 2 and
lift it by the invertible derivative 2r at the current root r.
There are exactly two choices, opposite in sign. For each prime
power m take the CRT term (H/m) times the root times the inverse
of 2x(H/m) modulo m. The possible z are all signed sums of
these terms modulo H. Split the list of terms into halves. Each
half's sums are invariant under negation, so one may subtract the
first half from the second. For each sum in the first half, the
cyclic successor in the sorted second half gives the smallest
nonnegative difference. Zero cannot occur for H>1. Reject if all
such differences exceed L. When H≤L skip this test.

[Controls](almostcontrols.py) compare this calculation with direct
enumeration at the first attainable residue and its predecessor,
and test the minimum product rule on finite prime tails. The
[results](almostcontrols.log) cover 1,509 CRT comparisons and
5,489 tail comparisons.

## Refinement and replay

For the larger cutoff [almostcost.py](almostcost.py) uses two
additional lower bounds. After fixing q there must be at least j−1
larger bases. For each prime r above q through 1000, the least
possible contribution to the root is bounded below by r^i where i
is the first positive integer passing the cheap local tests on
σ(r^(2i)). Stop at i=25 whether or not that passes. To include all
larger primes, add j−1 copies of the first prime above both 1000
and q, at exponent one. The product of the smallest j−1 costs
underestimates the necessary contribution, even when their order
differs from prime order. Take its maximum with P/q. If q times
this maximum exceeds L, all larger starting primes fail as well.
Indeed the earlier tests with fewer than j primes still fail there,
and the entire pool of primes available after a larger first prime
is contained in the pool after q. The bound P/q still applies too.

After setting z=q^a and h=σ(z²), the remaining root must include
a prime greater than sh/(2nz²−sh). Thus if z times the least integer
above this ratio exceeds L the branch fails. The ratio increases
with a as long as the prefix remains deficient. For speed this
variant omits factors above 180 bits in the local prime tests and
the CRT. The bit limit never applies to candidate integers or bases.

Use python-flint with assertions enabled from this directory.

    python3 -B almosttree.py 80 1 1200000
    python3 -B almostcost.py 160 0 3000000
    python3 -B almostcontrols.py

The second positional argument includes 3 when one and excludes
it when zero. The last argument is a node cap that raises an error
on exhaustion. The [first run](almosttree80.log) visited 939,424
nodes and the [second](almostcost160.log) visited 1,426,147.
The counts of CRT rejections were 917,707 and 1,247,623.

A separate [fixed-rank traversal](almostsize.py) reached the
smaller cutoffs [10^60 with 3](almostsize60.log) and
[10^120 without 3](almostsize120.log). It assumes the previous
[rank exclusions](almostbox.md) and uses the earlier CRT code from
[ranknext](ranknext.py) with offset −1. It is supplemental and
shares mathematical ideas with the all-rank calculations. For this
replay only, supply PAIRLIB as in almostbox.md to satisfy imports.

    python3 -B almostsize.py 60 1 300000
    python3 -B almostsize.py 120 0 200000

Arbitrary larger candidates remain open. Neither numerical cutoff
is a general lower bound for odd weird numbers.

## Completed extension without 3

The run of almostcost.py 180 0 30000000 reached the cap at node
30,000,001 before its arithmetic checks. [First log](almostcost180-part1.log).
The [resume driver](almostresume.py) binds the current search file by
SHA256 and factors the overflow argument x. Every node multiplies x
by a positive power of a strictly larger prime, so its ancestors are
exactly the initial full powers in this sorted factorization. Revisit
these ancestors, skipping all earlier child subtrees, until x itself.
From x onward the traversal runs normally. The node counter includes
replayed ancestors. The [second log](almostcost180-part2.log) records
normal completion after 29,082,149 visits including 11 repeated
ancestors. Thus there were 59,082,138 distinct checked nodes,
excluding the original unchecked overflow visit. This extension
supplies the 180-digit bound and the dominant linear 360-digit
consequence. It leaves the prime-neighbor bound unchanged.

    python3 -B almostresume.py 180 0 100000000 25598700723096903488404781208432029379625477429053031232128415 546509

The [controls](almostresume.log) split the 100-digit run without 3
and the 60-digit run with 3 at three positions each and compare
every visited x in order. This relies on the original traversal
having the same source, deterministic pruning and arithmetic.
