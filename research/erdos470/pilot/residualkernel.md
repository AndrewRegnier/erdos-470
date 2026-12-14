# A residual family for the excess-two equation

Let N be odd, σ(N)=2N+2, K the squarefree part of N. Fix any 0<ε<1/3. Outside a set of K with **convergent reciprocal sum**, every solution has

* K=p prime, p≡15 modulo 16,
* N=p^h m², p∤m, h≡1 modulo 4,
* either h=1 or every prime divisor of (h+1)/2 exceeds (log p)^(1/2−ε),
* D=2m²−σ(m²)>p^(5/3−ε).

The discarded set counts each K only once, even with unbounded exponents, ranks and multiplicities of solutions. This is a necessary condition outside a thin set. The thin set itself could contain a solution. The remaining primes need not have convergent reciprocal sum by this proof.

K=1 is impossible by parity. Apply [the composite estimate](kernelmass.md) and [the deficiency estimate](productwindow.md). For prime K=p one has h odd. If 4 divides h+1, then p²+1 divides σ(N), so no prime r≡5 modulo 8 can divide p²+1. Indeed p has order four modulo such r, hence is a nonsquare, whereas p^h m²≡−1 is a square. The corresponding reciprocal convergence follows by the [order-four sieve](../split_tail_sieve.md) simultaneously over all such h.

Otherwise v₂(h+1)=1, so v₂(σ(p^h))=v₂(p+1) by grouping the terms in pairs. As σ(m²) is odd, v₂(N+1)=v₂(p+1)−1. But N≡p modulo 8, forcing p≡7 modulo 8 and then v₂(p+1)≥4.

## Allowing the odd order to grow

The remaining restriction strengthens the fixed-order sieve by taking a growing union. In a dyadic range P≤p<2P write L=log P. Suppose an odd prime ℓ≤2L^(1/2−ε) divides h+1. At every prime

    exp(L^ε) < r ≤ P^.01,    r≡3 modulo 4,    r≡1 modulo ℓ,

the ℓ−1 nonidentity roots of x^ℓ=1 are forbidden for p. Such a residue forces r|σ(p^h), but it is a square, contradicting p^h m²≡−1 modulo r.

Uniformly in ℓ the testers satisfy

    ∑ (ℓ−1)/r = (1−ε) log L / 2 + O_ε(1),
    ∑ (ℓ−1) log r/r ≤ (.005+o(1)) L.

Indeed there is one reduced class modulo 4ℓ and 4ℓ≤(log r)^(2/ε) throughout. Use Siegel–Walfisz with any fixed power saving larger than 3/ε in log r, followed by partial summation. The error stays bounded even after multiplication by ℓ.

As in [the variable-length sieve](evenlength.md), also forbid zero at all odd primes through P^.01, and apply Selberg at P^.05. The expected log divisor is at most (.015+o(1))L, so over half the Euler product survives. Thus at most

    O_ε(P L^(−1−(1−ε)/2))

primes survive for this ℓ, including the negligible O(P^.2) sieve error. Summing over at most 2L^(1/2−ε) choices costs O_ε(P L^(−1−ε/2)), summable with weight 1/P on dyadic scales. This proves the claim. The analytic inputs are ineffective and the argument has no Lean verification.
