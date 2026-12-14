# A lower bound on the number of prime divisors of a weird multiple

Take the specific deficient odd integer

m = 3⁴ · 7⁵ · 19³ · 29 · 43 · 47 · 181 · 10903 · 22343 · 89371 · 458401 · 11526577.

An odd weird multiple of m would require at least **737,732,878,201,402,387,739 additional distinct primes**. Exponents and the size of the multiple are unrestricted. This is a conditional restriction on multiples of m. A general odd weird number could avoid this divisor entirely.

## General criterion

Let R = σ(m)−m < m, h = gcd(2m,σ(m)), and suppose the proper divisors of m have subset sums covering [L,R−L], where 1 ≤ L ≤ h and 2R ≥ m+L. In increasing order each proper divisor is at most G plus the sum of all earlier ones. Put W=R−2L+1 and K=floor(hW/(2mG)). Suppose also that mr is pseudoperfect for every prime r dividing m.

We prove that no weird multiple of m can have at most K primes outside m. A pseudoperfect integer stays pseudoperfect under multiplication, by scaling each divisor in its representation. Hence a hypothetical weird multiple must have the form mt with gcd(m,t)=1. Process t in increasing order of primes, adjoining each full prime power in turn. Write u for the product processed so far.

At a deficient prefix mu, its positive deficiency 2mu−σ(m)σ(u) is divisible by h, hence at least h. Let p be the least of the k remaining primes. Abundance of the final multiple implies

    σ(mu)/(mu) > 2(1−1/p)^k ≥ 2(1−k/p),

since each remaining prime power has index strictly less than p/(p−1). Consequently hp < 2kmu. When k ≤ K this implies Gp ≤ Wu.

## Why that inequality suffices

For every divisor v of u, use the layer of weights vd, where d runs over proper divisors of m. Unique factorization makes all weights distinct proper divisors of mu. Maintain coverage of [L,Rσ(u)−L]. The initial layer is the hypothesis for m.

When appending prime power p^a, process all divisors v of u in the existing order at scale p, then at p² and so on. The first new layer at scale p^j has an earlier layer at scale up^(j−1). Its total alone supplies available width at least Wup^(j−1) ≥ Gp^j. Every subsequent layer in that block uses the earlier supporting layer from the original ordering, both scales now multiplied by p^j. This inductively gives each scale z>1 an earlier scale y with Gz ≤ Wy.

Indeed if the accumulated weight is T then T−2L+1 ≥ Ry−2L+1 ≥ Wy. Within layer z the next weight minus the sum already added in that layer is at most Gz. Thus every insertion joins the previous interval to its translate, preserving lower endpoint L and increasing the upper endpoint by the inserted weight. The layer lemma is formalized separately in Layer.lean.

At the first nondeficient prefix mu, perfectness immediately gives a representation. Otherwise, if σ(u)<2u, the positive excess E=σ(m)σ(u)−2mu is divisible by h and therefore at least L. Also Rσ(u)−E=m(2u−σ(u))≥m≥L. Represent E and take the complement in the proper divisors. If σ(u)≥2u, represent mu directly because Rσ(u)−mu ≥ (2R−m)u ≥ L. In all cases a pseudoperfect prefix contradicts weirdness of the multiple.

## Reproducible certificate

Run python3 research/erdos470/pilot/rank.py. The replay uses integer arithmetic, trial division and explicit subset sums for the seed. For m above it gives

    m = 11394858467363990592595753006788175282779291
    R = 11394858467363975624728960781246260808305509
    h = 4426397269208420140782
    L = 19, G = 3
    K = 737732878201402387738

The seed weights 1,3,7,9,19,21,27,29 sum to 116 and cover [19,97]. Each later proper divisor d satisfies d ≤ previous sum − 37. The replay checks the maximum gap over all 61,439 proper divisors. For each prime r dividing m it checks σ(mr)−2mr ∈ [19,R−19], giving the required pseudoperfect divisor mr by complementation. The full argument is an ordinary proof with a finite integer certificate. Only the generic layer insertion step has a Lean check. The discovery search in anchors.py is optional.
