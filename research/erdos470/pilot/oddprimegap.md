# Small odd excesses in odd weird numbers

An odd weird square N≤10^60 must have excess E=σ(N)−2N at
least 33. For E=3 alone, any odd weird N exceeds 10^160.
These are computer-assisted exclusions with no limit on the
number of primes beyond the stated size bounds. They do not cover
nonsquares or prove that any odd weird number exists.

Odd excess is equivalent to squareness for odd N, by pairing divisors.
A subset of proper divisors summing to E has complement summing to N,
so E=1 is impossible. At least three distinct primes are necessary
for abundance since (3/2)(5/4)<2. Thus N≥105² in this search.
For E prime, E cannot divide N since it would represent itself.
Likewise for E=9 or 25 the underlying prime cannot divide the square.

## An order restriction without a size bound

Let E=p^(2b+1), p a prime congruent to 3 modulo 8 and b≥0.
If p^a exactly divides an odd weird N with this excess, a positive,
then a≤2b and **every prime factor of a+1 is 1 modulo 4**.
In particular 4 divides a. Indeed if a≥2b+1 then E divides N and is
a proper divisor because N has at least three prime bases. This
would represent E. Thus a≤2b.

For any prime l dividing a+1 put H=1+p+⋯+p^(l−1).
Here l is odd since N is square. We have H|σ(N), H≡1 modulo p
and (2√N)²≡−2E modulo H. Consequently the Jacobi symbol
(−2p/H) equals 1. Quadratic reciprocity gives (−p/H)=(H/p)=1.
If l≡3 modulo 4 then H≡1+3+1≡5 modulo 8 by grouping
blocks of four terms, so (2/H)=−1, a contradiction.
This eliminates p|N for E=p³, including E=27.

## Shared primes at 15 and 21

The remaining odd E through 31 are 15 and 21. Here it would be
incorrect to impose coprimality of all local sums with N.
For each r|E we have r|σ(N) exactly when r|N. In that case
r²|N but r²∤E, so the valuation of σ(N) at r is exactly one.
Reject a prefix if r² divides its divisor sum or if r divides that
sum and is already absent from the assigned primes through r.
Outside E we still have gcd(N,σ(N)) supported only on E.
The square-root tests below omit all prime factors of E in these
two cases. For all other E considered, gcd(N,E)=1 and therefore
gcd(σ(N),E)=1. For 15 and 21 compute the subset sums of prefix
divisors through E by starting with bit 0 and adjoining each divisor
once. A representation excludes every extension since N>E.
This last test can also stop increasing a final exponent.

## Exact search

[oddprimegap.py](oddprimegap.py) is an all-rank search adapted from
[almosttree](almosttree.md). Here the final index exceeds two.
Take a prefix n=x² of exact powers in increasing prime order, with
s=σ(n), d=2n−s, initially n=s=1. If the next prime is q then
both n and nq must be deficient. For n with at most one base, nq
has at most two bases. Otherwise n≥225, and if nq is nondeficient,
the excess of nq² is q times the excess of nq plus s, hence at
least 225. Every multiple of an abundant number has at least its
excess by scaling proper divisors, a contradiction. This proves
the deficiency claims even without assuming a least counterexample.

Thus q>s/d. With only one remaining base q, the saturation bound
(s/n)q/(q−1)>2 gives q<1+s/d. The only possible integer is
floor(s/d)+1, and reducing modulo q requires q|s−E. Check all
its even powers within the size bound X directly. An exact hit
raises an assertion.

With two or more remaining bases take successive primes starting
at q, product P and saturated index U/V including the actual prefix.
Stop at the first j≥2 with U>2V. The actual tail has at least j
bases and its root is at least P. If P exceeds L=floor(√X/x)
first, this and all larger starting primes fail by monotonicity.
Use the additional lower bound of [almosttree](almosttree.md)
on the product beyond q. For each prime t above q through 1000,
the cost is t^i with i the first positive index whose local sum
passes the necessary small-prime and Jacobi tests, stopping at 25
if none has passed. Fill j−1 more slots with the first prime above
both q and 1000. The smallest j−1 costs give a lower bound on
the root beyond q, as does P/q. Both lower bounds at q apply to
the tail beyond any larger starting prime as well.

For each allowed q^a in the root, update n to n'=n q^(2a),
s to s'=s σ(q^(2a)). Stop at nondeficiency or when q^a times
the least integer above s'/(2n'−s') exceeds L, since a further
base is required. Both failures persist as a increases.
The recursion checks conflicts between prefix sums and prime bases
with the shared-prime qualifications above.

For N=n z², (2xz)²≡−2E modulo s. For every local sum remove
the primes of E in the shared cases. The Jacobi symbol of −2E
on the remaining odd modulus must be 1. Exclude known prime factors
where −2E is not a nonzero square. The code uses trial primes
below 4000 and FLINT factorization, discarding unproved factors
and those over 180 bits from further tests. Combine the known
prime powers into H|s. If H>L, lift the two square roots of −2E
at each prime to its power, divide by 2x and combine all signs
by the two-list CRT calculation of almosttree. No possible
residue for z through L excludes the whole remaining branch.
Partial factorization only weakens this test.

## Reproduction

Run with python-flint and assertions enabled from this directory.

    for e in $(seq 3 2 31)
    do
        python3 -B oddprimegap.py "$e" 60 600000
    done
    python3 -B oddprimegap.py 3 160 1000000
    python3 -B oddcontrols.py

[Search log](oddprimegap.log) gives E, decimal exponent of the
cutoff and counts. The final argument of each search is a node
cap that raises an error on exhaustion. The excess-three run
visited 459,296 nodes and discarded 384,001 by CRT.
[Controls](oddcontrols.py) compare the CRT threshold with direct
enumeration and use sets of sums to check the mixed-prime rule.
[Results](oddcontrols.log) give 1,752 remainder comparisons and
4,500 mixed-prime checks. These controls do not independently
reproduce the traversal. No Lean verification is claimed.
