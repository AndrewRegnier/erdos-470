# Many distinct divisor sums at the small-prime prefix

Let P tend to infinity. Assume that n=mQ is abundant, all proper divisors of n are deficient, the primes of m are at most P^.37, and Q>1 has all prime factors at least P^.91. Assume also log n ≤ (log P)^3. These hypotheses follow in the main range of [the split lift](splitlift.md). We do not require oddness, weirdness, or squarefreeness of Q. A divisor sum below means a sum of a subset of the distinct proper divisors of m, allowing the empty sum.

**Result.** There is an absolute γ>0 such that for every fixed 0<α<.91, at least

    P^(γα−o(1))

different divisor sums belong to [0,P^α]. In particular these are distinct modulo every prime divisor of Q. If the largest dense band defined below tends to infinity, the bound improves to **P^(α−o(1))**. In this latter case the number of distinct residues is at least P^(.91−o(1)) by taking α arbitrarily close to .91.

More generally the proof gives a superincreasing list of positive integer weights. Each weight is the sum of a separate group of proper divisors and every choice of weights gives distinct sums. This does not establish a consecutive interval of attainable integers or all residues. The argument is ordinary mathematics.

## Control of jumps outside dense bands

Write I(v)=σ(v)/v. For any proper prefix v of n consisting of full prime powers, abundance and deficiency give

    1/(2v) ≤ 1−I(v)/2 < 1−∏_{p|n/v}(1−1/p) ≤ ∑_{p|n/v} 1/p.

In particular m≥P^(.91−o(1)), since Q has at most O((log P)^3) distinct primes.

A dyadic band [U,2U) in m is dense if it contains at least exp(.1√log U) distinct prime bases. We only consider bands above a sufficiently large absolute starting threshold U₀. If there is any dense band, use the last one. Otherwise we begin at the empty prefix. For a later prime p of m, write v for the full product at bases less than p. The nondense bands starting with the one containing p contribute to the reciprocal sum at most

    O(exp(.1√log p)/p).

Indeed the contribution of each band is bounded by exp(.1√log U)/U, and the successive dyadic bounds decrease geometrically for large U. In the case of no dense band a fixed constant handles the finitely many bands below U₀. The contribution from Q is smaller than the displayed bound since p≤P^.37. Hence

    log p ≤ log v + O(1+√log v).                                (1)

This follows by solving the quadratic inequality in √log p. The implied constant is absolute. We use the same bound when adjoining extra copies of p because the prefix product has only increased.

## A dense band supplies grouped weights

Suppose the last dense band has d distinct primes and let M be their product with their full powers in m. Put J=⌈log U⌉. We first claim that for each divisor z of M with

    (2U)^(J+1) < z ≤ M/(2U)^(J+1),

the sum of the divisors of M strictly smaller than z exceeds z U^10 for U sufficiently large. This follows from an exchange argument related to the [prime-band lemma](../rough_pair_digits.md).

* If at least d/2 prime bases have exponent in z less than their exponent in M, delete J+1 fixed prime factors of z with multiplicity. Insert J distinct bases with spare capacity, avoiding all the deleted bases. There are at least binom(⌊d/2⌋−J−1,J) distinct resulting divisors.
* Otherwise at least d/2 bases occur in z at full exponent. Choose J fixed prime factors with multiplicity from M/z, possible by the upper bound on z. Delete J+1 distinct full bases in z and insert these J fixed factors. There are at least binom(⌊d/2⌋,J+1) distinct resulting divisors. The deleted and inserted bases are disjoint.

Both constructions yield divisors between z/(2^(J+1)U) and 2^J z/U, and the upper bound is strictly smaller than z since log 2<1. The logarithms of both binomial coefficients are ≫(log U)^(3/2), by d≥exp(.1√log U). This proves the claim, including when most of the multiplicity is at a single prime.

Put ε=1/log U. Consider targets x starting at (2U)^(J+3) and increasing by a factor exp(ε) up to M/(2U)^(J+3). For each x take the smallest divisor z of M strictly above εx. It satisfies z≤2U εx by following a chain from 1 to M multiplying by one prime at a time. Hence z is in the range of the claim. All divisors below z are ≤εx and have total at least εx U^10. The total of the groups used in earlier steps is at most

    (1+ε)x/(exp(ε)−1) = O(x/ε).

So taking unused divisors ≤εx until their sum first reaches x gives a new group of total in [x,(1+ε)x]. All these groups are disjoint and use proper divisors only.

Write W for the set of group totals, a₀ for the log of its first element, a₁ for that of its last, and h=3ε. The groups were chosen in strictly increasing order of total since 1+ε<exp(ε). The intervals [log w,log w+h], w∈W, cover the entire interval [a₀,a₁+h]. Here a₀=O((log U)²), log M−a₁=O((log U)²), and log M≥d log U. In particular the covered length exceeds log(2U).

## Translating the grouped weights

First take all copies of these groups multiplied by a divisor of the product of full prime powers below U. They remain disjoint by unique factorization, since all bases of M were in the chosen band. Each copy continues to consist of proper divisors of the enlarged prefix. The log intervals still cover an interval without gaps: adding a factor p^a outside M takes translates by j log p, 0≤j≤a, and log p≤log(2U) is below the existing length. The resulting prefix v₀ therefore has a full covered log interval starting at a₀, of length

    S₀ = log v₀ + O((log U)²).

With no dense band, start instead with the singleton group {1} at v₀=1, a₀=0 and h=S₀=1. In this case the ultimate list may contain the divisor m itself, which will be removed by the cutoff below.

Process the remaining primes of m in increasing order, one full power at a time. At each prime p of exponent a, take every existing group times p^j for every 0≤j≤a. The copies are disjoint as sets of divisor weights. The p-adic valuation of every entry in such a copy is exactly j. Equivalently, in the log support we perform a succession of a binary steps adjoining a translate by log p, taking unions, not counting repeated copies. If a binary step encounters the same exponent twice, store that group just once. This construction never uses a divisor more than once.

Subtract a₀ from all log intervals. Denote their union by A, its maximum by S, and suppose

    length(A∩[0,x]) ≥ ρ x   for every 0≤x≤S.

Initially ρ=1. On adjoining a translate by b=log p, the condition persists with ρ replaced by ρ·min(1,S/b). For x≤b this is immediate by keeping the old prefix up to min(S,x). For b<x≤S+b use the old prefix up to min(S,b) and a translated old prefix of length x−b. Their interiors lie in disjoint subintervals, so the covered length is at least ρ(min(S,b)+x−b), as required.

At each step S=log v+S₀−log v₀, where v is the current product. With a dense start, |S₀−log v₀|≪(log U)²=o(√S₀) since S₀≫d log U. Thus (1) ensures b≤S+O(√S) uniformly in both starting cases. Each step with b>S at least doubles S, so the sum of log(b/S) over these steps is O(1/√S₀) by a geometric series. Consequently the final lower density is at least exp(−O(1/√S₀)). This is bounded below absolutely and tends to one if U→∞.

## Returning to distinct subset sums

The dense band satisfies exp(.1√log U)≤d≤O((log P)^3), hence (log U)²=O((log log P)^4)=o(log P). In either starting case the final S differs from log m by o(log P) and a₀=o(log P). We can therefore apply the density estimate through log(P^α/4)−a₀ for every fixed α<.91.

Greedily select group totals in increasing order up to P^α/4, starting with the least one. After selecting w skip totals ≤2w. The selected totals are strictly superincreasing, since each more than doubles the preceding total. Their sum is at most P^α/2 and every weight they use is below m, so they indeed use only proper divisors. Each selected total accounts for log intervals of combined length at most log 2+h, including its own interval and those of the skipped totals. Thus the number of selected totals is at least

    exp(−O(1/√S₀)) (α log P−o(log P))/(log 2+h).

All subsets give distinct sums. Multiplying the preceding lower bound by log 2 gives the asserted lower bound for the logarithm of the number of choices, with coefficient tending to one when U grows.
