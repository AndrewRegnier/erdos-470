# Large exponents forced by a small squarefree class

For a positive integer n let sf(n) denote its squarefree part, so n/sf(n) is a square. Write σ for the divisor sum and I(n)=σ(n)/n. Fix an odd deficient integer w (including w=1), τ=2/I(w)>1 and a constant A>0. Let

    N=w m²,   every prime of m at least B,    E=σ(N)−2N>0.

Let Δ be the fundamental discriminant of the imaginary quadratic field of square class −2wE. Suppose |Δ|≤(log B)^A and |Δ| is not an odd prime. As B→∞, uniformly under these hypotheses,

    log N ≫_{w,A} B^τ √(log B log log B).

There is no limit on the exponents or the number of prime factors. There is also no restriction on the square factor of E. The implicit constants and sufficiently large threshold need not be effective. This is an ordinary analytic argument.

For w=1 the excess is odd because N is an odd square. Then Δ=−8 sf(E), so the result applies whenever sf(E) is at most any fixed power of log B (increase A to absorb 8). In particular the size bound for these squares is larger by an unbounded factor than the log-size bound for abundance alone. For E=2 the square class is −w. Thus this also constrains excess-two candidates with a fixed deficient initial part and a square tail, except when sf(w) is a prime congruent to 3 modulo 4. These statements do not rule out individual weird numbers.

## The forbidden classes

Write L=log B, W=log L. For each odd prime ℓ≤√(LW), consider a prime q of m with exact exponent a in N satisfying ℓ | a+1. At a prime r with

    L^C < r ≤ B^.01,   r≡1 modulo ℓ,   χ_Δ(r)=−1,

the ℓ−1 nontrivial ℓ-th roots of unity are forbidden residue classes for q. Here χ_Δ is the primitive quadratic character of discriminant Δ, and C is a large fixed constant depending on A. Indeed r∤N, being above w and below B. Such a root would force r|σ(q^a)|σ(N), whence E≡−2wm² modulo r. This makes −2wE a nonzero square modulo r, a contradiction. In particular primes dividing E cause no loss, even if E has a very large square factor. The test generalizes the [fixed-order splitting sieve](../split_tail_sieve.md).

## Uniform count of testers

We claim that with at most one exceptional ℓ,

    ∑_{r tester} (ℓ−1)/r ≥ ½ log(L/W) − O_A(1).                 (1)

Take the modulus Q=lcm(ℓ,|Δ|) multiplied by a power of two so that L^(A+3)≤Q<2L^(A+3). Among units modulo Q that are 1 modulo ℓ, exactly half have χ_Δ=−1. Indeed otherwise this character factors through the units modulo ℓ, contradicting its conductor. The selected set is a coset of the kernel of the restricted character. Its proportion in all units is 1/(2(ℓ−1)).

Use the [quantitative Linnik theorem, Theorem 2](https://terrytao.wordpress.com/2015/02/22/254a-notes-7-linniks-theorem-on-primes-in-arithmetic-progressions/) for ψ(x;Q,b) with x≥L^C, choosing C large enough for the modulus range. Its relative error apart from the possible exceptional term is

    O(exp(−c log x/log Q) + log² Q/Q)

for an absolute c>0. The possible exceptional term has sign opposite to that of the exceptional real character on b. By Landau–Page, choosing the exceptional threshold small enough, there is at most one primitive exceptional character across all our comparable moduli. The constants in the nonexceptional estimate can be weakened accordingly. The exceptional character averages to zero on the specified coset unless trivial on its underlying subgroup. If trivial there, its value is constantly ±1 on the coset. A positive value (the only harmful case) means it is trivial on the entire subgroup of units equal to 1 modulo ℓ. Hence its primitive conductor divides ℓ, so equals ℓ. Discard this single possible ℓ for now.

Summing the estimate over the specified classes therefore gives at least x/(2(ℓ−1)) times one minus the indicated errors. Passing from ψ to the sum of log r over primes costs O(√x log² x), negligible even after multiplication by ℓ. Partial summation against 1/(x log x) from L^C to B^.01 gives (1). Specifically the lower boundary subtraction is O(1) after normalization by ℓ−1 using the same theorem with the exceptional term bounded, and the exponential error integrates to O(1) by substitution v=log x/log Q. The second error costs O(W log² Q/Q). The main integral is ½ log((.01L)/(CW)).

For the one discarded ℓ, use r≥exp(√L) instead and the Siegel–Walfisz prime number theorem in the same classes. Here Q≤(log r)^(2A+8) eventually. Any required fixed power saving in log r is available, so partial summation gives at least ¼ log L−O_A(1) in place of (1).

## Sieve at the bases

On a dyadic interval [X,2X) with X≥B, forbid zero modulo every odd prime r≤B^.01, plus the ℓ−1 classes above at the chosen testers. Denote these counts by ν(r). Applying the [Selberg square bound](../split_tail_sieve.md) at z=B^.05 gives an upper bound

    X/G(z) + O(z⁴)

up to an absolute constant, where G sums the squarefree products of ν(r)/(r−ν(r)) up to z. This error remains valid for growing ℓ since ν(r)≤r and the Selberg weights have modulus ≤1. At least half the full Euler product is retained: the expected log of the product in the normalized measure is ∑ ν(r)log r/r. Its baseline is (.01+o(1))L by Mertens. The extra tester contribution is at most (.01+o(1))L even if we ignore χ_Δ, by the progression estimate detailed below. Thus the expectation is less than .025L=½ log z.

For precision the direct proof uses the same quantitative Linnik estimate on the class 1 modulo ℓ, with modulus padded as above, starting at L^C. If the exceptional character does not factor modulo ℓ it averages to zero, and if it does factor the sign on this subgroup is positive, decreasing the count. Thus the log-weighted extra sum is at most .01L+O_A(log Q)+o(L) by integrating the exponential error against dx/x. For the fallback range Siegel–Walfisz gives the same bound.

By (1) and Mertens the count of possible bases is consequently

    ≪_A (X/log B) √(W/L),

with √(W/L) replaced by L^(−1/4) for at most one ℓ. The estimate holds for each fixed N's character and all base intervals at once. No union over discriminants is needed.

## Turning the counts into a size lower bound

Set H=η√(LW) with a sufficiently small fixed η>0. Put Y=B^τ and λ=1/(H Y log Y). Give each prime q≥B the baseline index allowance

    (u(q)−λ H log q)_+,    u(q)=log(q/(q−1)).

If q occurs with exponent a≥H then its contribution to log I(m²) is at most this allowance plus λa log q. At any smaller exponent the bound holds with an extra charge ≤min(u(q),λ H log q). This charge is only needed when u(q)>λa log q. In particular q≤C_w Y H/a by log q≥log B. Every such exponent a is positive and even, so some odd prime ℓ≤a+1 divides a+1. For large B it lies below √(LW), and q≤2C_w Y H/ℓ.

For a fixed ℓ, summing the extra charge on dyadic intervals up to Y costs O_{w,A}(√(W/L)/L): the cost per prime is O_w(1/Y), and the counts sum geometrically. Above Y each interval up to 2C_w Y H/ℓ costs at most the same by u(q)≤2/q. Hence the total over ℓ is

    ≪_{w,A} √(W/L) / L · ∑_{ℓ≤H+1 prime} (1+log((H+1)/ℓ))
      + O_{w,A}(W L^(−5/4))
    ≪_{w,A} η/L + o(1/L).

Here partial summation with the prime counting bound gives O(H/log H) for the sum. The implied multiplier of η can be chosen independent of fixed η once B is sufficiently large, since log H∼W/2.

The sum of baseline allowances over all primes ≥B equals

    log τ − 1/log Y + o(1/L),

by the prime number theorem with classical remainder. Indeed the cutoff is Y+O(1), the saturated product up to Y has log equal to log τ+o(1/L), and the cost subtraction is (1+o(1))/log Y. Choose η to keep the extra charges below 1/(2 log Y). Since log I(m²)>log τ, we conclude λ log(m²)≥1/(3 log Y), as required.

## Closing the conductor exception for excess two

For **every fixed odd deficient w**, if N=w m² is of excess two and m is supported on primes at least B, then

    log N ≫_w B^τ (log B log log B)^(β/2),

where β=1 except when sf(w)=p is a prime congruent to 3 modulo 4, in which case β=1/(p−1). The nonexceptional case is the preceding result. In the exceptional case p divides w and cannot divide σ(N)=2N+2. Thus for a base q≡1 modulo p, the length a+1 cannot be divisible by p. In particular every such base at exponent a<H still admits the preceding sieve, since we can take ℓ≠p. The remaining bases can conservatively be charged only their actual minimum cost, exponent two.

To verify the modified optimization, set

    Y=B^τ H^β 2^(1−β),    λ=1/(Y log Y).

Use baseline allowances (u(q)−λ h_q log q)_+, where h_q=H for primes that are 1 modulo p and h_q=2 otherwise. The previous extra-charge calculation applies just to the former class, replacing B^τ there by Y/H. This scale has log asymptotic to τ log B, and the bound remains O_w(η/L)+o(1/L) by the same dyadic sum. For the other primes no extra charge is needed.

The baseline sum is log τ−1/log Y+o(1/L). Indeed for h=H or 2 the positive cutoff solves q log q≈Y log Y/h, so its log is log Y−log h+o(1). The saturated log-index sum to this cutoff, weighted by the class density ρ (β or 1−β), is

    ρ log τ + ρ (log Y−τ log B−log h)/(τ log B) + o(1/L)

by the prime number theorem in fixed progressions. The linear terms cancel by the choice of Y. Each cost subtraction is (ρ+o(1))/log Y. Taking η sufficiently small proves the inequality above. In particular even in the exceptional case log N/B^τ must tend to infinity. This conclusion allows the fresh exponents to vary without any common length divisor.

## Finite controls

[evenlength.py](evenlength.py) tests the coset projection over small negative fundamental discriminants and ℓ in {3,5,7,11,13}. All 127 nondegenerate cosets had exactly one harmful primitive quadratic projection, of conductor ℓ. The three conductor exceptions had no inert coset. The check enumerated 4,492 forbidden roots with multiplicity and verified their vanishing geometric sums. [Output](evenlength.log). These are finite controls and give no numerical threshold for the analytic theorem.
