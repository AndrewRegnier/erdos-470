# An average approximation criterion for odd weird numbers

For n odd let A(n) be the distinct subset sums of the numbers 1/d for d∣n, d>1, including the empty sum. Write U(n)=σ(n)/n−1 for their total and define
\[
 F(n)=\operatorname{dist}(1,A(n))-(1-U(n))_+ .
\]
Set F(n)=0 at even n. This is nonnegative. At a deficient number the total itself is the nearest sum. At a perfect or pseudoperfect number the distance vanishes. Thus at an odd weird number F(n) is exactly its smallest relative error in approximating one by these unit fractions.

The mean M=lim_{X→∞}Σ_{n≤X}F(n)/X exists and is an effectively computable nonnegative real. Moreover **M=0 if and only if there is no odd weird number**. This is an ordinary proof, using the multiplier argument and a uniform tail estimate. Its missing analytic input is precisely a zero mean. It asks only about relative approximation.

### Effective approximation of the mean

Truncate the denominators to d≤B and form F_B from the truncated digit set and total by the same formula. It is periodic with period 2L where L is the least common multiple of odd integers through B. Write M_B for its exact mean over one period. Adding digit weights of total t decreases the distance to 1 by a quantity between zero and t, and decreases the deficiency correction by a quantity between zero and t. Therefore |F(n)−F_B(n)|≤Σ_{d∣n,d>B}1/d at odd n. Summing over n≤X, then dividing by X, bounds the error by Σ_{d>B}1/d²≤1/B uniformly in X. The periodic means are Cauchy by the same argument for two finite cutoffs. Hence M exists with |M−M_B|≤1/B. The explicit calculator sums over divisibility cells gcd(n,L)=g at odd n; each occurs φ(L/g) times in one period. Meet-in-the-middle on the weights L/d computes each finite distance exactly. [Periodic calculator](gap_moment.py)

Parities sharpen the limiting bound. For each odd d, the density of its odd multiples is 1/(2d); dominated convergence for the summable reciprocal-square tail gives |M−M_B|≤(1/2)Σ_{d>B, d odd}1/d²≤1/(4(B−1)) for B≥2, using 1/d² ≤ (1/(d−1)−1/(d+1))/2 on odd d.

### Why any one witness makes the mean strictly positive

Let w be odd weird and s=σ(w). Take k coprime to w with 2s(σ(k)−k)<k. Every proper-divisor subset sum at wk has form ak+r where a is a proper-divisor subset sum at w and 0≤r≤s(σ(k)−k)<k/2. If a<w this is below wk−k/2. If a>w it is at least wk+k. The middle case is excluded by weirdness. Abundance passes to wk. For odd k we obtain F(wk)≥1/(2w). The [pinned multiplier gap lemmas](MultiplierGap.lean) verify the layer decomposition and the sharp endpoint transport.

Using the [rough-multiplier count](density.md) with parameter 2s instead of s, these good odd k have lower density at least 1/(32s). Specifically use the rough cutoff 64s², retain at least 1/(16s) of all integers by the totient bound, and discard at most 1/(32s) in the reciprocal-tail estimate. Thus M≥1/(64w²s)>0. Conversely, if there are no witnesses, F vanishes identically.

Even the one-sided version is enough. If for every c>0 all sufficiently large odd abundant n have a proper-divisor sum z with n≤z and c(z−n)<n, the exact target is false. Choosing a prime multiplier p>σ(w) above the cutoff for c=w would violate this approximation strictly. Conversely if every odd abundant number is pseudoperfect, take z=n. [Lean statement](ApproximateTarget.lean)

### What the numerical values mean

At B=15 the exact periodic mean is 491/2029052025. The sole abundant cell contains every odd denominator through 15. No subset of those reciprocal weights equals one. At larger cutoffs additional denominators can supply such a representation, and new abundant cells can appear. Thus the sequence M_B need not decrease. The rigorous error bound is larger than the observed means at the tested cutoffs. No sign of the limiting constant follows from these experiments.

The [gcd-cell estimates](moment_cells.md) give an exact conditional first moment and refined upper and lower bounds.
