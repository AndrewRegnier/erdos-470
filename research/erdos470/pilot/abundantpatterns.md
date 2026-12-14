# Counting primitive pseudoperfect numbers with almost unrestricted representations

Fix any positive nonpseudoperfect w, including w=1. Write S=σ(w), g for its least positive undershoot by distinct proper divisors, t=1+g/S, F=St/w and I(n)=σ(n)/n. For all sufficiently large X, at least

    X exp(−(√2+o(1)) √(log X log log X))

distinct primitive pseudoperfect n≤X are of the form wh with h squarefree and its least prime tending to infinity. They satisfy

    I(n)−F ≍_w exp(−√((log X) log log X / 2)).

In each n we can designate **all but at most (log n)^(3/2) proper divisors** as free. Every inclusion or omission pattern on these free divisors extends to a representation of n. In particular there are at least 2^(τ(n)−1−(log n)^(3/2)) representations, where τ counts divisors. This combines [counting](manyprimitive.md) with [simultaneous free choices](freepatterns.md). The proof is asymptotic and uses a published short-interval prime theorem.

## Logarithmic scales

Put L=log X, y=√(L log L / 2), Y=exp(y), z=log y, B=z^(1/t). Take the longest consecutive prime product a starting at the first prime ≥B with log I(a)<log t−z^(−2). The first rejected prime q satisfies q∼z by the prime number theorem with classical error. Indeed the index product through cz is t+log(c)/log B+o(1/log B) for fixed c>0 by partial summation, as in manyprimitive.md. Thus log a=O(z), ω(a)=O(z/log z). Put

    d₀=log(t/I(a)),    u₀=log(1/(exp(d₀)−1)).

We have z^(−2)<d₀≤z^(−2)+log(1+1/q), so exp(u₀)≥q−O(1) and exp(u₀)≤z². Choose J nearest to log(0.82 y/u₀)/log(1.416), and define u_i=u₀(0.82 y/u₀)^(i/J) through i=J. Consecutive ratios tend to 1.416. Let A be the sum of all u_i including both endpoints. Then A∼(1.416/0.416)0.82 y and J∼log y/log(1.416).

## The free prime product

Reserve T=L−A−y−√y for a product of k primes. Take D=floor(y/log y), k=ceil(T/(y−2D)), m=floor(T/k)−1. For each ordered sequence of k integers i in [−D,D] summing to zero take distinct primes, one per slot in [exp(m+i),exp(m+i+1)). Each prime is between exp((1−o(1))y) and Y. The product has log in [T−2k,T]. The number of ordered sequences is at least (2D+1)^k/(2Dk+1), since convolution preserves symmetry and unimodality here (a symmetric unimodal sequence is a positive combination of centered interval indicators). Each slot has ≥c exp(m+i)/y choices after earlier selections by the prime number theorem. Dividing by k! gives log count at least

    T−k(log k+log log y+O(1))−O(log y) = T−y+o(y),

using k∼L/y and log k∼(log L)/2.

## Tuning with many choices

Begin with a and this free prime product. At step i write d for the current log deficit below log t. Choose a prime r_i so that d−log(1+1/r_i) lies in

    [exp(−u_{i+1}),2 exp(−u_{i+1})]     if i<J,
    [0.2/Y,0.3/Y]                        if i=J.

At step zero d=d₀−O(k exp(−(1−o(1))y)). At every step x=1/(exp(d)−1) is comparable to exp(u_i). Inverting the decreasing log function, the allowed interval lies above x by distances comparable to exp(2u_i−v), and has length comparable to that same quantity, where v=u_{i+1} or y respectively. This follows by the derivative −1/(x(x+1)) and v−u_i→∞ uniformly. In particular the first choice is above q, and subsequent choices strictly increase and remain below the free prime range.

By Huxley's prime number theorem in short intervals (On the difference between consecutive primes, Invent. Math. 15, 1972, 164–170, exponent 7/12), the log number of choices is at least 2u_i−v−O(log u_i). Indeed 2−v/u_i eventually exceeds 0.5835 uniformly, so one may use disjoint subintervals of length x^0.5835. Each selected log prime equals u_i+O(1). The total log count from tuning is therefore at least A−y+o(y) by telescoping. Finally append any prime in [2Y,3Y], with log count y+o(y). The resulting multiplier h satisfies

    log(I(h)/t) ≍ 1/Y,

since 1/3>0.3. Removing the largest prime returns below t, as does removing any other multiplier prime. The log of wh lies between L−o(y) and L, since k=o(y) and all rounding and tuning overhead outside the free product is O_w(log y). All choices are recoverable by prime size and order. Summing the three log counts gives L−2y+o(y).

## Primitivity and the correction interval

For any fixed divisor u of w the least undershoot g(u) satisfies g(u)/u≥g/w by scaling. For proper u, I(u)<I(w), so 1+g(u)/σ(u)>t. A representation of uh requires I(h)≥1+g(u)/σ(u), by separating terms divisible by h from the remaining total σ(u)(σ(h)−h). Thus any single prime deletion from wh fails pseudoperfectness for large X. It remains to construct representations.

Let b=a times the tuning primes, h=bV. Within a take M the product of the primes of a dyadic band [P,2P) with B≤P<2B. The [band lemma](../rough_pair_digits.md) applies by the prime number theorem. Its proper digits have total U=σ(M)−M≫M/log P, central interval [R,U−R] with R≤P⁶ and maximum gap G≤4P². Scale them by all divisors of b/M. This gives total H=Uσ(b/M)≫b/log P and interval [R,H−R] with the same gap bound. Indeed each new prime r translates the existing central interval by r times each old attainable sum. The translates join when rG is at most the old length, and the low fringe survives with its reflection. This holds first for the rest of a since log M∼P≫log z. For tuning prime i the log available length is at least log U+sum_{j<i} log r_j−O(1). This exceeds log G+u_i+O(1) uniformly, since u_i≤u₀+0.5 sum_{j<i}u_j eventually, u₀=O(log z), and log r_j=u_j+O(1) with min u_j→∞.

Order the k+1 primes of V and let V_j be their prefix products, including 1 and V. Reserve as correction weights the preceding digits for b multiplied by each V_j. All are distinct proper h divisors. They cover [R,H sum_j V_j−R] by the same joining argument since H−2R+1≥3YG by log b∼A>2y. Its upper endpoint is ≫h/log P.

## Extending every pattern

Fix a top-layer sum h(w−g) using proper divisors of w scaled by h. From the lower layer of weights u d, u|w and d|h with d<h, we must omit exactly

    Sσ(h)−(S+g)h ≍_w h/Y.

Designate as free all lower weights outside the correction set for which V/gcd(V,d) contains at least two primes. Their combined mass divided by h is at most

    S I(h) sum_{r<s primes dividing V} 1/(rs) ≤ exp(−(2−o(1))y),

by summing over pairs missing from d. Thus any prescribed free omissions leave a residual within the correction interval, since h/Y≫R and 1/Y=o(1/log P). Omit the corresponding correction weights and include the remaining lower weights.

Counting also the top layer, at most (τ(w)+1)(k+2)τ(b) weights are reserved or constrained. As τ(b)=2^(ω(a)+J+1), this bound is at most

    y^(1+log 2/log(1.416)+o(1)) ≤ (log n)^(3/2)

eventually, using 1.416²>2 and log n∼L. This proves the assertion.

Taking w=1 gives an unconditional odd squarefree family. Taking any hypothetical odd weird w gives the same lower count with I(n)≥2+η for η=F−2>0. In particular an upper bound with any constant larger than √2 in the negative exponent for these constrained odd primitive families at every fixed η>0 would exclude odd weird numbers. No such upper bound is proved here.

## Exact finite controls

[patterncheck.py](patterncheck.py) checks primitivity and finds the longest initial segment of the sorted proper divisors on which all choices extend. It uses reflection to test each segment, then tests every pattern directly on the winning segment. For 153153 the first 21 of 47 proper divisors are free. For the even control 70·149·151 the first seven are free. The shorter extension 70·139 has no nonempty free initial segment. These illustrate the property without testing an asymptotic cutoff.

## A necessary number of constrained divisors

For these same n, **every** choice of a free family must leave at least
(1−o(1)) log n / log 3 constrained proper divisors. Indeed let C be the
subset sums of the r constrained weights and A the subset sums of
the free weights. The extension property means n−A is contained in C.
Thus the entire proper-divisor sumset A+C is contained in n+C−C,
which has size at most 3^r by signed coefficients. The correction
interval above already gives at least a constant times h/log P different
sums for the full family, independently of the new designation. Taking
logs proves the claim. This gives a lower and upper bound for the same
optimization problem on the constructed family.
