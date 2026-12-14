# Counting integers close to a rational divisor-sum ratio

This is an ordinary proof for review. It extends the range stated in [Kwan and Miller, On the Within-perfect Numbers, arXiv:2406.06892v2, Theorem 1.1](https://arxiv.org/abs/2406.06892v2) for a fixed rational target. I have not established publication priority. The fixed-excess exponent 1/2 for the target 2 is already in earlier work on sporadic congruences by Anavi, Pollack and Pomerance, as summarized in §2 of that paper. The argument here counts the entire range of nonzero errors together.

## Uniform estimate

Let a>b≥1 be integers. For X≥16 and Y≥1, the number of n≤X with

    0 < |bσ(n)−an| ≤ Y

is, **after deleting n=up with p prime, p∤u and bσ(u)=au**, at most

    ≪ √a Y √X exp(O(√(log X/log log X))).

The constants are absolute. The family deleted is genuine since bσ(up)−aup=au. At a=2,b=1 every such up is pseudoperfect, so this includes the [small-excess weird-number bound](radicalmesh.md). It does not count exact equality.

### Small primes in the ordered factorization

We can assume Y≤√X by the trivial estimate, and ignore n≤max(4Y²,√X), at cost O(Y√X). Write n=ut where u consists of an initial segment of full prime powers in increasing order of base, and t>1 has k prime factors without multiplicity, least p. We claim

    p ≤ 2a (log₂ X) u.

If bσ(u)>au, then the identity

    bσ(n)−an = t(bσ(u)−au) + bσ(u)(σ(t)−t)

forces both t≤Y and u≤Y, impossible. If bσ(u)=au, either t is prime, the deleted case, or σ(t)−t≥√t by taking the largest proper divisor of a composite. Then Y≥au√t, again impossible.

For bσ(u)<au and t≤2Y we have p≤t<u. Otherwise put I(v)=σ(v)/v. We have

    1/u ≤ a−bI(u)
        = a(1−1/I(t)) + (a−bI(n))/I(t)
        ≤ ak/p + Y/n < ak/p + 1/(2u),

using 1/I(t)≥(1−1/p)^k. This proves the claim for all prefixes, including u=1.

### Choice of modulus

Use the interval selection in [radicalmesh.md](radicalmesh.md) with L=2a log₂ X. Explicitly, each p^e offers either 0 or any number in [log p,(2e−1)log p]. When processing p, the existing maximum is at least log u and the new interval starts at most log L above that. Induction gives gaps at most log L. The final maximum is at least log n≥(log X)/2. Choose a nearest attainable sum to that target. Both endpoints are attainable, so its distance is at most (log L)/2. The product V of the selected full powers satisfies

    rad(V)≤√(LX),     V²/rad(V)≥√(X/L).

For n=Vw and error z=bσ(n)−an we must have aVw≡−z modulo σ(V). If g=gcd(aV,σ(V)), at most 2Y/g nonzero errors are possible since g divides z. For each, w is determined modulo σ(V)/g. Thus each V contributes at most

    2Y(1+X/V²) ≤ 4Y√(LX)/rad(V).

Summing by the elementary Euler product bound in radicalmesh.md proves the estimate. Neither a uniform estimate for each separate z nor independence of different prime factors is assumed.

## Consequence for growing thresholds

Fix ℓ=a/b>1 rational and let K(n)>0 tend to infinity with K(n)≤n^c for some 0<c<1/2. For W(X) counting n≤X with |σ(n)−ℓn|<K(n) we obtain

    W(X) = O_{a,b}(X^(1/2+c+o(1)))     if no u satisfies σ(u)=ℓu,

and in all cases

    lim W(X)/(X/log X) = ∑_{σ(u)=ℓu} 1/u.

Indeed take Y=bX^c. The nonzero errors outside the deleted family contribute o(X/log X). For the exact fiber use Wirsing's estimate that the number of u≤x with σ(u)=ℓu is x^o(1) as an upper bound (see Kwan and Miller, introduction, citing Wirsing 1959). Thus its reciprocal sum converges and exact hits are negligible.

For fixed u in the fiber every sufficiently large prime p∤u qualifies since σ(up)−ℓup=ℓu is constant. Two different cores cannot give the same regular n, since the error determines u. The prime number theorem now gives a contribution 1/u to the normalized limit for fixed u. For u≤√X the normalized contributions are bounded by O(1/u) by the Chebyshev bound. For u>√X their total count is at most √X times the fiber size up to X, hence negligible. This proves the limit without requiring a power lower bound on K. The argument does not settle the endpoint c=1/2.

[Exact finite checks](rationalmesh.py) · [Output](rationalmesh.log). These test the hypotheses and reconstruction, not the asymptotic estimates.
