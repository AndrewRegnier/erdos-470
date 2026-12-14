# A two-factor inequality for large prime divisors of s+1

For any fixed 0<a<b≤1, at least a fraction .5577 of primes s in (aX,bX] have a prime factor of s+1 above √X, for all sufficiently large X. The same conclusion holds with any fixed positive multiple of √X. This is a lower bound, with no claim of literature priority.

Consequently, for every weird integer n whose prime factors are at least B as B tends to infinity, the arguments of [roughcost](roughcost.md) and [roughglobal](roughglobal.md) give

    log n ≥ (2^.5577−o(1)) B²,
    0 < σ(n)/n−2 ≤ exp(−(2^.5577−o(1)) B²).

This improves the coefficient in those notes. It leaves small absolute excess open. The analytic argument is for review.

## Which factors can fit together?

Sample s uniformly among the indicated primes. Write x=log p/log X for each prime factor p of s+1, with multiplicity. Put Z equal to the sum of x≤1/4, and call the x in (1/4,1/2] the middle factors. Standard Bombieri–Vinogradov estimates give

    E Z=1/4+o(1),   E Z²=3/32+o(1),
    E ∑_{middle} f(x) = ∫_{1/4}^{1/2} f(x) dx/x + o(1)

for continuous f. For clarity, first cut the first two moments at 1/4−ε and the middle range at 1/2−ε. For distinct primes the joint probability summed with the weights has main terms 1/((p−1)(q−1)) by the theorem for residue −1 modulo pq. Each modulus occurs at most twice. On the diagonal the main term uses 1/(p−1). Partial summation gives t and t²+t²/2 at cutoff t. Brun–Titchmarsh bounds the discarded strips in mean by O(ε), and Z is bounded. Extra copies from powers contribute o(1) in mean weight. For p^j≤√X with j≥2 use Brun–Titchmarsh and convergence of ∑ log p/φ(p^j) over these powers. For larger powers use the integer count O(X/p^j+1), whose sum is O(√X log X + X^(3/4) log X) by summing the decreasing integral tail above X^(1/(2j)) for each j≤log₂ X. A fixed-factor change of the √X threshold likewise costs o(1) by Brun–Titchmarsh.

Put z=.1, t=.32 and c=1−z. Define f on [1/4,1/2] to be the maximum of

    f₁(x)=1−2(c−x)²,
    f₂(x)=1/2−(c−2t)²+4[c(x−t)−(x²−t²)/2−t² log(x/t)],
    f₃(x)=[1−2(1/4−z)²]/3 + 4(1/4−z)(x−1/4).

All are increasing there (for f₂ use x+t²/x<c), and f₃ is positive. The useful identity for a pair is

    f₂(x)+f₂(y)−1+2(c−x−y)² = 4t² [u−1−log u] ≥ 0,   u=xy/t².

If there is no factor above √X then Z plus the sum of the middle factors is 1+O(1/log X). We may restrict to s+1≤X by dropping at most one prime. Thus there are at most three middle factors. With zero, 2(Z−z)² exceeds 1 asymptotically. With one, f₁ supplies the shortfall to 1. With two use the pair identity. With three, the sum of f₃ is the tangent majorant for the concave function 1−2(c−v)² at v=3/4, where v is the sum of the three factors. Consequently

    1_{no factor above √X} ≤ 2(Z−z)² + ∑_{middle} f(x) + O(1/log X).

The expectation on the right, apart from o(1), is bounded by .442231 using the [rational upper sum](shiftpair.py) with [output](shiftpair.log). It uses right endpoints for f and left endpoints for x in the denominator. The logarithm is bounded below by the first six terms of twice the inverse hyperbolic tangent series minus an absolute bound on the tail. This proves the stated fraction with strict slack.

To transfer the fraction, apply the endpoint sieve of roughcost with arbitrarily small fixed δ, then discard missing receivers and the bounded number of common prime factors as there. The resulting fraction .5577 on each fixed relative interval can be used in its cost inequality at X=2^.5577 B². The integral loss is .5577 log 2. The same replacement applies to the near-abundant divisor in roughglobal, since its log index falls short by at most o(1/log B). Neither step requires independence across source primes.
