# Simultaneous pseudoperfection through a power of the starting number

Suppose **any odd weird number exists**. Then there are arbitrarily
large odd weird m such that

    bm is pseudoperfect for every integer 2 ≤ b ≤ m^(2/5).

This includes every prime dividing m, even the largest one. More
precisely, for every fixed weird w of either parity and every large X
the construction gives at least X^(21/19+1.95−o(1)) distinct such
multiples m of w, with

    m = X^(97/19+o(1)),    largest prime of m in [X,2X],
    ω(m) = log log X / log(59/40) + O_w(1).

All primes newly adjoined to w are odd. The exponent 2/5 can be
replaced by any constant less than 2.05·19/97. Thus proving that
every sufficiently large odd weird m has even one weird multiple
bm with 2≤b≤m^(2/5) would settle Erdős 470(i) negatively. The
conclusion holds for even bases too, so an obstruction must actually
distinguish the odd case or use other information.

This improves the [logarithmic range](../prescribed_multipliers.md)
and removes the repeated-prime exception of [uniformflip](uniformflip.md)
at a cost in the exponent. This is an ordinary proof for review. No
odd example, nonexistence proof or Lean verification is claimed.

## Why tune with three primes?

Write I(v)=σ(v)/v, S=σ(w), g the smallest positive undershoot of w
by a subset of its proper divisors and t=1+g/S. For h coprime to w
with I(h)<t the gap at m=wh is exactly

    D=gh−S(σ(h)−h)=(S+g)h(1−I(h)/t).

Indeed, the proper divisors divisible by h can contribute at most
h(w−g) below the target, and all others together weigh S(σ(h)−h).
Using both maxima is possible. In particular m remains weird.

A repeated prime p exactly dividing m contributes only I(m)/(p(p+1))
in new reciprocal weight, so a gap on the scale 1/p of m could
prevent the desired conclusion. We will achieve D/m ≍_w X^−2.05
with all primes ≤2X. The next lemma provides this precision.

## A prime triple in a narrow interval

For f(v)=X log(1+1/v), uniformly for z in [2.1,2.2], there are

    ≫ X^1.95/(log X)^3

ordered triples of distinct primes in [X,2X] for which

    z−2δ < f(p₁)+f(p₂)+f(p₃) < z−δ,      δ=X^−1.05.            (1)

Here and below X is sufficiently large. We give the analytic details
because a pointwise prime gap estimate alone does not imply (1).

Let e(v)=exp(2πiv) and A(T) be the average of e(T f(p)) over these
primes. For 1≤T≤X^1.065 we use

    |A(T)| ≪ (log X)^C ( T^−1/6 + X^−.07 )                   (2)

with an absolute C. We use the classical van der Corput second
derivative test (length N, second derivative of size L with fixed
sign gives O(N√L+1/√L)), the van der Corput differencing inequality
and Vaughan's identity. For clarity the required decomposition of
the von Mangoldt function Λ is, with U=V=X^.19,

    Λ = Λ_{≤V} + μ_{≤U} * log − μ_{≤U} * 1 * Λ_{≤V}
                   + (μ_{>U} * 1) * Λ_{>V}.

Stars mean Dirichlet convolution, μ is Möbius, 1 is constant one,
and subscripts restrict support. This follows from μ*1 being the
convolution identity and 1*Λ=log. Apply it on any subinterval of
[X,2X]. Dyadically localize the two outer variables m,n so MN≍X.
All logarithmic losses below can be absorbed into C.

For the middle two terms take m the short variable (the product
of the two restricted variables in the third term), M≪X^.38.
Its coefficient is bounded by 1 or log m using ∑_{d|m}Λ(d)=log m.
In the n sum, remove a possible log n by partial summation. The
second derivative has size T/N². After normalization by X the
bound up to logarithms is √T/N+1/√T, sufficient since N≫X^.62.

For the last term order M≤N, with M≫X^.19. The coefficients on
both sides have mean square at most a power of log X on their
dyadic ranges, by the divisor bound ∑_{n≤x}τ(n)²≪x log³(2x)
(for example τ²≤τ₄ by checking prime powers). Apply Cauchy in n,
then difference the inner m sum with

    H ≍ min(M, M T^−1/3 + X^.15),   1≤H≤M.

For shift 1≤j≤H the n phase is T(f((m+j)n)−f(mn)).
Its second derivative has size Tj/(MN²) and fixed sign, since
∂_m ∂_n² f(mn)=−2Xm/(mn+1)³. Product restrictions at both m and
m+j intersect in an interval of n. After differencing, sum over n
before taking absolute values. The sum of absolute coefficient
products over m at each shift is ≪M times log powers by Cauchy.
Thus the normalized square is bounded, up to log powers, by

    1/H + (1/H)∑_{j≤H} ( √(Tj/M)/N + √(M/(Tj)) )
      ≪ 1/H + √(TH/M)/N + √(M/(TH)).

Here 1/H≪X^−.15, the last term is ≪T^−1/3, and the middle term is
≪ T^⅓/N + √(T X^.15 M)/X ≪ X^−.1425. This proves (2) after taking
square roots, discarding prime powers of exponent ≥2 at cost
O(X^−1/2 log² X) in normalized units and partial summation with
1/log n. The first term Λ_{≤V} is absent.

To deduce (1), choose a nonnegative nonzero smooth function ψ
compactly supported inside (1,2) and average ψ((z−∑f(p_i))/δ)
over all ordered triples. Divide by δ. Fourier inversion gives
the integral of

    ψ̂(δT) e(Tz) A(−T)^3,     ψ̂(u)=∫ψ(v)e(−uv)dv.

For |T|≤log^B X with any fixed B, the prime number theorem with
classical remainder and partial summation replace the prime measure
by normalized dv/log v on [X,2X], with error smaller than any
fixed inverse log power. Its pushforward under f has uniformly
bounded variation and compact support in [0,1] (use the derivative
−X/(v(v+1))). Its transform is O(1/(1+|T|)). By dominated
convergence the low-frequency integral tends uniformly in z to
(∫ψ) times the threefold convolution of the density
1_{[1/2,1]}(x)/x² at z. This is continuous and strictly positive
on the indicated compact interval.

Consecutive f-values at distinct integers are separated by ≫1/X.
Expanding the square and integrating each exponential gives

    ∫_{−R}^R |A(T)|² dT ≪ (log X)² (1+R/X)

by summing reciprocal spacings and using the prime number theorem.
From log^B X to X, use (2) for one factor and the integral
estimate for the remaining square. The result
is o(1) when B is large. From X to X^1.065 the cost is
O((log X)^(C+2) X^(.065−.07))=o(1). Above that, rapid decay of
ψ̂ gives o(1) even using |A|≤1, since δ X^1.065=X^.015.
This proves the asserted lower count before removing collisions.
If a prime is repeated, fixing it leaves O(1) choices for the
third by spacing. The O(X) lost triples are negligible.

## Building the multiplier

Use the fixed a, B, z₀ (the large constant called z there), C,
λ=59/40, and logarithmic scales of [uniformflip](uniformflip.md),
with y=log X. In its last tuning step replace [c/Y,2c/Y] by
[2.1/X,2.2/X]. This changes only the absolute constants in the
interval length estimate. The same short-interval prime input
[Alweiss and Luo](https://arxiv.org/abs/1707.05437) applies.
In detail, for each i through J, log r_i=u_i+O(1) with
u_{J+1}=y and u_{i+1}≤λu_i−(λ−1)C. The allowed length is
≫exp(2u_i−u_{i+1}), large enough for disjoint intervals of length
comparable to r_i^.525 by choosing C large. The prime choices give
log count at least ∑(2u_i−u_{i+1}−O(log u_i))=(21/19−o(1))y.
The product h₀=a∏r_i has log h₀=(40/19)y+O_w(log y), largest
prime ≍_w X^(40/59), and z=X log(t/I(h₀)) in [2.1,2.2].

Now append the three primes of (1), obtaining h. Up to permutations
all choices are recoverable, by size and order. We get
X^−2.05 < log(t/I(h)) < 2X^−2.05. This proves the stated size,
gap and counting estimates.

## Coverage survives deletion of any one prime

For h' equal to h or h/p for any p|h we claim that subset sums of
proper divisors of h' contain [R,T(h')−R], where T(v)=σ(v)−v and
R is bounded in terms of the original fixed choices only. Also
T(h')≫_w h' since I(h)→t>1 and every prime in h is at least B,
which can be chosen so 1/B<(t−1)/4.

Use the same [prime band](../rough_pair_digits.md) in a as before,
omitting the deleted prime if present. This loses at most one prime,
leaving ≫B/log B. Its product M has log M≫B, T(M)≫M/log B,
central radius O(B^6) and maximum gap G=O(B²). Use the proper M
digits scaled by all divisors of h'/M. Adjoining r translates the
previous central interval by r times every previous sum, so the
interval extends with unchanged radius if rG does not exceed its
old length. The gap bound persists by the low fringe and reflection.
This fits the remaining factors of a since they are O(z₀).

Before a retained tuning prime r_i the log length is at least

    log T(M) + ∑_{j<i} u_j − u_{i−1} − O(i+1),

omitting the subtraction for i=0. This allows for one deleted
prime. For i≥1 the sum after subtraction is ≥(u_i/λ−u₀)/(λ−1)
by u_{j+1}≤λu_j. Its coefficient of u_i is 1/(λ(λ−1))>1.
Thus the length exceeds r_i G uniformly by choosing z₀ large:
u₀=O(log z₀), log T(M)≫B=z₀^(1/t), and u_i≥1.1^i u₀.
Before the three final primes the log length is at least
(40/19−40/59−o(1))y>y+log(2G), enough for each of them.
Finally each omitted proper digit (a multiple of M) is ≤h'/B,
below the length ≫h'/log B. Insert these digits individually.
This proves the claim.

## Every multiplier

For a prime p first seek a subset of divisors of m
coprime to p summing to pD. If p divides m, take h'=h/p for
p|h and h'=h otherwise. The preceding interval works since
p≤2X, D→∞ and pD/h' ≪_w p² X^−2.05=o(1).
For fresh primes p we have h'=h and need a constant adjustment:
D/h≤2(S+g)X^−2.05. Consequently the interval works at least for

    p ≤ c_w X^2.05,    c_w=(t−1)/(8(S+g)).

This includes all p≤m^(2/5) eventually because (97/19)·2/5<2.05.
Add p times the proper undershoot of m of size m−D. The two
families are disjoint by divisibility by p, and all digits are
proper in mp. This represents mp. Scaling by b/p for any prime
divisor p of b proves the assertion.

## Exact controls

[powerflip.py](powerflip.py) · [Output](powerflip.log).
The even weird integer 6071999710=70·331·503·521 has D=2581.
For every prime through 33606 the needed pD is certified by an
interval and a separate bitset, with the six dividing primes
checked after deleting their multiples. Thus all multipliers from
2 through 33606 work. The triple tests use rational product windows
of relative width about X^−2.05 at 33 sample targets. They are
controls, not a verification of the analytic prime estimate.
