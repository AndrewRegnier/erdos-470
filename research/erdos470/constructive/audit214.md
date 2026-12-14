# Run 214 — Independent audit and sharpness of the dense window

**Verdict.** The [Run 213 window](dense213.md) passes written review,
including the variant with a reciprocal mass hypothesis in place of a
bound on Q. The strict inequalities in the statement are important.
This review checks application of published results and the argument
using them. It is not a machine proof. The construction at the end
shows the limiting exponent is optimal for uniform interval coverage.
Actual excesses need separate analysis.

## Published input and selection

I checked [Bringmann and Wellnitz, Definitions 3.1–3.2 and Theorem
4.2](https://arxiv.org/html/2010.09096#S4.Thmtheorem2). With n
distinct primes in [X,2X), multiplicity 1, maximum M and sum U, the
required density is n²≥Cδ M with Cδ=O(log(2n)). The forbidden
condition is at most Cα U/n² elements outside the multiples of
some integer d>1, where Cα is absolute. Since n≥X/log² X,

    n²/(M log(2n)) → ∞,       (n−1)n²/U → ∞.

Every d>1 divides at most one member. The theorem therefore supplies
a full integer interval with radius B=⌈Cλ M U/n²⌉=O(X log² X),
where Cλ is absolute. In particular B=o(U). All constants may be
large. No randomness or equidistribution of the selected primes
is assumed.

Write H=P^a in the main theorem and H=max(P,log Q) in the variant.
In both cases log Q≤H. For sufficiently large P the seed m is
coprime to T. The tail saturation bound and

    ∑_{p≥P} [−log(1−1/p)−1/p] = O(1/P)

give the stated lower bound on reciprocal mass. Mertens' formula
on [P,P^a) and (Q^b,Q] costs at most log a−log b+o(1) in total,
also for a=1 or overlapping intervals. In the variant the available
mass above H is already ≥δ and only the upper interval costs mass.
For Y=H·2^i and f(Y)=max(Y/log² Y,16H/log Y),

    ∑ f(Y)/Y ≤ ∑ 1/(log H+i log 2)² + 32/log H = O(1/log H).

This controls any subset, including a different subset for each
divisor z. Thus a dense X exists. The largest dense X has X≤Q^b,
even when the block is truncated at Q^b. The reciprocal cost of
discarding (X^β,2X] is −log β+o(1), uniformly since X≥H→∞.
The discarded tail above 2X has negligible mass by maximality.
The strict lower bound on b permits β<1 close enough to 1 to
leave a fixed positive mass in both versions. The initial width is
≫X²/log² X, hence exceeds 4mX^(2β) and 2mB eventually. The strict
inequality b<γ absorbs the logarithm in B.

## Product exchanges and interval assembly

For z≥4X^(2β), z a proper divisor of T, either the retained primes
dividing z or the ones absent from z carry a fixed positive mass.
The dense blocks of that class retain a fixed positive mass by the
same uniform estimate. In a selected block Y, the exponent j in the
proof satisfies

    2≤j≤2+H/log Y≤2+n/16≤n/8

for large P, since n≥Y/log² Y→∞ uniformly. From the product formula
for binomial coefficients and monotonicity of x log(n/(2x)) up to
n/8 one gets

    binom(n,j)≥(n/j)^j,       (n/(2j))^j/Y ≥ n²/(16Y) → ∞.

Consequently the total of the earlier digits divided by z actually
tends to infinity uniformly. In the absent case the first partial
product d≥4Y² satisfies d<4Y²Q and (2Y)^j≤d<(2Y)^(j+1). Every
replacement product u is strictly smaller than d since its primes
are <2Y. Distinct u give distinct divisors (z/d)u of T. Their total
relative weight is at least (n/(2j))^j/(2Y). In the present case
tz divides T for a prime t dividing T/z, even when t divides z.
For Y≤t the choice Y^(j−1)≤t<Y^j gives distinct smaller divisors
tz/d with relative total at least (n/(2j))^j/Y. If all the dense
blocks of that class start above t, the individual swaps tz/p
give relative total at least t times the fixed remaining mass.
There is no need for disjointness between different z.

The construction keeps each digit exactly once. Before processing
scale z every smaller scale w has its entire block of mass Sw
present, including primes used in the initial interval. For large
z≥2B in the exchange range even twice z in earlier scales suffices,
including when m=1. All other scales fit the initial width. When
m>1 the last block at T uses only proper m-divisors. Since G<D,
abundance implies S(σ(T)−T)−2B+1≥GT for large P, as T/B→∞.
Integer adjacency permits equality of width and step. Complementing
is valid since N≥Q>Q^γ. No assumption of primitive abundance or
squarefreeness enters. The simultaneous floor application also
checks out since n log X≥16H and X≤Q give X^(n−1)≥Q^15 after
deleting any one prime power.

## Sharpness for intervals, even at primitive first crossings

Fix the same m as in Run 213, with S=σ(m), and 1≤a<2m/S. Let
θ=aS/(2m). For every fixed 0<γ<θ there are arbitrarily large P
with a primitive abundant N=mT satisfying Q≤exp(P^a) for which
the asserted interval with radius Q^γ fails. The tail T can be
squarefree. In particular m=1 gives primitive odd squarefree
examples. This also precludes any uniform polynomial-in-P radius.

Take P through large primes. If a=1 put C=mP. If a>1 put

    H=P^a/log P,      C=m ∏_{P≤p≤H} p.

In both cases the index σ(C)/C tends to aS/m<2 by Mertens and
the vanishing correction ∏_{p≥P}(1−1/p²)→1. Also log σ(C)=o(P^a)
by the prime number theorem, or directly for a=1. Choose fixed
0<b<θ, put Y=exp(bP^a), and append consecutive primes from Y
until first abundance at Q. This occurs by exp(P^a) since the
index through that point tends to aS/(mb)>2. At the first
crossing the index tends to 2, as the final multiplier is 1+1/Q.
Mertens on the appended interval now gives

    2+o(1) = (aS/m+o(1)) log Q/log Y,
    log Y/log Q → θ.

No prefix after the first appended prime is perfect. Its largest
prime cannot divide σ(C) or any earlier appended prime plus one.
Deleting Q leaves the largest index among single deletions of
squarefree tail primes. Deleting any one copy of a fixed seed prime
loses a fixed index factor >1, eventually larger than 1+1/Q.
Thus every proper divisor is deficient.

All divisors below Y are divisors of C. Therefore every integer
strictly between σ(C) and Y is missing from the subset sums.
In particular ⌊Y/2⌋ is missing, exceeds Q^γ and every fixed power
of P eventually, and lies below σ(N)−N−Q^γ by abundance and
N≥CQ. This rules out the proposed uniform smaller window even
if arbitrary composite digits and multiple stages are allowed.
It does not locate E relative to this hole, or prove sharpness
of the bound on E itself.
