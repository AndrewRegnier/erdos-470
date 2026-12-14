# A fixed core with two unbounded prime powers

For m = 3·5⁴·7·23²·211 = 1,464,999,375, primes 150,000 ≤ p < q and any positive a,b, the number m pᵃ qᵇ cannot be weird. This is an ordinary argument with an exhaustive integer calculation in tail.py. Lean verification is open.

The source screen picked the smallest upper abundancy ratio among the literal cases in coverage.sqlite. Its tail starts at 155,691. This argument covers 20 nested literal targets in one rank-seven file, with that same fixed core, two tail primes and a starting value at least 150,000. The file also contains other obligations.

## Restrict the primes

Write S = σ(m) = 2,929,962,112 and D = 2m − S = 36,638. Abundance requires S p q > 2m(p−1)(q−1) by bounding both geometric series by their infinite sums. Hence q < 2m(p−1)/(Dp−2m). The denominator is positive here and the derivative has the sign of D−2m < 0. Substituting 150,000 bounds q by 171,296. Trial division yields 1,760 primes in the interval and the strict inequality retains 718,035 pairs.

## Obtain an interval of subset sums

Proper divisors of m have subset sums covering [L,H] = [18, 1,464,962,719]. The script multiplies out the divisor list, then computes a bitset for divisors below 12,000. It checks every bit from 18 to the seed sum minus 18. Each subsequent proper divisor d is at most the current interval width plus one. The interval and its translate by d therefore join. Its final upper endpoint is S−m−18.

For t = pⁱ qʲ, let T = σ(t)−t. For each proper divisor u of t, use weights u times the proper divisors of m. Unique factorization makes these sets disjoint. Their subset sums contain u times every integer from L to H. Process the scales in increasing order starting at 1. For any new u, dividing u by a prime factor gives an earlier scale at least u/q. The accumulated interval thus has width at least (H−L)u/q ≥ u−1. Translating it by uL, u(L+1), …, uH gives an unbroken interval. In total we cover [LT, HT].

## Reduce all exponents to four classes

Set i = min(a,2), j = min(b,2). For each pair (i,j) in {1,2}², bound each exponent-one index by (r+1)/r and each other index by r/(r−1). If the product with S/m is at most two, the class cannot be abundant. For every other class the script checks LT ≤ ST−Dt ≤ HT at the capped exponents. The middle expression equals σ(mt)−2mt. Removing a subset with this sum from the proper divisors of mt leaves a representation of mt. Scaling that representation by p^(a−i) q^(b−j) proves pseudoperfection of the original number.

For clarity, scaling uses only divisibility. If the representing proper divisors are d₁,…,dₖ and the scale is c, then cd₁,…,cdₖ remain distinct proper divisors of cmt and sum to cmt. There is also an independent uniform check on the upper endpoint. For any exponents, T/t ≤ (150000/149999)²−1 < D/(m+18), so ST−Dt ≤ HT. The script checks the strict inequality by cross multiplication and checks H−L ≥ 171,296 for the interval joins.

The replay covers 2,871,862 classes by subset sums and 278 by the index bound. The smallest lower-end margin is 48,660,348. Reproduce with python3 research/erdos470/pilot/tail.py.
