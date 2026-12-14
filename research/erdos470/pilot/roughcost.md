# A larger least possible size for rough weird numbers

Let B tend to infinity. Every weird N whose primes are at least B satisfies

    log N ≥ (2^κ−o(1)) B²,     κ=(25−√17)/38,
    2^κ = 1.463468… .

If N is squarefree, then for sufficiently large B it satisfies the stronger

    log N > B^(2+10^(−7)).

In fact this second bound holds when **all** exact exponents are odd and N is primitive abundant and weird. The [relative-excess extension](roughglobal.md) also treats arbitrary weird N with all exponents odd, giving log N≥(1−o(1))B^(2+c). In the general squarefree case we can and do take a divisibility-minimal weird divisor: it is still squarefree and rough, and all its proper divisors are deficient. The same minimal-divisor reduction works for the first assertion. We make no explicit claim about the starting B. This is an ordinary proof using the prime number theorem, Bombieri–Vinogradov, Brun–Titchmarsh, an upper sieve, and the [band lemma](../rough_pair_digits.md). The conclusion sharpens the size needed for abundance alone. It leaves all integers above these lower bounds open.

## Few common factors in the initial part

Work with a primitive abundant weird N and log N≤B^(2+c), c=10^(−7). All larger N already satisfy the first claim for large B. Let C contain the full prime powers with prime base ≤B⁴. The remaining primes cost O(B^(−2+c)) in log index by the size budget, so I(C)≥2−o(1/log B), where I(n)=σ(n)/n.

There are only O(1) distinct primes dividing both C and σ(C). Here are the details, which avoid assuming small absolute excess. In some dyadic band [P,2P) with B/2≤P≤B⁴ the number of primes of C is ≫P/log B by pigeonholing their log-index contributions. Let M contain their full powers. The proper M digits have a central interval of radius R≤P⁶ and maximum gap G≤4P² by the band lemma. Write T=σ(M)−M≫M/log B. Lift these digits through all prime powers in C/M: the initial length T−2R+1 exceeds B⁴G since M≥P^(Ω(P/log B)). Continue in increasing order through further prime powers while the next prime q satisfies qG≤W, with W=Tσ(v)−2R+1 for the current m=Mv. At every step the old central interval joins its translates under the next scale, and the low fringe and its reflection preserve the gap bound. Here W≫m/log B.

If this reaches N, append the omitted M s for proper s|v. Each is at most N/B and fits. The full proper interval forces E=σ(N)−2N<R, by taking the complement of an excess representation. Otherwise the first failure has q≫m/(B⁸ log B). With k remaining prime bases, abundance gives Dq<2km for D=2m−σ(m)>0, by saturating and applying Bernoulli. Thus D≪B^(10+c) log B since k≤B^(2+c). In both cases all primes dividing C and σ(C) divide a nonzero integer bounded by O(B²⁴), either E or D, since C contains full powers. Each is ≥B, proving the assertion.

For y=B^(2+c), let U be the missing primes of N in [B,y]. Above y the total log index is O(1/log B) by the size budget. Mertens' product theorem and abundance give

    ∑_{r∈U} 1/r ≤ log(1+c/2)+o(1) < c.

If log N=O(B²), we will instead use y=A B² for any fixed A>0. Using the prime number theorem with classical remainder in the same comparison gives ∑_{r∈U}1/r=O_A(1/log B).

## Shifted-prime estimates

Call s a source and r a receiver if both are primes and r|s+1. We count sources in J=(aX,bX] for fixed 0<a<b≤1. Write L=b−a. The log weight of the pairs with r>√X is

    ∑_{s∈J prime} ∑_{r|s+1 prime, r>√X} log r = (1/2+o(1)) L X.

This is [Goldfeld's theorem for the positive shift](../shifted_prime_sources.md) by differencing, since changing a square-root threshold by a constant factor costs o(X) by Brun–Titchmarsh. Alternatively use the [Bombieri–Vinogradov calculation](../consecutive_graph_extension.md). Each source has at most one such receiver, since s+1≤X+1 is even.

We also need a uniform upper bound at the far endpoint. For each fixed 0<δ≤0.01 at most

    (5000δ+o(1)) L X/log X

sources in J have r>X^(1−δ). Indeed write s=kr−1 with k≤2X^δ. Sieve r on an interval of length LX/k, requiring both r and kr−1 prime. At odd tester primes l≤z=X^.20 forbid zero and k^(-1), the latter only if l∤k. The actual primes exceed z. By the [Selberg square estimate](../split_tail_sieve.md) the upper bound per k is

    2(LX/k) ∏_{3≤l≤X^.04 prime} (1−ν(l)/l) + O(z⁴),

where ν(l)=2 except for ν(l)=1 at l|k. The truncated denominator retains at least half the product since its mean log divisor is at most (.08+o(1))log X < (log z)/2. The generic product is bounded above by the product of (1−1/l)² over the odd testers, hence ≤(1.2/(.04 log X))² by Mertens. The correction factor is F(k)=∏_{l|k odd prime}(1+1/(l−2)). Expanding over divisors gives

    ∑_{k≤2X^δ} F(k)/k ≤ (1+log(2X^δ)) exp(∑_{j≥3} 1/(j(j−2)))
                        ≤ (2.12+o(1)) δ log X.

The error O(X^(.8+δ)) is negligible. This proves the stated conservative constant.

## A lower bound on the source fraction

In the uniform probability space of primes s in J, take t fixed with 0<t<1/4, and set

    Z(s)=∑_{l≤X^t prime, l|s+1} log l/log X.

Then E[Z]=t+o(1) and Var(Z)=t²/2+o(1). For the first moment use Bombieri–Vinogradov on l with the class −1. For the second use l on the diagonal and products of two distinct primes off the diagonal. These moduli are at most X^(2t), the normalized weights including multiplicities are bounded by 2, and the total error after division by the prime count tends to zero. The diagonal main term is ∑(log l/log X)²/(l−1)=t²/2+o(1) by partial summation. The off-diagonal contribution is the square of the mean up to o(1), since ∑(log l/log X)²/(l−1)²=o(1).

Let A be the event of a receiver above √X and let α be its probability. On A we have log r/log X ≤ 1−Z(s)+o(1), since r and the primes counted in Z are distinct factors of s+1. Cauchy–Schwarz for the covariance and the log weight just proved give

    1/2 ≤ α(1−t)+ t √(α(1−α)/2) + o(1).

Take any subsequential limit and then t↑1/4. Solving gives liminf α≥κ. In particular, removing the upper endpoint r>X^(1−δ) leaves a lower density κ−5000δ on every fixed interval J. A lower threshold that is any fixed constant times √X instead of √X does not change this conclusion.

## Cost of an odd exponent

Assume now log N=O(B²) and put X=2^κ B². Take a fixed interval J as above. Demand r>max(B,√X), r≤X^(1−δ). For fixed δ the missing receivers from [B,X] account for at most

    ∑_{r∈U, r≤X^(1−δ)} π(X;r,−1) ≪_δ (X/log X) ∑_{r∈U} 1/r = o(X/log X)

by Brun–Titchmarsh. The O(1) common prime factors of C and σ(C) likewise account for o(X/log X) sources. All other selected receivers divide C but not σ(C). Thus s must be absent or have even exponent in N: otherwise r|s+1|σ(C). Sending δ↓0, the proportion of primes in J forced to be absent or have exponent at least two is at least κ−o(1). This statement refers to the actual N and holds separately on every fixed subinterval.

For each prime s≥B write w_s=log(s/(s−1)), λ=1/(X log X), and set cost multiplier c_s=2 on the forced sources, 1 elsewhere. It suffices to use forced sources up to X. For a prime present its log-index contribution is at most w_s and it costs at least c_s log s in log N. Consequently

    log 2 < log I(N) ≤ λ log N + ∑_{s≥B prime} (w_s−λ c_s log s)_+ .

With all multipliers one, the sum is

    log 2 + (log(2^κ)−1+o(1))/log X.

Indeed the cutoff is X+O(1) by w_s=1/s+O(1/s²). Apply the classical prime number theorem with remainder to the saturated product from B to X and to the Chebyshev sum, and expand log(log X/log B).

On s=uX in any fixed compact subinterval of (0,1], raising the multiplier from one to two subtracts

    (min(1,1/u−1)+o(1))/X

uniformly. The interval source fraction, the prime number theorem and lower Riemann sums therefore give a subtraction of at least

    (κ∫₀¹ min(1,1/u−1) du − o(1))/log X = (κ log 2−o(1))/log X.

One may first stay above fixed u>0 and then let the lower endpoint tend to zero. Since log(2^κ)=κ log 2, rearrangement yields log N≥(1−o(1))X as claimed.

## When all exact exponents are odd

Assume for contradiction log N≤B^(2+c) with every exponent odd. For each dyadic X in [B^1.95,B²] take J=(X/2,X]. Receivers above √X have total log weight (1/4+o(1))X. By Brun–Titchmarsh on [1,X], receivers between √X and X^.52 contribute at most

    (2/.48 + o(1)) X/log X · ∑_{√X<r≤X^.52 prime} log r/(r−1)
      = (1/12+o(1))X.

Receivers above X^.99999 account for at most (.025+o(1))X by the endpoint bound. Thus at least (.14+o(1))X/log X sources have receivers in the remaining range. They exceed B since 1.95·.52>1. The missing-receiver bound now costs at most (200000+o(1)) c X/log X, and the O(1) common factors cost o(X/log X). Hence at least .1 X/log X sources are missing from N in each dyadic interval. They belong to U. Summing their reciprocals over these disjoint intervals gives at least

    .1 ∑_X 1/log X ≥ .1(.05/(2 log 2)−o(1)) > c,

contradicting the bound on U. All asymptotic estimates here are uniform over the indicated dyadic scales because their lower endpoint tends to infinity and the relative interval and exponents are fixed.

## A further consequence and finite checks

For arbitrary weird N with log N≤B^(2+c), the same proof applied to a minimal weird divisor gives

    ∑_{s prime, s²|N, B^1.95/2<s≤B²} 1/s > 0.003

eventually. Indeed at least .1 X/log X sources per indicated dyadic interval must be absent from that divisor or have even exponent in it. The absent primes cost at most c in reciprocal sum in total. Every present prime of even exponent still has its square dividing N.

[roughcost.py](roughcost.py) checks the arithmetic constants and counts sources in three finite intervals, comparing factorization to counting progressions. In the largest interval (524288,1048576] there are 23,715 sources with a receiver above 1024, using 10,520 distinct receivers. These are illustrative checks and supply no effective cutoff for the analytic proof. [Output](roughcost.log)
