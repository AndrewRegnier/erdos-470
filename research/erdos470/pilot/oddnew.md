# Cyclotomic restrictions on the near-dominant almost-perfect square

Consider an odd solution n=pm of σ(n)=2n+2 with p a prime larger than m>1. Take any exact prime power Q=q^(2k) in m such that 3Q²≥2m. Write (q+1)/2=d t², d squarefree. Then

* Every prime dividing (k−1)(2k+1) is ±1 modulo 8, and **24 divides k**.
* Every odd prime ℓ dividing k(k+1)(2k−1) satisfies **(d/ℓ)=1** (Legendre symbol).
* If d>1 then **k≥19224** and **n>10^1384127**. The previous lower bound on k in this case was 300.

This leaves infinitely many parameters to investigate. It requires neither a size cutoff on n nor a cutoff on q for the first two conclusions. The numerical lower bound on n also uses the earlier finite exclusion of small bases. The argument is ordinary mathematics, without a Lean check.

## Odd order

By [oneprime](oneprime.md), m=MQ is an odd square, σ(m)=2m−1, S=σ(Q), 2M=S+q, q≡1 mod 24, 12|k, d|k−1, d≡1 mod 3, d≡k+1 mod 8.

For each odd prime ℓ set H=(q^ℓ−1)/(q−1). If ℓ divides 2k+1 then H divides S. Every prime r|H divides 2m−1 and therefore sees 2 as a square since m is a square. If ℓ divides k−1 instead, blocking the terms of S after 1+q+q² into groups of ℓ gives

    2M ≡ (q+1)² mod H.

As H≡1 mod q+1, again 2 is a square modulo each prime factor. In either case all prime factors of H are ±1 mod 8. Since H≡ℓ mod 8, this forces ℓ≡±1 mod 8. Hence every divisor of k−1 is ±1 mod 8. In particular d is ±1 mod 8, but d≡k+1 mod 8 with 12|k, so d≡1 mod 8, d≡1 mod 24 and 24|k.

## Even order

Given an odd prime ℓ dividing k(k+1)(2k−1), write C=(q^ℓ+1)/(q+1). Then q^ℓ≡−1 mod C and C is odd. In addition,

    C≡1 mod q,   C≡1 mod (q−1),   C≡ℓ mod (q+1),   C≡1 mod 8.

We have G=(S+q)/(q+1)=1+q+q³+⋯+q^(2k−1)=d u². Since q−1 and q are invertible modulo C, the following reductions hold.

* If ℓ|k then G≡1. Use (q−1)(G−1)=q(q^(2k)−1)/(q+1) and 2ℓ|2k.
* If ℓ|k+1 then G≡(q−1)/q. Use q(q−1)G−(q−1)²=(q^(2k+2)−1)/(q+1) and 2ℓ|2k+2.
* If ℓ|2k−1 then G≡−1/(q−1). Use (q−1)G+1=q²(q^(2k−1)+1)/(q+1), and (2k−1)/ℓ odd.

Each right-hand quotient in these identities is an integer multiple of C, by factoring out q^ℓ+1 before division. This matters because q+1 need not be invertible modulo C. By quadratic reciprocity the Jacobi symbols (q/C) and ((q−1)/C) are both 1, using C≡1 mod 8 for the signs and powers of two. Thus G is prime to C and (G/C)=1. Since G=d u²,

    1=(d/C)=(C/d)=(ℓ/d)=(d/ℓ),

where the third equality uses d|q+1 and the last uses d≡1 mod 4. This proves the second restriction.

## Finite consequence

[Replay](oddnew.py) · [Output](oddnew.log). For multiples of 24 through 19224 the script factors k−1, 2k+1, k, k+1 and 2k−1 by trial division. It enumerates all squarefree d>1 dividing k−1 and checks the indicated conditions by Euler's criterion. The only pair in the range is (19224,409), which need not correspond to an actual solution. The [earlier small-base exclusion](excessfresh.md) gives q>10^9, so m>q^(4k)/2 and n>m²>10^(72k)/4, proving the bound.

The d=1 branch remains open. For example k=24 passes these tests when d=1.
