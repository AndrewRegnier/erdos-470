# A quantitative error term for the rough bound

With the notation and hypotheses of [roughconstant.md](roughconstant.md), there exists c>0 such that every sufficiently B-rough weird number satisfies

    0 < I(N)−2 ≤ exp(−B² + B² exp(−c √log B)).

More generally, for each fixed nonpseudoperfect w and τ=1+g(w)/σ(w), if wh is nonpseudoperfect with h supported on primes ≥B, then for all sufficiently large B

    I(wh) ≤ F(w) + exp(−B^τ + B^τ exp(−c √log B)).

Here c may depend on w. This sharpens the fixed-ε statement by tracking the choices in the proof. It is an asymptotic result with no explicit threshold. The case w=1 gives the first display. There is no restriction on the number or powers of the primes.

## Dense bands and the prime product

Use Y as in the fixed-base argument, but call a band dense when d≥P exp(−√log P). This still exceeds P^(15/16) for sufficiently large P. The total log-index of omitted bands below Y is at most

    2 ∑_{i≥floor(log₂ B)} exp(−√(i log 2)) = O((1+√log B) exp(−√log B))

by integration. Unless the earlier deficient-tail argument already settles the result, I(C)≥τ−O(exp(−½√log B)).

The classical prime number theorem with error x exp(−c₀√log x) gives, uniformly for B≤X≤B²,

    ∏_{B≤p≤X} p/(p−1) = log X / log B + O(exp(−c₁√log B)).

Indeed partial summation of the prime counting estimate against 1/x bounds the error in the reciprocal sum by a constant times (1+√log B) exp(−c₀√log B), and the higher reciprocal powers contribute O(1/B). Shrink c₁ to absorb the polynomial. Write δ=exp(−b√log B) with 0<b<min(c₁,c₀,1/2)/4. At X=(1−δ)B^τ the displayed product is below τ−δ/(2 log B), strictly below I(C) for large B. The greedy argument forces C to exceed the prime product over [B,X]. Taking logarithms and using the PNT estimate for the Chebyshev function yields

    log C ≥ (1−2δ)B^τ,

since τ>1 is fixed and the contribution below B is O(B). The highest dense band supplies width divided by C at least a constant times exp(−√log P), which is ≥exp(−O(B)) because P≤Y and τ≤2. The earlier reciprocal mesh B^(−κB) is still much smaller. Furthermore log C≥P exp(−√log P) log P for that band. Thus log P=O(log log C) and both the radius and gap are bounded by fixed powers of log C. In particular G₀=o(C^δ), uniformly for the C in this argument.

## The growing number of pair choices

Use this same δ in the small-band versus thin-band split of roughconstant.md. For retained thin bands P≥C^(1−δ), d≥P^δ. Put

    L=ceil(3/δ),    J=ceil((L+4)/δ).

Both parameters are B^o(1), while δ log P≥B^(τ−o(1)). In particular J=o(d), and for r=floor(d/5),

    log binom(r,J) ≥ J(log r−log J) ≥ (L+4)log P−O(J log(2J)).

The last error and L log 2 are o(log P). This proves the required seed length bound with room to spare even after multiplying by the fixed width constant depending on w. The corresponding estimate for binom(floor(d/2)−L−1,L) is at least 3 log P−O(L log(2L)) on the logarithmic scale, exceeding log(2^(L+1)P). The seed radius is at most P^O(J) since d≤P, C≤P² and σ(C)≤3C. Consequently A/t≤P^(O(J)−d)≤P^−10. The requirements on the pair differences and high-scale insertions reduce to a fixed multiple of G₀≤C^(2δ) with room to spare. The exchange block size depends only on w. Its high scales are untouched since P^(d/2)>(2P)^J by J=o(d). These estimates allow every interval and summation step of the earlier proof with varying δ.

There are O(B²) discarded bands, whose total log index is O(B² C^(−1+2δ)). Since δ log C dominates log B, the final error is O_w(C^(−1+3δ)+exp(−2B^τ)). Substituting the lower bound on log C and taking c=b/2 proves the claim.

This argument still allows bounded absolute excess, including two. It does not imply the nonexistence of odd weird numbers.
