# Deterministic translation by cyclic products

Here is a sufficient condition for pseudoperfection with arbitrary finite parameters. It replaces both probabilistic Fourier estimates in [starfourier](starfourier.md) when a short arithmetic progression is available. No density assumption on the primes, global size cutoff or pre-existing interval for the small part is needed.

Let n=mQ be abundant with Q a product of k≥2 distinct primes coprime to m. Let P be the largest prime of Q. Assume E=σ(n)−2n ≤ 2n/P, as holds when n/P is deficient. For a prime p dividing m let v(p) be the product of the full powers of primes smaller than p in m. Set

    K = max({2, P/σ(m)} ∪ {p/σ(v(p)) : p|m prime}).

Fix a cyclic order on the primes of Q. A block is a nonempty proper consecutive run in that order, represented by the product of its primes. Reserve all blocks starting at each of at least K different positions. For example, to leave h specified singleton primes available for building an initial interval, reserve the k−h other starting positions. All products corresponding to nonconsecutive sets of primes remain free regardless of the reservation.

**Translation lemma.** Suppose sums of distinct proper divisors of n with Q-part outside the reserved blocks contain [a,a+W], where W≥P and a≤E. Then n is pseudoperfect.

First, for 1≤z≤m,

    ∑_{d|m, d≤z} d ≥ z/K.

Induct on full prime powers. When adjoining p^e to v, choose the least j≥0 with z/p^j≤v. If z/p^j≥1 apply the preceding estimate at this point and scale by p^j. Otherwise j≥1 and the entire layer p^(j−1) times the divisors of v lies below z, contributing p^(j−1)σ(v)≥z/K since z<p^j. The base m=1 is immediate.

For any real P≤y≤2mQ/P, the reserved divisors of size ≤y have sum at least y. Indeed, if y<Q, from each reserved starting position take the longest block b whose product is ≤y. It is nonempty since y≥P, and proper since y<Q. Its next prime would send the product above y, hence b>y/P. These blocks are distinct since a proper nonempty cyclic run has a unique start. For y/b≤m the truncated estimate gives at least y/K from the divisors bd, d|m, bd≤y. Otherwise the full layer contributes bσ(m)≥y/K. If y≥Q take the block of length k−1 from each start. It has b≥Q/P. The truncated case is the same, while in the full case bσ(m)≥mQ/P≥y/2. Summing the disjoint contributions proves the claim.

Adjoin reserved divisors up to 2mQ/P in increasing order. Those ≤W fit the initial interval. At any later weight x>W take the left limit y↑x to see that earlier reserved weights already sum to at least x. Thus all additions preserve an interval and increase its width by the added weight. If 2mQ/P<W no additions are necessary. In all cases the final interval contains E. Complementing its representation among the proper divisors gives n.

## A seed requiring no interval of small-part sums

Take any divisor t of m. Suppose a set of distinct divisors b>1 of Q, none a reserved block, has subset sums containing

    A + 2j,  0≤j≤J,

with A≥0 and J a positive integer. Require bt<n for each b. For each prime p of t, let u(p) be its corresponding full prefix in t. Sufficient conditions are

    p≤1+J σ(u(p)) for every p|t,
    2Jσ(t)+1≥P,    Aσ(t)≤E.

In fact the sums ∑_{d|t} j_d d with 0≤j_d≤J give all integers from zero through Jσ(t). Start with d=1. When adjoining p^e to u, use copies scaled by 1,p,…,p^e. At step i≥1 the previous width Jσ(u)(p^i−1)/(p−1) is at least p^i−1. This proves the assertion by induction. Now choose the seed representation independently at each d, scaling its b terms by d. Distinct (b,d) give distinct proper divisors by coprimality. The resulting progression has step two, initial point Aσ(t) and span 2Jσ(t). Adding the optional unused divisor 1 gives the required interval.

One convenient way to get the progression is to use disjoint pairs with differences 2g_i where g_i≤1+∑_{j<i}g_j. Choosing one entry of each pair gives J=∑g_i. More general signed exchanges work as well. There is no requirement that t=m or that the seed products be prime.

## Finite controls and limitations

[Exact replay](detstar.py) · [Output](detstar.log). The replay checks the full divisor insertion and reconstructs an actual excess witness. One example avoids 3 entirely and uses the progression 443,445,447,449,451 from six prime bases. Another uses two twin pairs.

This excludes every candidate satisfying the hypotheses, uniformly in the number and size of primes and the exponents of m. It does not prove that a suitable progression exists for arbitrary Q. Very small excess may also fall below the seed cost. No claim of infinitely many primitive abundant examples meeting the hypotheses is required or made.

## Stronger translation when only singleton layers were touched

Let q be the smallest prime of Q and assume q³>P². Put K₀=max({2} ∪ {p/σ(v(p)): p|m prime}). Suppose the seed interval [a,a+W] with W≥P and a≤E uses only Q-parts equal to 1 or to one of h primes of Q. The following bound suffices in place of the cyclic reservation:

    k−1−h ≥ max(K₀, q/σ(m)).

In particular the largest prime on the right has been replaced by the smallest one. To prove this, reserve every nonempty proper Q-part except the h designated singleton primes. Again take P≤y≤2mQ/P. If y≥Q, or if y<Q with no proper divisor of Q above y, use the k products Q/p. They are ≤y and each full layer contributes ≥mQ/P≥y/2. The truncated estimate with K₀ handles the other layers.

Otherwise let d be the smallest divisor of Q exceeding y. It has at least two prime factors and is proper. Write r,s for its largest and second largest prime factors. We produce k−1 distinct divisors b of Q satisfying

    d/q ≤ b < d.

Every such b is automatically ≤y by the choice of d. We use the notation x→z for deleting the factor x of d and inserting z.

* If q does not divide d, for each p|d use p→q. For each prime p|Q/d except q, use r→p when p<r. When p>r, use rs→p if pq>rs, and rs→pq if pq<rs. Equality is impossible by unique factorization. In the last case pq²≥q³>P²≥rs. In a single-prime replacement the ratio is at least q/P≥1/q. These divisors are distinct since the first group inserts only q, and each member of the second inserts its own p.
* If q divides d, fix one prime c dividing Q/d. For each p|Q/d use r→p if p<r, and qr→p otherwise. In the second case p<qr follows from P<q². For each p|d except q,r, use p→c if c<p, and pq→c otherwise. Finally use d/q. Single-prime and double-prime replacements give the claimed ratios as before. The two replacement groups cannot collide since the first drops r and the second retains it. The last choice inserts no outside prime.

Discarding at most h designated singleton primes leaves at least K₀ choices and at least q/σ(m) choices. For each remaining b, the truncated estimate contributes ≥y/K₀ when y/b≤m. In the full case bσ(m)≥yσ(m)/q. Thus total mass is at least y. The previous left-limit and insertion argument applies.

### Application to the proposed global count

Within the final parameter range of [starfourier](starfourier.md), write P here for the actual largest prime, D for the logarithm of its dyadic base, L=D/log D. The lower bound on the least tail prime implies q³>P². We have K₀≤.392L, k≥.435L and can use just one bottom pool of size h=⌈.04L⌉. Its integer interval has width greater than P, and its upper endpoint O(kP^1.7) is less than E by the lower bound on E/n and the large k. If 2m−σ(m)≥2, abundance implies

    2/σ(m) < σ(Q)/Q−1 ≤ exp(k/q)−1 = (1+o(1)) k/q,

so q/σ(m)≤(.5+o(1))k. This proves the stronger translation condition. Consequently only the bottom Fourier estimate is needed, without approximating real sums of reciprocal primes or joining the two kinds of layers.

If 2m−σ(m)=1 and m is odd, m is a square by parity of σ. On a dyadic scale M≤m<2M, with M≥exp((.994−o(1))D), we claim at most

    exp(o(D)) · √M · exp(−.02D)

such possibilities. Indeed, if a full prime power p^a in m is at least exp(.04D), then m=u p^a with u a square ≤2M exp(−.04D). For each u and a there are at most a choices of p from the nonzero polynomial equation

    σ(u)(1+p+⋯+p^a) = 2u p^a−1.

Both a and the number of choices of a are at most log₂ X=exp(o(D)). If no full power is this large, multiply full prime powers greedily until the product V enters [exp(.04D),exp(.08D)]. Again u=m/V is square ≤2M exp(−.04D). Given u the ratio I(V)=(2−1/m)/I(u) lies in an interval of length ≤1/M. Distinct ratios have spacing at least exp(−.16D) by their denominators. For the unique possible ratio the elementary decoding argument at the end of starfourier gives exp(o(D)) choices of V. This proves the claim.

Summing m^(−1+α) over these m costs at most exp((−.517+o(1))D) by geometric summation over M, since α=o(1). The weighted Q sum is exp(o(D)) as in starfourier. The resulting rate coefficient is at least √1.034−o(1), safely above 1.001. This removes the need for the top Fourier argument also in the exceptional count.
