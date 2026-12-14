# An unrestricted relative-excess bound from shifted primes

Put κ=(25−√17)/38, A=2^κ=1.4634687678…, and c=10^(−7). For **every** weird N with all prime divisors ≥B, as B tends to infinity,

    0 < σ(N)/N−2 ≤ exp(−(A−o(1))B²).

If all exact prime exponents of N are odd (in particular for squarefree N), then

    0 < σ(N)/N−2 ≤ exp(−(1−o(1))B^(2+c)).

Neither conclusion requires primitivity, a size ceiling, bounded prime gaps, or bounded prime count. In both statements N/gcd(N,σ(N)) is at least the reciprocal of the displayed upper bound by integrality. The [finite controls](roughcost.py) check arithmetic constants and shifted-prime counts. The earlier [thin-band replay](roughconstant.py) checks 4,095 proper scales in a finite example. These ordinary asymptotic arguments strengthen the [coefficient one bound](roughconstant.md). They do not exclude small absolute excess.

## A near-abundant divisor with few shared primes

We use the following direct consequence of the [shifted-prime cost proof](roughcost.md). Suppose H is B-rough,

    I(H)=σ(H)/H ≥ 2−o(1/log B),     ω(gcd(H,σ(H)))=O(1).

Then log H≥(A−o(1))B². If all its exact exponents are odd then log H>B^(2+c) eventually. Indeed for the former conclusion it suffices to consider log H=O(B²), and for the latter log H≤B^(2+c). Apply the missing-receiver and source estimates there directly to H. All controlled source and receiver primes are below B⁴, and a receiver dividing H and the successor of an odd-exponent source divides σ(H). The initial part of the earlier proof deriving a common-factor bound from weirdness is unnecessary. The lower bound on log I(H) here is log 2−o(1/log B), which changes neither the limiting cost inequality nor the missing-reciprocal contradiction. H itself need not be weird.

## Finding the divisor or covering the excess directly

Let Y be the first dyadic integer ≥exp(64 B^(2+c)), k the product of the full powers in N with prime base below Y. Let g(v) be the least nonnegative undershoot of v by distinct proper divisors, F(v)=I(v)+g(v)/v. We use the [band summation](roughconstant.md) above Y to obtain

    I(N) ≤ (F(k)+O(Y^−2)) exp(O(Y^(−1/16))).

For deficient k we have F(k)=2, which suffices. Perfect or pseudoperfect divisors are impossible by scaling. Assume k abundant.

Form C from the full powers in dyadic bands [P,2P) below Y with at least P/(log P)^4 prime bases of k. The [large starting interval](roughconstant.md) gives

    I(C)≥2−O((log B)^−3),     log C≥(1−o(1))B²,

and a proper-divisor interval [R,T(C)−R] with T(v)=σ(v)−v and R≤P₀⁶, P₀ the highest such band start. Indeed the proof there still applies with this Y. The omitted log index bound sums over all bands from B/2 upwards. The top band has log P₀=O(B^(2+c)), so its normalized width ≫1/(log P₀)^4 dominates the reciprocal mesh error B^(−Ω(B)) used when inserting omitted divisors. In particular log C≥P₀/(log P₀)^3 and R=C^o(1).

Starting at C process remaining nonempty bands in increasing P. With current product H, absorb a whole band if 2P(R+1)≤0.8H. Indeed the proper H digits have maximum gap ≤R+1 from the central interval and length T(H)−2R+1≥0.9H. Lift through the new prime powers then append all omitted H times proper band divisors, each at most the new product divided by B. This preserves the radius R. Stop at the first failed band or when H=k. For every such H,

    F(H)≤2+R/H,

since for an abundant H the upper endpoint T(H)−R must be below H and is an attainable undershoot. If H>Y² no band could fail there, so k=H and the bound suffices. Otherwise log C≤2 log Y forces P₀≤B³ eventually and R≤B¹⁸. Every residual band now has P≫H/B¹⁸.

### One sufficiently populated remaining band

Suppose any residual band has d≥P B^100/H distinct prime bases. Let t be the product of their full powers. Then d≥B^80 eventually. Use [the thin band construction](roughconstant.md) with H in place of C, G₀=R+1, L=ceil(log P) and J=ceil(B⁶). Here are the checks for these varying parameters.

* Among disjoint consecutive prime pairs there are floor(d/5) differences h≤4P/d≤4H/B^100. Thus G₀ h≤0.8H, so every signed difference product attaches by its predecessor. Moreover T(H)≥0.9H and T(H)≤H+R by nonpseudoperfectness.
* The degree-J binomial coefficient on floor(d/5) pairs exceeds 2(2P)^(L+1), since its logarithm is ≫B⁶ log B while L log(2P)=O(B^(4+2c)). The seed radius A₀≤P^O(J) follows from H≤P² and the total weight estimate there. All scales up to (2P)^(L+1) fit.
* For larger scales with many spare primes the replacement count binom(floor(d/2)−L−1,L) exceeds 2^(L+1)P, since its logarithm is ≫(log P) log B. Also 2^L<P, so every replacement scale is earlier.
* For scales with many full primes the earlier H weights contribute at least H d/(4P)≥B^100/4≥G₀ per unit of scale. The two-scale repair applies unchanged since T(H)≥0.9H and P^(d/2)>(2P)^J. This completes the lower family of weights a z, a|H, z|t, z<t, with interval [A₀,σ(H)T(t)−A₀].

Now add the top family t times the proper H digits. The lower interval length exceeds t(R+1), since T(t)/t≥d/(2P) and A₀/t≤P^(O(J)−d). Hence translates join. We have the full proper interval for Ht with radius A₀. Its length exceeds Y(A₀+1) by log t≥d log P and log Y=O(B^(2+c)). Lift through all remaining primes of k, then append the omitted multiples of Ht as before. This gives F(k)≤2+A₀/k≤2+Y^−2.

### No such band

There are O(B^(2+c)) residual bands. Their total log index is O(B^103/H). Hence I(k)−I(H)=O(B^103/H), since I(H)≤2+R/H. Nesting the reciprocal divisor choices gives g(k)/k≤g(H)/H, so F(k)≤2+O(B^103/H). Also I(k)>2 and the two bounds on I(H) imply

    0<|σ(H)−2H|≪B^103.

Consequently gcd(H,σ(H)) has O(1) prime factors, all ≥B. The initial cost consequence applies to H, which contains full powers and inherits the odd-exponent condition when imposed. Substitution in the F(k) estimate and the summation above Y proves both assertions.
