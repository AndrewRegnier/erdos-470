# Run 230 — An explicit prime block for the cube theorem

Let N be abundant with least and greatest prime factors P and Q.
Exponents are arbitrary. All logs are natural. If P ≥ 10⁹, then
for some X = 1000P · 2ⁱ, i ≥ 0, the distinct prime divisors in
[X,2X) up to and including Q^(4/5) number at least

    100R² + 16P,      R = ⌈(2X)^(1/3)⌉.

In particular if Q ≤ exp(P), one can reserve ⌈16 log Q⌉ primes
and still have at least 100R² for [Window229.cube](Window229.lean).
Even the reserved primes alone have product greater than Q^16.
The count itself requires no upper bound on Q.

## Reciprocal mass

Write F(t) = ∑_{p≤t} 1/p over primes. Use Rosser and Schoenfeld,
*Approximate formulas for some functions of prime numbers* (1962),
Theorem 5, in the weaker symmetric form

    |F(t) − log log t − B| ≤ 1/(2 log² t)    (t ≥ 286).

The Euler product gives log 2 < ∑_{p|N} −log(1−1/p).
Replacing each term by 1/p costs at most ∑_{n≥P} 1/(n(n−1))
= 1/(P−1). Discarding primes below 1000P costs at most

    F(1000P) − F(P) + 1/P
    ≤ log(1 + log(1000)/log P) + 1/log² P + 1/P < 0.291.

Discarding primes above Q^(4/5) costs at most

    F(Q) − F(Q^(4/5)) ≤ log(5/4) + (1 + 25/16)/(2 log² Q) < 0.227.

Here log P ≥ 9 log 10, so the first logarithm is at most log(4/3).
The retained mass exceeds 0.175, even allowing overlap of the cuts.

If every block failed the claimed count, the retained mass would
be bounded above by the sum over X of (100R² + 16P)/X.
Since X ≥ 10¹², R ≤ 1.261 X^(1/3). Thus this sum is at most

    160 (1000P)^(−1/3)/(1−2^(−1/3)) + 32/1000 < 0.110.

This contradiction proves the claim. In fact, blocks meeting the
count together carry more than 0.065 in reciprocal mass.

## Endpoint margin

For the unreserved set S, put U = ∑_{p∈S} p. The inequalities
R < X and 2X ≤ R³ < 2.01X give the cube hypotheses. Its loss
L = (8R²+R)R³ is less than 17R²X ≤ 0.17U since R ≥ 10⁴.
Hence [L,U−L] has span greater than 0.66U, in particular greater
than any one reserved prime. If b is reserved, S and bS are
disjoint sets of proper divisors of N, so the translates by b
times every integer in the same interval overlap and cover

    [(1+b)L, (1+b)(U−L)].

This is a starting interval only. The bound X ≤ Q^(4/5) by itself
does not put the cube loss below Q, and no propagation or excess
bound is asserted here.
