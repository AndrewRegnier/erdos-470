# Two simultaneous restrictions on the half-exponent at excess three

Suppose N=x²p^(2a) is odd and weird with excess three, p prime, p∤x and p^(2a)>x². By ../dominant_three_size.md and ../unit_quotient.md we use

    p≡1 mod 48,  a≡2 mod 24,
    2x²=G_{2a+1}(p)−3p,    σ(x²)=T=p^(2a)−3p+3,

where G_k is the geometric sum of length k. We use a≥26 in the numerical screen, relying on the earlier fourth-power exclusion. The following tests do not require an upper bound on p.

* Each prime ℓ dividing 2a+1 is 1,5,7 or 11 modulo 24.
* Each prime ℓ dividing a−1 that is 3 or 5 modulo 8 has **even** valuation 2b in a−1, and ℓ^b divides both p−1 and x.

For the first assertion, every prime r of G_ℓ(p) divides 2N+3, so r is neither 2 nor 3 (3∤N by weirdness) and −6 is a square modulo r. By reciprocity these primes belong to the stated subgroup. Their product with multiplicities is ℓ modulo 24.

For the second write

    2x²=(p−1)²+p³ G_{2a−2}(p).

Every prime factor of G_ℓ(p) not dividing p−1 must see 2 as a square. But G_ℓ(p)≡ℓ mod 8, so at least one prime factor divides p−1. It must be ℓ. With v=v_ℓ(p−1) and w=v_ℓ(a−1), the second term has valuation w by lifting the exponent. If w>2v then division by ℓ^(2v) contradicts nonsquareness of 2. If w<2v then w=2v_ℓ(x). Equality w=2v also gives the two divisibilities claimed.

In fact put u=(a−1)/ℓ^(2b), t=(p−1)/ℓ^b. Then

    2(x/ℓ^b)² ≡ t² + 2u mod ℓ.

Indeed G_{2a−2}(p)/(2a−2) is 1 modulo ℓ by binomial expansion, since the term of index i≥2 after division contains (p−1)^(i−1)/i times an integer. If −2u is nonsquare then ℓ^b exactly divides x. Thus G_{2b+1}(ℓ) divides T. Each prime r of this sum must split for −6 and cannot divide x. Also pT=2x²(p−1)+1 forces 2(1−p) to be a nonzero square modulo r, alongside T≡0.

At a=170 this forces 13 exactly once in x and 3|183|T, impossible. At a=26 it forces 5 exactly once and p≡1,6,21 mod 25. The only compatible root modulo 31=σ(25) is 27, giving

    p ≡ 4801, 19681 or 27121 modulo 37200.

This leaves a=26 open. The same three classes apply whenever a≡26 modulo lcm(24,125,15), by the same local tests.

## Size of the remaining set

Even the first two tests leave at most O(X/log X) possible a≤X. At each prime r>3 forbid 2a+1≡0 mod r if −6 is nonsquare, and forbid r exactly dividing a−1 if 2 is nonsquare. These disjoint exclusions remove ν(r) classes modulo r², respectively r and r−1 when applicable, adding the counts when both apply. By Mertens in fixed progressions, ∑_{r≤Y}ν(r)/r²=log log Y+O(1). Use the Selberg argument in orderunion.md with g(r)=ν(r)/r² and z=X^(1/12). For squarefree indices d,e≤z the CRT error is at most lcm(d,e)²≤z⁴, giving total O(z⁶), and the Euler product lower bound is ≫log z. This counts exponents, independently of the sparse-base result.

## Exact replay

shifted.py screens the 41,666 half-exponents a≡2 mod 24 from 26 through one million. In order the length test removes 17,535, the valuation test 12,163 and the forced divisor-sum tests 226, leaving 11,742. Root enumeration is skipped above r=5000, weakening the test safely. The script also checks the divided congruence for b=1 at five primes and directly compares both polynomials modulo 31 for a=26. See shifted.log. Ordinary proof and arithmetic checks only.
