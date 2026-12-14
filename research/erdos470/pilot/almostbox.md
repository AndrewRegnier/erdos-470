# Odd almost-perfect numbers require seven primes, or eleven without 3

Suppose M>1 is odd and σ(M)=2M−1. Then

* If 3 divides M, at least seven distinct primes divide M.
* If 3 does not divide M, at least eleven distinct primes divide M.

There is no size limit or exponent cutoff. This computer-assisted
argument improves the [previous exclusion without 3](almosttight.md).
There is no Lean certificate or assertion of literature priority.

## Consequences for Erdős 470

If N has excess two and N=pM with p prime larger than M>1, then
p=2M−3 and σ(M)=2M−1 by [the dominant prime identity](../dominant_prime_power.md).
Here 3 cannot divide M since that would force p=3. Hence N has
at least twelve distinct prime factors. This includes every such
dominant linear case, regardless of the powers in M.

Alternatively suppose m is odd with σ(m)=2m−2 and m−2 prime.
If m=pM with p prime larger than M, then p=2M+1 and σ(M)=2M−1
by [minuspower](minuspower.md). M=1 gives m−2=1, and the square
M must be divisible by 3, since otherwise 3 divides p. Thus the
odd weird number m(m−2) constructed this way needs at least nine
distinct primes. Indeed m−2 is coprime to m. Neither corollary
requires a dominant power in M itself.

## Exponent search

[almostbox.py](almostbox.py) tries each exact support size separately.
M is square by parity of its divisor sum, and gcd(M,σ(M))=1.
Every prime dividing σ(M) is ±1 modulo 8 since 2M≡1 there.
We keep a prefix with minimum product n and s=σ(n). Each included
base has a fixed positive even exponent or an open one that may rise
in steps of two. The minimum is a divisor of the target, so d=2n−s
must be positive by monotonicity of the index I(n)=σ(n)/n.
At full support, d=1 and n>1 would already be a hit, raising an
assertion before local pruning.

For a selected open coordinate with power w=p^a and local sum H,
raising the minimum by two multiplies w by p² and adds wp+wp² to H.
The other branch fixes the power, allowed only if gcd(H,n)=1
and H passes necessary residue tests. These use H≡±1 modulo 8,
a product of excluded primes below 2000, and factorization for
H below 10^20. Later inserted bases cannot divide F, the product of
fixed sums. The upper index u/v of the prefix uses p/(p−1) on
open coordinates and H/w on fixed ones. With no missing bases,
u/v<2−1/n rejects the box. The choice of when to split a power
instead of adjoining a prime affects performance only.

For k≥1 missing bases the next prime q exceeds s/d since nq is
deficient. It exceeds the last chosen prime, using 3 as the lower
boundary also when 3 is excluded. Call the resulting integer lower
bound l. The target index is at least 2−1/(n l^(2k)) and strictly
less than (u/v)(l/(l−1))^k. A second version replaces the k copies
of l by the first k primes after the last base. The comparison is
valid using each list for both the minimum size and maximum index.
When Δ=2v−u>0, multiplying 2−1/q² < (u/v)(q/(q−1))^k
by (1−1/q)^k and applying Bernoulli gives q≤(2k+1)v/Δ.

## Final prime and pair

For the actual completed prefix b before the last prime r, put
D=2b−σ(b) and R=2b/D. If r^a is the final power, then

    1 = D+(Dr−2b)(1+r+⋯+r^(a−1)),
    0 ≤ R−r = (1−1/D)/(1+r+⋯+r^(a−1)) < 1/r.

This sharp interval works because a≥2. In particular for one
remaining prime and Δ>0 the upper endpoint h=floor(2v/Δ) suffices.
As R≥2n/d, reject when h+1/l≤2n/d. For a fixed prefix the last
prime divides s+1 by reducing the target modulo that prime.

For two remaining primes q<r let A=2n/d and B=2v/Δ with Δ>0.
Keep q≤B unconditionally in the pair test. For q>B, bounding the
index of the new q power below by I(q²) and above by saturation gives

    A(q−1)/(q−A+(A−1)/q²) ≤ R ≤ B(q−1)/(q−B).

The left denominator may be enlarged by replacing (A−1)/q² with
1/(q+1), since A<q. [squarepair.py](squarepair.py) and
[squarefast.cpp](squarefast.cpp) round A down and B up on a
2^−48 grid and round 1/(q+1) up. The floor of the upper bound
must exceed q and, after adding 1/q, reach the relaxed lower bound.
The last argument 0 of candidates selects this tolerance. This
routine sieves q for primality and retains uncertain comparisons.
All calls completed within its checked range and capacity.

The [alternate filter](almostcheck.cpp) uses
Y=1−I(prefix)/2 bounded below by L and above by H on a 2^−64 grid.
When qL>1 it checks the largest odd integer below or equal to
(q−1)/(qL−1) against the lower bound

    q² / (H(q²+q+1)−q−1).

Here the upper bound saturates q and the lower one uses q² exactly.
The integer must exceed q and be within 1/q of the lower bound
or above it. Integer division with remainder checks the tolerance.
The numerator and denominator after scaling fit in 128 bits since
q<2^31. This filter tries odd q with a small divisibility prescreen
and [almostcheck.py](almostcheck.py) checks retained primes via
FLINT. The two runs share the Python recursion and the mathematical
last-prime relation. They independently implement the pair filter.

## Evidence

[Main log](almostbox.log) · [Alternate log](almostcheck.log).
The first two fields are rank and whether 3 is included. All 16
rows completed in each run. At rank ten excluding 3 the two runs
visited 2,016,342 and 1,670,908 nodes respectively. At rank six
including 3 they visited 48,060 and 41,564. A trial of rank seven
including 3 exceeded the main pair routine's range. It is open.
No partial run is counted. Higher ranks are also unresolved.

Replay from this directory on macOS with python-flint and assertions
enabled. The node cap raises an exception on exhaustion.

    work=$(mktemp -d)
    clang++ -O3 -std=c++17 -dynamiclib squarefast.cpp -o "$work/main.dylib"
    clang++ -O3 -std=c++17 -dynamiclib almostcheck.cpp -o "$work/alt.dylib"
    export PAIRLIB="$work/main.dylib" ALTLIB="$work/alt.dylib"
    python3 -B -c 'from almostbox import search
    for t,end in [(1,6),(0,10)]:
        for k in range(1,end+1): search(k,t,3000000)'
    python3 -B almostcheck.py
