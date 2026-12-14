# A quadratic logarithmic bound on primitive odd weird numbers

Let n be odd and weird with every proper divisor deficient, e=σ(n)−2n,
g=gcd(n,e), K=n/g and L=ceil(log₂ K). Write d=ω(n). Then

    d < 100 L²,
    log₂ n ≤ 1000 L².

Thus K ≥ exp(Ω(√(log n))). This applies to every possible
least odd weird number, without restrictions on the excess, prime
support or exponents. It supersedes the growth rate in
[denomgrowth](denomgrowth.md). It does not exclude small absolute
excess, and does not apply to arbitrary multiples. This is an ordinary
proof for review.

## Preliminary bounds

By [prime deletion](../PrimitiveExcess.lean), for every p^a exactly
dividing n, e<2n/p^a. So e<n, and e/g≥2 since e cannot divide n.
Consequently p^a<K, L≥2, and σ(n)=gb with b<3K. At most L+2
bases have odd exponent, by taking powers of two in σ(n).

Call S_p=1+p+⋯+p^a a local sum. Remove at most L+2 sources p so
that the product of the remaining S_p divides n. Indeed while a
valuation exceeds its allowance in n, delete one contributing source.
The sum of positive valuation excesses starts at Ω(b)≤log₂ b,
where Ω counts prime factors with multiplicity.

## Building the initial interval

Let H be a positive integer ≤L. Suppose we have more than 44L
remaining sources p>2^(H/2) each with a chosen prime r_p>2^(H/2)
dividing S_p.
Mark p and r_p at source p. They differ since S_p≡1 mod p.
Draw arrows from i to other sources j whenever one of i's marks
occurs in {j} ∪ supp S_j. Each mark occurs in fewer than 2L/H
local sums by product divisibility, and as a source at most once.
Thus outdegree is at most 4L/H+1. In every induced undirected
graph some vertex has degree at most 8L/H+2. Greedily retaining it
and deleting its neighbors yields at least 4H independent vertices
if there are more than 44L sources.

For s such independent sources expand, separately for every nonempty subset I,

    ∏_{p∈I} (S_p − p − p² − ⋯ − p^a) = 1.

Each term up to sign is a divisor of n. Selected source primes do
not occur in any selected sum, and all the sums divide n jointly.
All terms across all expansions are distinct. The private mark r_p
detects the S_p choice, and the valuation at p detects a power
choice including its exponent. If neither is present, p was omitted.
Choosing either the positive or the negative group independently
in each expansion gives an integer interval [A,A+W] with

    W=2^s−1,      A+W ≤ (3K)^s.

Indeed the total weight including the empty expansion is ∏ 2S_p
and S_p<3K/2. All these terms divide
T=∏ p^a S_p over the selected sources, with T|n. We arrange T<n
below, making all terms proper divisors.

## Translating with pairs of repeated prime powers

Let Q be the full part of n on k primes excluding the smallest
L prime bases of n. For each such prime p_i with exponent a_i, put
c_i=1+v_{p_i}(T). Require c_i<a_i and p_i^c_i p_j^c_j≤W for all
distinct pairs.
Let m=n/Q. Suppose

    binom(k,2) ≥ 6d,     e ≥ A.

Then n is pseudoperfect, a contradiction. Here m≥2^L≥K.
For real 1≤z≤m,

    ∑_{c|m, c≤z} c ≥ z/(2d).

Indeed, for each prime p of m with preceding full prefix v in m,
p≤2d σ(v). For the first L primes the prefix agrees with n's.
Abundance and saturation give
1/(2v) ≤ 1−σ(v)/(2v) < ∑_{r|n prime, r≥p} 1/r ≤ d/p
by multiplying the factors 1−1/r. Later v≥K. The displayed
truncated bound follows by induction. At a new power p^a take the
least j≥0 with z/p^j≤v. If z/p^j≥1 use induction scaled by p^j.
Otherwise j≥1 and the entire preceding layer p^(j−1)σ(v) suffices.

For W≤y≤e and each pair p_i,p_j of Q, choose a divisor t of Q.
Start at p_i^c_i p_j^c_j. Increase the two exponents to their full values
minus one, then all other exponents to their full values, one prime
factor at a time in a fixed order. Stop just before exceeding y or
at the final value Q/(p_i p_j). At most three coordinates of t
are strictly between zero and full, including both distinguished
ones. Thus any t occurs for at most three pairs.

If y/t≤m, the proper divisors tc with c|m and tc≤y contribute
at least y/(2d) by the truncated bound. Otherwise, when stopped by
an attempted multiplication, t>y/K so tm>y, impossible. At the
final value we have tm=n/(p_i p_j)>e/2 by prime deletion since
p_i p_j≤max(p_i²,p_j²). Thus the full layer also suffices.
Different t give disjoint layers. Each exceeds the valuation of T
at both distinguished primes, so none of its weights occurred in the
initial interval. Summing proves that the proper divisor weights ≤y
not dividing T have total ≥y.

Adjoin all proper divisor weights not dividing T up to e in increasing
order. Those ≤W fit immediately. At any larger weight x the left
limit y↑x gives earlier total at least x, so translation preserves
the interval. It reaches e by the estimate at e, or immediately
if e<W. Complementation among proper divisors gives the claim.

## Choosing the two sets

First suppose d≥100L². Apply the construction with H=L, allowing
all remaining sources and arbitrary marks, using the weaker bound
that each mark occurs in at most L sums. Thus outdegree ≤2L+1,
and s=2L independent vertices exist since d−L−2>2L(4L+3).
They touch at most 2L(L+2) bases since S_p<2^(L+1).
After excluding these, the first L primes, and odd exponents, at
least d/2 remain for Q, more than sufficient for the pair bound.
For these primes c_i=1 and the starting pair is below 2^(2L).
Also e≥n/K and log₂ n≥d, so e>(3K)^(2L). This proves d<100L².

Now suppose log₂ n>1000L². Order the bases increasingly and take
the shortest prefix whose product of full powers has log₂ at least
200L². Write P for its last prime and H=ceil(log₂ P)≤L. The prefix
has log₂ mass less than 200L²+L.

Consider remaining sources strictly beyond P. Their local sums have
combined log₂ mass at least log₂ n−200L²−L−(L+2)L, since each
sum exceeds its corresponding full power. Of this, at most 200L²+L
can be supported on primes ≤P, since the product divides n. Hence
more than 44L sources admit a mark above P, using log₂ S_p<L+1.
Both marks exceed 2^(H/2) since H≥2. Choose s=4H independent
sources. Then log₂ T ≤ 4H(2L+1) ≤ 10HL.

Select Q within the prefix. Discard the smallest L primes and the
odd exponents, losing at most (2L+2)L bits of full powers. Discard
primes with v_p(T) log₂ p > H, at most 10L primes costing at most
10L² bits. Finally discard those with v_p(T)≥a−1. As a≥2, this
costs at most 2 log₂ T ≤ 20L² bits. More than 100L² bits remain,
so k>100L and binom(k,2)≥6d by the first bound. For every retained
prime c_i<a_i and p_i^c_i<2^(2H), giving the required starting
pair bound. Again e≥n/K>(3K)^(4H). Translation finishes the proof.

## Controls

Run python3 -B exchange.py with assertions enabled. The checks
expand the signed identities with a shared prime in two sums, and
test the pair construction at all transition points of small exponent
vectors. They do not establish the general inequalities by enumeration.
