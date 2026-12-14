# The dominant linear prime case requires many primes in its cofactor

Let n>1 be an odd square prime to 3 satisfying σ(n)=2n−1. The computation below excludes all such n having at most nine distinct prime factors even without requiring 2n−3 prime. It imposes no upper limit on n or the exponents.

Indeed in the [prime squarefree part equation](primewindow.md), D=1 with n=m² implies h=1. If h≥2, pn is deficient since σ(N)−2N=2 and deleting p leaves a deficit by the recurrence 2= p(σ(N/p)−2N/p)+σ(n), with σ(n)>2. Therefore p>2n−1. But p<2n by the index bound. So h=1 and p=2n−3, forcing 3∤n. Conversely such n with 2n−3 prime produces an odd weird number np by direct multiplication. Equivalently this addresses the [dominant prime](../dominant_prime_power.md) construction where p>n. It leaves higher ranks open.

## Exponent boxes

[almosttight.py](almosttight.py) works separately at every specified rank. An entry (q,w,o) fixes the base prime and specifies its exact power w if o=0, and any power w q^(2i), i≥0, otherwise. New prime powers begin at exponent two. The minimum integer n₀ has divisor sum s and positive deficiency D₀=2n₀−s, since the final number is deficient. The product F of frozen local sums must be coprime to n₀ since gcd(n,σ(n))=1. Every local sum is prime to 3 since n≡1 mod 3. Each prime l dividing it has 2n≡1 mod l, hence (2/l)=1 and l≡±1 mod 8. Thus every local sum is ±1 mod 8, and if the power is below 10¹⁸ we can also check every factor individually. Failing this or the coprimality check forces an open power to increase. A slot is frozen only after passing these tests.

At D₀=1 with no missing primes a higher exponent cannot help. For q^a exactly dividing n₀ the odd sum σ(n₀/q^a) is −1 modulo q and hence at least 2q−1. Thus the deficiency of qn₀ is q−σ(n₀/q^a)<0. The initial solver tests 2n₀−3 for primality directly. The strengthened run in [almostall.py](almostall.py) would stop on any D₀=1 at full support, irrespective of primality. It reached no such node.

## Prime bounds

Let u/v bound the index of the current support by retaining frozen factors and saturating open ones at q/(q−1). With k missing primes, multiply by the next k eligible saturated prime ratios, obtaining U/V, and multiply n₀ by their squares, obtaining M. The final index is strictly below U/V and at least 2−1/M. This gives the first rejection. Similarly a proposed next prime r bounds the remaining product by (r/(r−1))^k, with minimum size n₀r^(2k). This rejection persists for larger r. At k=0 only use the corresponding non-strict upper bound.

Suppose u<2v. The next prime r must satisfy r>s/D₀, since n₀r is deficient. Also 2−1/r² < (u/v)(1−1/r)^(−k). For r>k multiplication and Bernoulli give (2−u/v)r<2k+1, and the resulting weak upper bound also holds when r≤k.

For k=1 use the actual completed prefix a, S=σ(a), d=2a−S. For the final power r^j we have exactly

    1 = d + (dr−2a)(1+r+…+r^(j−1)).

Thus r≤2a/d≤2v/(2v−u). Combined with r>S/d this leaves at most one prime for a frozen prefix. The solver either enumerates the full prime range or splits an open exponent into its current value and all larger values. The heuristics choose only the order of these exhaustive splits.

## Checks

Use Python with python-flint and assertions enabled, running almosttight.py k 3000000 for each rank k. Only complete rows in [almosttight.log](almosttight.log) count. The variant with the wider final bound in [almostrank.py](almostrank.py) gives the same exclusion through nine. For the stronger statement run almostall.py with the same arguments for k=1 through 9. The [saved rows](almostall.log) total 38,386 nodes. This also treats every odd n>1 prime to 3 with σ(n)=2n−1, because odd divisor sum forces n square. The rank-ten attempts remain open. No Lean verification is claimed. For a direct check through seven, [primewindow.py](primewindow.py) verifies the following short argument.

At most six primes fail even with the largest possible index, obtained by saturating the primes from 5 to 19, and adding 1/25. With seven primes, omitting one of those six or taking the seventh ≥41 still fails after adding 1/(5·7·11)². This leaves those six and one of 23,29,31,37. Each of 7,11,13,17,19 requires exponent at least four because the exponent-two sum has an inert prime factor. With seventh prime 23 or 29 these minimum powers already give abundance. For 31 or 37, increasing the exponent of 5 to four would give abundance. Yet 5² forces 31 into the divisor sum, excluding 31, and for 37 the saturated index with 5² fixed is still too small.
