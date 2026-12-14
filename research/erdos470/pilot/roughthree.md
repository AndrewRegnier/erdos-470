# Three primes at the lower edge of the rough range

Let N run through any sequence of weird numbers with least prime factor at least B→∞ and log N≤(1+o(1))B². Then

    0 < E = σ(N)−2N ≤ (3+o(1))B.

There is no assumption of primitivity. This is an asymptotic necessary condition and does not assert existence of such a sequence.

By [linearrough.md](linearrough.md) we have E≤CB for an absolute C. For every fixed L>1 all but o(B/log B) primes of [B,LB] divide N. Indeed take the smallest primes ≥B up to the largest initial product of log cost at most log N. Its upper endpoint is (1+o(1))B² by the prime number theorem and the lower bound on log rad N. Its saturated index is 2+o(1/log B). If t primes of [B,LB] are missing, the loss in log index is at least t(1/(LB)−O(1/B²)), by pairing each prime outside that initial list to an omitted prime. There are no more outside primes than omissions because of the cost bound. Abundance gives the stated estimate.

We show that every odd integer n in [(3+δ)B,CB], for any fixed δ>0, is the sum of three distinct prime divisors of N. Take the interval J=[n/3−ρB,n/3+ρB] with ρ=min(δ/6,1/10), lying inside [B,CB]. The localized ternary Goldbach estimate gives ≫_{δ,C} B²/log³ B ordered prime triples in J of sum n. We give details below to specify the inputs needed for the short fixed-proportion interval.

In removing triples with one of the omitted primes, let r(t) count all ordered pairs of primes in [B,CB] of sum t. The upper sieve used for the prime interval in linearrough.md gives ∑ r(t)²≪_C B³/log⁴ B. The loss by Cauchy–Schwarz would be o(B²/log^(5/2) B), insufficient alone. Instead use its pointwise bound

    r(t) ≪_C B/log² B · f(t),     f(t)=∏_{odd l|t prime}(1+1/(l−2)).

For primes p in J we have ∑ f(n−p)² ≪_C B/log B. To see this, expand f² over odd squarefree divisors d with coefficients a(d)=∏_{l|d}((1+1/(l−2))²−1)≤C₀^ω(d)/d. For d≤√B with (d,n)=1, Brun–Titchmarsh bounds the number of p≡n modulo d by O_C(B/(φ(d)log B)), using the prime number theorem for d=1. For (d,n)>1 none occur at these d since p>√B. The sum of a(d)/φ(d) converges by the Euler product. For √B<d≤CB the trivial bound O_C(B/d+1), together with a(d)≪d^(−1+o(1)), gives O_C(B^(1/2+o(1))). This proves the claim. Thus the total loss is at most

    O_C(B/log² B) · √(o(B/log B) · O_C(B/log B)) = o(B²/log³ B).

The O_C(B) triples with a repeated prime can also be discarded. This proves the three-prime assertion. For E≥(3+2δ)B take n=E if odd and n=E−1 otherwise. Adding the divisor 1 when needed represents E by distinct proper divisors, contradicting weirdness by complementation. Let δ tend to zero.

## Localized ternary estimate

For clarity, use the standard Siegel–Walfisz prime number theorem and Vaughan's exponential sum bound for the von Mangoldt function (for instance the classical minor-arc estimate in Davenport, *Multiplicative Number Theory*, chapter on Vinogradov's theorem). Write e(t)=exp(2πit), S(α)=∑_{m∈J} Λ(m)e(mα), and H=(log B)^40. On the circle take arcs |α−a/q|≤2H/B about the reduced fractions q≤H. These are disjoint eventually. Outside them Dirichlet approximation gives H<q≤B/H, |α−a/q|≤1/q². Vaughan's bound on either partial sum up to an endpoint of J gives

    |S(α)| ≪_C (B/√q+B^(4/5)+√(Bq)) log⁴ B ≪_C B/log¹⁶ B.

Since ∫|S|²≪_C B log B, the minor arcs contribute o(B²) to ∫ S(α)³ e(−nα)dα. On the arcs, partial summation of Siegel–Walfisz gives, with β=α−a/q,

    S(α) = μ(q)/φ(q) · ∫_J e(βx)dx + O_C(B/log^200 B).

This uses uniformity for q≤H with a sufficiently high logarithmic saving, absorbing the number of classes and 1+B|β|. The total error in the cubic integral is o(B²) since arc measure is O(H³/B). The resulting arithmetic factor is ∑_{q≤H} μ(q)³ c_q(−n)/φ(q)³ where c_q denotes the Ramanujan sum. It converges uniformly as H→∞ by comparison with ∑ 1/φ(q)². For odd n its Euler product is bounded away from zero uniformly. The factor at 2 is 2, and at an odd prime l the factor is either 1−1/(l−1)² or 1+1/(l−1)³. The integral factor extends to the real line at cost O(B²/H²) by the bound O(1/|β|). Fourier inversion gives the area of pairs in J² whose complementary third term is in J, namely 3ρ²B². Prime powers of exponent ≥2 contribute at most O_C(B^(3/2) log⁴ B), and removing the logarithmic weights costs at most O_C(log³ B). This proves the uniform lower bound used above.
