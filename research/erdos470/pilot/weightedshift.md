# A weighted lower bound for prime factors of the positive shift

Let J=(aX,bX] for fixed 0<a<b≤1. Among primes s in J, the proportion α for which s+1 has a prime factor greater than √X satisfies

    liminf α ≥ κ = 0.554378,     2^κ > 1.468535356043250.

This suffices in the cost calculation of [roughcost.md](roughcost.md) for the bound log N ≥ (2^κ−o(1)) B² for weird N supported on primes ≥B. The improvement concerns the shifted-prime input only. The argument uses Goldfeld's theorem for the positive shift, Bombieri–Vinogradov, and Brun–Titchmarsh. [The certificate](weightedshift.py) verifies the finite numerical estimates with exact rational arithmetic. [Replay output](weightedshift.log).

## Weights and covariance

Choose s uniformly among the primes in J. Let A denote the event being counted. There is at most one prime r>√X dividing s+1 for large X, since s+1≤X+1 is even. By [Goldfeld's theorem](../shifted_prime_sources.md) applied at the two endpoints, the mean contribution of log r/log X, counting zero off A, is 1/2+o(1). Replacing either square-root cutoff by √X changes the log-weighted sum by o(X) by Brun–Titchmarsh and the prime number theorem.

Write x_l=log l/log X and let Z sum w(x_l) over distinct prime factors l of s+1. Define w(x)=x on [0,0.19] and zero above 0.30. For i=190,...,299, let w be constant on (i/1000,(i+1)/1000], equal to the midpoint value of the linear interpolant at the following knots.

| x | .19 | .20 | .21 | .22 | .23 | .24 | .25 | .26 | .27 | .28 | .29 | .30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| value | .19 | .19 | .187 | .181 | .171 | .158 | .141 | .121 | .098 | .071 | .042 | .010 |

All the constant values are at most 0.19, so 0≤w(x)≤x throughout, including the left edge of every bin. The certificate checks each edge individually. On A the factors counted by Z are distinct from r. Hence log r/log X ≤ 1−Z+o(1). If the mean of Z tends to μ and its variance has limsup at most v, Cauchy–Schwarz for the covariance gives

    1/2 ≤ α(1−μ) + √(vα(1−α)) + o(1).

## The two moments

The prime number theorem and partial summation give the mean and diagonal second-moment constants

    μ = ∫ w(x) dx/x,      V₀ = ∫ w(x)² dx/x.

Indeed for prime l the probability of l dividing s+1 has main term 1/(l−1). Bombieri–Vinogradov summed through X^0.30 bounds the total probability error by o(1), with the fixed endpoints a,b handled separately. The main term over x≤0.19 uses the standard weighted prime sums for log l and (log l)². On each constant bin (c,d] its contribution is the weight, or its square, times log(d/c).

For the off-diagonal terms use ordered pairs of distinct primes l,h. Their probability main term is 1/((l−1)(h−1)). Summing this prediction everywhere gives μ²+o(1), since the repeated-prime correction ∑ w(x_l)²/(l−1)² tends to zero by dominated convergence. For x_l+x_h≤1/2−η with fixed 0<η<0.01 the total error in this prediction is o(1) by Bombieri–Vinogradov in the class −1 modulo lh. Each modulus occurs at most twice. For the other pairs Brun–Titchmarsh on the interval of length (b−a)X bounds the actual probability by at most

    [2/(1−x_l−x_h) + o(1)] / ((l−1)(h−1)).

The error is uniform here because x_l+x_h≤0.60. Thus only the excess over the predicted main term must be added. Both coordinates in the remaining region exceed 0.19. The prime reciprocal measures there converge to dx/x by partial summation, and their products integrate the bounded piecewise continuous functions in question, whose discontinuity sets are finite unions of line segments of area zero. Take X to infinity before η decreases to zero. After cancellation of μ² the variance has limsup at most

    V₀ + ∬_{x+y>1/2} w(x)w(y) [2/(1−x−y)−1] dx dy/(xy),

where both coordinates lie in [0,0.30]. In particular no estimate of distribution beyond level 1/2 is assumed.

## Rational evaluation

For a pair of constant bins (a,b],(c,d] with b+d>1/2, multiply the two weights by the area of the part above x+y=1/2, then by

    [2/(1−b−d)−1] / [max(a,1/2−d) max(c,1/2−b)].

This bounds the integral from above since each coordinate has the indicated lower bound. Writing H(z)=max(0,z−1/2)²/2, the area is H(b+d)−H(a+d)−H(b+c)+H(a+c). The total ordered area is 1/200. No bin touching the variable-weight part contributes to this integral.

Run `python3 -B weightedshift.py` with assertions enabled. For each logarithm of u≥1 write y=(u−1)/(u+1) and use 2∑ y^j/j over odd j up to 2n−1. The omitted positive tail is at most 2y^(2n+1)/((2n+1)(1−y²)). With n=8 this yields the conservative bounds

    μ ≥ 0.253659191935,      v ≤ 0.030108920009.

Set L=1−0.253659191935 and V=0.030108920009. At k=0.554378 the margin 1/2−Lk is positive. The convex quadratic (1/2−Lz)²−Vz(1−z) exceeds 1.4·10^(−8) at z=k and has negative derivative there. It is therefore strictly positive on [0,k], contradicting the limiting covariance inequality for any subsequential limit in this interval. This proves the stated lower bound. The coefficient check uses n=20 for log 2 and the degree-18 positive Taylor partial sum for exp(k log 2).

As in roughcost.md, removing factors above X^(1−δ) costs at most 5000δ+o(1) in proportion for each fixed small δ. Raising the lower threshold by a fixed constant factor costs o(1). These operations are compatible with taking δ down to zero after the X limit.

## Consequence for relative excess

The near-abundant divisor estimate in [roughglobal.md](roughglobal.md) uses exactly this same source fraction through the cost argument, with an allowed o(1/log B) loss in log index. All subsequent estimates there are unchanged for this fixed coefficient. Hence every weird N supported on primes at least B satisfies

    0 < σ(N)/N − 2 ≤ exp(−(1.468535356043250−o(1)) B²).

This is asymptotic and does not exclude a small positive absolute excess.
