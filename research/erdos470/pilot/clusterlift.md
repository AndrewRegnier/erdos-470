# A cluster of small primes supplies the translation

This strengthens the final translation step of [starfourier.md](starfourier.md).
It replaces the bound on the total number of small-part prime factors by a bound on the part left over from the rational mesh. All conclusions here are asymptotic ordinary mathematics.

Use its notation and hypotheses except the bound on ω(m), and write
D=log P, L=D/log D, K=.392L. Suppose

    m=Vw,   V≤P^.5,   ω(w)≤.07L.

Coprimality of V and w is unnecessary here. We prove

    ∑_{d|m, d≤z} d ≥ z/K    for P^.001 ≤ z ≤ m.                 (1)

This is sufficient in the translation proof because every argument z=yr there is at least P^.695 H^(-12)/2 > P^.001. Choose the top pool of size ⌈.04L⌉, so the number of unused primes at Q-degree k−1 exceeds K when k≥.435L.

## Either the usual prefix bound holds or there is a large cluster

The product of t distinct primes exceeds t!, so Stirling gives ω(V)≤(.5+o(1))L and ω(m)≤.58L. At most (.5/1.6+.07)L=.3825L primes of m exceed D^1.6.

Suppose a prefix v formed by full prime powers below the next base p has p>Kσ(v). In particular p>K. The reciprocal sum of the remaining bases is o(1) uniformly. Indeed the primes in [K,AK] contribute O(A/log K) by Chebyshev for every fixed A>1, the other remaining bases of m contribute ≤.58L/(AK), and the k tail primes contribute at most 2k/P^.995. Let A grow after taking the limit. Thus abundance and integer deficiency give

    1/(2v) ≤ 1−I(v)/2 < ∑_{r|m, r prime, r≥p} 1/r + 2k/P^.995 = o(1).

In particular σ(v)/(2v)=1+o(1). Multiply by p and use p≤P^.37 to see that the sum of p/r over these remaining m bases exceeds (.392−o(1))L. Hence p≤D^1.6. Those above 1000p contribute at most .00058L. Consequently the interval [p,1000p] contains at least .39L distinct bases of m.

If no prefix fails, (1) follows directly by the layer induction in starfourier. The remaining case has the indicated cluster.

## Earlier divisors inside the cluster

Take M to consist of the full prime powers in that interval. Then log M≥.39L log K≥.38D for large P. For any divisor t of M exceeding P^.001, earlier divisors of M have sum at least t/K. Indeed let b≥.39L denote the number of bases.

* If at least b/2 bases divide t, delete any one of those bases. This gives ≥b/2 distinct earlier divisors, each at least t/(1000p).
* Otherwise delete two fixed factors from t, with multiplicity, possible since t>1000p. Insert any one of the ≥b/2 absent bases. This gives distinct divisors of M between t/(10^6 p) and 1000t/p<t.

In either case the weight ratio is at least b/(2·10^6 p)≫1/K because L²/D^1.6 tends to infinity. For P^.001≤z<M use the least divisor t above z. At z=M the divisor M itself suffices.

Finally writing m=Mu, the intervals [sP^.001,sM] for s|u cover [P^.001,m]. Already a chain of divisors from 1 to u obtained by adjoining one prime at a time has successive ratios ≤P^.37<M/P^.001. Within any such interval use the preceding estimate at z/s and multiply the chosen divisors by s. This proves (1).

## Cost of discarding ω(w)>.07L

For clarity, consider the rational mesh of [splitlift.md](splitlift.md) applied to the small prefix at a dyadic scale P, with H there equal to P^.995 divided by a fixed power of log X. Suppose log P=λY with λ bounded above and away from zero and Y=√(log X log log X). Write u=wQ. We have rad(u)≤X P^(−.4975+o(1)). The cutoff recovers w, and for each u there are exp(o(Y)) choices for V by the same spacing and fixed-fiber estimate. The following estimate applies before imposing any other constraints.

If u/rad(u)>P², the radical estimate in splitlift with saving exponent 2 suffices. Otherwise put α=log log X/(2 log(2P)), ε=1/log D. Weight each 2P-smooth u by

    rad(u)^(−1+α) (u/rad(u))^(−ε) D^(.1 ω_{≤P^.37}(u)).

The logarithm of the Euler product is o(Y). For bases ≤P^.37 it is bounded by
O(D^.1 log D) times ∑_{p≤P^.37} p^(−1+α), at most
D^(.47+o(1)) by the harmonic prime sum and P^(.37α)≤D^(.37+o(1)).
For larger bases the repeated-power factor is ≤2, and partial summation by Chebyshev gives O((2P)^α/(α log P))=o(Y).
The correction for (u/rad(u))^ε is exp(O(D/log D)). Thus ω(w)>.07L costs at most

    X exp(−((.4975+.007)λ + 1/(2λ) − o(1))Y).

The rate is at least √1.009−o(1). This count only handles the specified exception and does not establish the other hypotheses of the Fourier construction.
