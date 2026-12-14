# A power lower bound for the number of primes in the divisor sum

Let n be abundant, P its least prime factor and s=ω(σ(n)), the
number of distinct primes dividing its divisor sum. All logs are
natural. Write H for the product of just those full powers p^a
in n for which the **least prime factor of a+1 is at least 128s²**.
Use H=1 for an empty product.

For each fixed 0<ε≤1 and all sufficiently large P,

    log H ≤ P^(4−ε)   implies   s > P^(ε/100000).                 (1)

This includes log n≤P^(4−ε). There is no restriction on the
number or sizes of exponent-one factors. In particular if n is
squarefree, or the exponents are bounded by any fixed constant,
then s>P^(1/100000) eventually, regardless of the size of n.
For bounded exponents use the unconditional growth below to see
that H=1 eventually. At excess two this concerns the prime divisors
of 2(n+1). No assumption on excess, primitivity or weirdness is
needed beyond abundance.

Without any size hypothesis, we also have

    s ≥ (1−o(1)) log P / log log P.                               (2)

This doubles the leading constant from the [earlier uniform
estimate](../uniform_smooth_sigma.md) by using the full amount
of reciprocal mass needed to reach abundance. The exponent in
(1) is conservative. These asymptotic results do not exclude
numbers with small P, or those with sufficiently many divisor-sum
primes. Ordinary proof for review, outside Lean.

## How much must come from large primes?

For fixed 0<η<1, the saturated index from all primes between P and
P^(2−η) is 2−η+o(1) by Mertens' product theorem. As
σ(n)/n≤∏_{p|n}(1−1/p)^(−1), abundance implies

    ∑_{p|n, p≥P^(2−η)} 1/p ≥ log(2/(2−η))−o(1) ≥ η/2−o(1).       (3)

Here replacing −log(1−1/p) by 1/p costs O(1/P) in total.

For (2), suppose s≤(1−ρ)log P/log log P for fixed 0<ρ<1.
In a bin [Y,2Y) with Y≥P^(2−ρ) the uniform count in the linked
note, section “The growth rate forced by rough abundance”, bounds
the log of the number of eligible bases by

    (2s+2) log U + O(s+log(1+log U)),    U=1+log(2Y).

Its hypotheses apply because at each p^a exactly dividing n,
G_ℓ(p)=1+p+⋯+p^(ℓ−1) divides σ(n) for any prime ℓ|a+1.
Since log log Y / log Y decreases eventually, dividing the bound
by log Y gives at most 2(1−ρ)/(2−ρ)+o(1)<1 uniformly.
Summing dyadic bins gives o(1) reciprocal mass, contradicting (3).
Only (2) here uses the earlier linear forms in logarithms.

## Proof of (1) — long lengths

Suppose s≤P^δ with δ=ε/100000. Set S to the primes of σ(n).
At each p choose the least prime ℓ dividing a+1. Every prime factor
of G_ℓ(p) belongs to S. Work on dyadic bins [Y,2Y) starting at
Y₀=P^(2−ε/4). Call ℓ≥128s² long.

For each long base assign a prime r in S with
r^v ≥ Y^((ℓ−1)/s), v=v_r(G_ℓ(p)). It cannot be ℓ, which
occurs to exponent at most one for odd ℓ. At most one base in
the bin can have each pair (ℓ,r). Indeed for two distinct bases
and the smaller assigned valuation v, both are ℓ-th roots of unity
modulo r^v. There are at most ℓ such roots by simple lifting.
But for k=floor((ℓ−1)/(4s)), all products of the two bases with
nonnegative exponents summing to at most k are distinct, less than
r^v and such roots. Their number (k+1)(k+2)/2 exceeds ℓ.
See also the [root packing argument](../smooth_length_escape.md).

Thus if m long bases occur in the bin, each positive integer ℓ−1
occurs at most s times. Their sum is at least m²/(2s), by sorting.
Since a≥ℓ−1, we have

    m ≤ √(2s log H / log Y).

Summing m/Y over bins bounds the long reciprocal mass by
O(P^((4−ε+δ)/2)/Y₀)=o(1). This step charges only powers in H.

## Short lengths — first remove large prime powers

Now ℓ<128s². For r≠ℓ dividing G_ℓ(p), the order of p modulo r
is ℓ, whence r≡1 mod ℓ. Modulo any r^j the polynomial has at
most ℓ−1 roots, all units, by simple lifting. For r=ℓ odd there
is only the class 1 modulo ℓ and no lift to ℓ² by binomial
expansion. For r=ℓ=2 the polynomial is x+1, with one class
at every power. These bounds apply to candidate prime bases, and
in fact to unrestricted integer inputs.

If some r^v exactly dividing G_ℓ(p) exceeds Y^(1/4), take the
least power of that r exceeding Y^(1/4). For fixed r,ℓ at most
ℓ(1+Y^(3/4)) integers in the bin occupy its root classes.
Summing over S and all short ℓ costs O(s^5 Y^(3/4)).
Their total reciprocal mass over the bins is o(1).

## Short lengths — two different divisor-sum primes

For the remaining bases at fixed ℓ define

    W_r(p) = ∑_{j≥1, r^j≤Y^(1/4), r^j|G_ℓ(p)} log r.

The sum W over r in S equals log G_ℓ(p)≥(ℓ−1) log Y. Since
each term W_r≤(log Y)/4, the ordered terms at distinct primes give

    ∑_{r≠t} W_r(p) W_t(p) ≥ W²−W(log Y)/4
                           ≥ (3/4)(ℓ−1)²(log Y)².               (4)

To upper bound the sum over p, include every prime p in the bin.
For distinct r,t the two root conditions specify at most (ℓ−1)²
unit classes modulo r^j t^k≤√Y by CRT. By the classical
Brun–Titchmarsh inequality π(x;m,a)≤2x/(φ(m)log(x/m))
for x>m and unit a, each costs at most
8Y/(φ(r^j)φ(t^k)log Y). Expanding (4) thus bounds the count by

    (32/3) Y/(log Y)³ · A_ℓ²,
    A_ℓ = ∑_{r∈S, r=ℓ or r≡1 mod ℓ} ∑_{j≥1} log r / φ(r^j).

The diagonal removal matters: the two congruences now always have
coprime moduli.

### Summing the weights over the lengths

We give constants to keep track of δ. Since ∑_{j≥1}1/φ(r^j)
=r/(r−1)²≤4/r, we claim

    A_ℓ ≤ 400 (log(2s) + log²(2ℓ)) / ℓ.

The term r=ℓ before the factor 4 costs log ℓ/ℓ. For r≤ℓ²
in the progression use r=1+iℓ and the harmonic bound, giving
at most 2 log ℓ (1+log ℓ)/ℓ. For ℓ²<r≤(sℓ)² use bins
(u,2u] starting at ℓ². Brun–Titchmarsh gives at most
16u/(ℓ log(2u)) primes per bin, hence at most 16/ℓ in weight
per bin. There are at most 1+2 log s/log 2 bins. Finally for
r>(sℓ)² use at most s terms and monotonicity of log r/r to
get at most 2 log(sℓ)/ℓ. Together these imply the claim.

Since ∑_{k≥2}1/k²<1 and ∑_{k≥2}log⁴(2k)/k² converges,
summing (4)'s counting bound gives at most

    Y/(log Y)³ · (4·10⁶ log²(2s) + O(1))

remaining bases per bin. The dyadic sum of 1/(log Y)³ from Y₀
is at most 1/(log Y₀)² eventually, by comparison with its integral.
The reciprocal mass is consequently at most 10⁷δ²+o(1).
This is strictly below ε/8, contradicting (3) with η=ε/4
after adding both negligible contributions. This proves (1).

## Controls

Run `python3 -B supportpower.py`.
[Replay](supportpower.py) · [Output](supportpower.log).
The checks exercise root counts, lifting, products of two moduli,
the long-length thresholds, the ordered mass inequality and sample
exponent margins. They do not prove the analytic estimates, supply
an effective numerical starting point or establish an odd witness.
