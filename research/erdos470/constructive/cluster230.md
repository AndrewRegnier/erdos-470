# Run 230 — A finite separation bound for arbitrary exponents

Let m be deficient with D=2m−σ(m)>0. Take j≥3 distinct odd primes
p=q₁<⋯<q_j=p+w, coprime to m, with arbitrary positive exponents a_i.
Put M=m∏q_i^a_i. If p≥1000 and

    p > 6 j D (w+1)²,

then exactly one of the following two alternatives applies.

* I(M)−2 ≥ j³/(50p³), and σ(M)−2M > m.
* 2−I(M) > 1/(4Dp²).

No window, upper bound on j, minimality, or asymptotic hypothesis
is used. In particular a solution with 0<E≤m must satisfy

    w+1 ≥ √(p/(6jD)) > p/(√(12m) j).

The last inequality uses D<2mj/p by Euler saturation. This applies
to **any** choice of j full prime powers of an odd abundant N with
E below its least prime, whenever the complementary m>1 is deficient.
In fact such an m is deficient by the [scaling argument](replay227.md).
The case m=1 cannot be abundant under the narrowness hypothesis,
since j≤1+w/2 and the reciprocal mass is then below 1/2.

## Proof

Shift the linear primes to y_i=q_i+1 and leave all other y_i=q_i,
as in [the reviewed calculation](audit230.md). Write μ for their
mean, x_i=μ+i−(j+1)/2, and f(x)=log(x/(x−1)). The shifts keep the
y_i strictly increasing. They therefore majorize the x_i. Indeed
the deviations y_i−x_i increase weakly and sum to zero, so the
sum of supporting linear terms for any differentiable convex
function at the x_i is nonnegative. Also x₁≥y₁ and x_j≤y_j.

Set V=∑(y_i−μ)²−∑(x_i−μ)² and let

    Δ = log I(M/m) − ∑ f(x_i).

The narrowness assumption gives w+1 < √(p/18) < .01p.
On [p,p+w+1], f''(x)/2 is between .96/p³ and 1.01/p³,
by 1/x³ ≤ f''(x)/2 ≤ 1/(x−1)³. Apply the supporting-line
argument to f minus the lower quadratic and the upper quadratic
minus f. If h exponents are nonlinear, their log corrections
log(1−q_i^(−a_i−1)) cost at most 1.001 h/p³ altogether.
Thus

    .96 V − 1.001 h ≤ p³ Δ ≤ 1.01 V ≤ 1.01 j(w+1)².

Odd spacing gives y_l−y_i≥2(l−i)−1. By pairwise variance,
V≥(j−1)(j−2)(3j+1)/12. For j≥4 the lower bound on p³Δ
therefore exceeds both j³/100 and 1/2 (divide by j³ and use
the increasing factors 1−1/j, 1−2/j, and the bound 3j+1≥3j).
For j=3, V≥8/3 by minimizing over the two integer gaps of total
at least three. If h=3 then V≥6 since both gaps are at least two.
Otherwise h≤2. Again p³Δ exceeds j³/100 and 1/2.

The sum of f(x_i) telescopes to

    F(μ)=log((μ+(j−1)/2)/(μ−(j+1)/2)).

It equals log(2m/σ(m)) at μ₀=2mj/D−(j−1)/2. Both arguments
are in its domain. Consequently

    log(I(M)/2)=Δ+F(μ)−F(μ₀).

For μ≤μ₀ the right side is at least Δ. Exponentiating gives
both positive assertions since M≥mp³. For μ>μ₀ the gap is at
least 1/(2jD) by integrality. On [μ₀,μ], −F' is at least
j/(p+w+1)². Thus F(μ₀)−F(μ)>.49/(Dp²), whereas
Δ<1.01/(6Dp²). This gives I(M)/2<exp(−.3/(Dp²)).
Using 1−exp(−t)≥t/2 for 0≤t≤1 proves the negative assertion.

## Consequences for weird numbers

At a [Run 227 failed prefix](run227.md) with D/B tending to
infinity the **entire remaining tail**, of arbitrary rank k,
must satisfy

    Q−p+1 ≥ √(p/(6kD)) > p/(√(12m) k).

Indeed k≥pD/(2m) tends to infinity, and the positive alternative
would give E/N ≥ (k/p)³/50 > D³/(400m³), contradicting the product
bound. In particular every such family with Q−p+1=o(p/(k√m))
is excluded. This removes the subpower rank assumption from the
quantitative entire-tail comparison. For very large k the bound
can be weaker than odd spacing. Combining 2k−1≤Q−p+1 with the
last inequality also gives Q−p+1≫√p/m^(1/4) uniformly.

For a **proper initial cluster** of j≥3 tail primes satisfying
the narrowness assumption, its product with m is deficient by
full-power minimality. The second alternative forces the rest
of the tail to carry reciprocal prime mass >1/(8Dp²) by Euler
saturation. In particular a jump past Y requires more than
Y/(8Dp²) distinct later primes. This gives a finite version of
the truncated-cluster test without assuming k=m^o(1).

The argument puts no useful restriction on a well-spread tail
merely from its cardinality. In particular it leaves uniform
fourth powers open.
