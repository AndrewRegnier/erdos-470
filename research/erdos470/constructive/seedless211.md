# Primitive abundant numbers with no qualifying seed

Call a number seedless here if no deficient divisor satisfies the
seed, spacing, size, common divisor and fringe requirements of
[Run 208](run208.md). The final square margin and the ability to
append the remaining primes play no part in this definition.

[Serial enumeration](seedless211.py) found 21 primitive abundant
numbers coprime to 6 through 10¹¹. Exactly two are seedless,
5391411025 and 33426748355. Both are pseudoperfect by the
[excess certificates](seedless211.log). The packing bound from
[Run 210](run210.md) now targets index 2 and stops at the first
nondeficient prefix. All proper divisors lie under a one-prime
deletion, where index is largest among divisors of that deletion.
Thus testing the deletions suffices for primitivity and for
ruling out the necessary seed bound 100m≤51σ(m). Whenever some
deletion meets that bound for a primitive example, the program
checks a full certificate on such a deletion. The necessary bound
uses the gap from 1 to the smallest prime on composites, and the
size condition excludes primes and 1 even with G=2.

## Arbitrarily large least prime

For any Y≥5, build A greedily from primes ≥Y in increasing order,
accepting q if no earlier accepted p divides q+1. Then

    ∑_{p∈A} 1/p = ∞.

Here is an argument using the prime number theorem in progressions,
Brun–Titchmarsh and the classical Selberg upper-bound sieve.
Assume convergence. The product δ of 1−1/(p−1) over A is positive.
For any fixed cutoff H, the primes q≤x avoiding the exclusions from
p≤H in A have relative lower density at least δ among primes, by
the Chinese remainder theorem and the prime number theorem in fixed
progressions.

Take 0<ε<1/4. For p in A with H<p≤x^(1−ε), the total number of
exclusions by the union bound and Brun–Titchmarsh is at most

    (2x/(ε log x)) ∑_{p∈A, p>H} 1/(p−1).

For larger p write q=kp−1, with k even and 2≤k≤2x^ε, ignoring
q=2. Uniformly in this range the number of prime pairs p,kp−1
with p≤(x+1)/k is

    ≪ x/(φ(k) log² x).

For clarity, put X=(x+1)/k and sieve n≤X against prime divisors
of n(kn−1) up to z=X^(1/10). There are ρ(l)=1 forbidden residue
classes at primes l dividing k, and 2 at the others. The standard
Selberg upper bound with weights supported through z gives

    X/G(z) + O(∑_{d≤z²} μ²(d) 3^ω(d) ρ(d)),
    G(z) = ∑_{d≤z} μ²(d) ∏_{l|d} ρ(l)/(l−ρ(l)),

with ρ extended multiplicatively on squarefree d. The error is
O(z² log⁵(2z)) by the sixfold divisor function. Pairs involving
a prime ≤z cost O(z). For a sufficiently small fixed c>0,
restrict the Euler product to l≤z^c. Under its normalized weights
the expected log d is ∑ρ(l) log(l)/l ≤ 2c log z+O(1) by Mertens.
At least half the mass lies at d≤z. The product over l≤z^c
of (1−ρ(l)/l)⁻¹ is at least

    (φ(k)/k) ∏_{l≤z^c} (1−1/l)⁻²,

giving the claimed uniform bound. Finally ∑_{k≤K} 1/φ(k) ≪ log(2K)
by expanding k/φ(k)=∑_{d|k} μ²(d)/φ(d). Thus large p cost
O(ε x/log x) for fixed ε and sufficiently large x, with absolute
implied constant.

Choose ε small compared with δ, then H large, then let x grow.
A positive lower proportion of primes survive all exclusions and
hence belong to A. Partial summation contradicts convergence.

Stop multiplying A in order at the first product N of index >2,
which exists by divergence. No prefix is perfect since every
nontrivial product d of these primes satisfies gcd(d,σ(d))=1.
Deleting the largest prime leaves the largest proper index, so N
is primitive abundant. Every divisor d>1 has gcd(2d,σ(d))=2,
whereas every composite d requires G≥Y−1. Thus N is seedless.
This argument makes no assertion about weirdness of the family.
