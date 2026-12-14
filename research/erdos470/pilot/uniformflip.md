# One prefix forces primitive representations across a whole prime range

Fix any nonpseudoperfect w, including 1. Put S=σ(w), g the smallest
positive undershoot of w by sums of distinct proper divisors, and
t=1+g/S. Fix any β with 40/59<β<1. For every sufficiently large Y
there are at least

    Y^(21/19) exp(−O_w((log log Y)²))

distinct m=wh with the following simultaneous properties.

* h is squarefree and coprime to w. All primes of m are below Y^β.
  We have log m=(40/19) log Y + O_w(log log Y), and
  ω(m)=log log Y / log(59/40) + O_w(1).
* m is nonpseudoperfect and g(m) is of order m/Y with constants
  depending on w. If w is weird then m is weird.
* For **every integer** 2≤b≤Y with b not dividing m, mb is
  pseudoperfect. For **every prime** Y^β≤p≤Y, mp is primitive
  pseudoperfect, meaning that no proper divisor is pseudoperfect.

Thus a single odd weird base would imply a large family of odd weird
numbers with an unusually rigid test for every small multiplier. For
each such m, any weird multiple mb with b≤Y must have b dividing m.
The same m works for the entire range. In fact the exception is
necessary. For r=r_J the largest prime of h, **mr remains
nonpseudoperfect**. The extra normalized weight from increasing
the exponent of r to two is I(m)/(r(r+1)), which is o(1/Y) since
log r=(40/59)log Y+O_w(1). The old normalized gap D/m is ≫_w 1/Y.
In reciprocal coordinates a representation would have to fill at
least that gap using the new weight (the reciprocal divisors of m
greater than one in denominator already give all the old choices).
Thus if w is weird then among prime multipliers through Y, at
least one preserves weirdness and at most ω(m) do. In particular
adding any prime strictly between r and Y destroys weirdness,
whereas adding r again preserves it. The construction specializes
the [prime tuning argument](abundantpatterns.md) but uses the fixed
base's exact undershoot and an interval already present **before**
the last multiplication. It does not construct an odd weird base.

## Consequence for density

Let L(P) be the natural density among all integers n for which the
full part through P is odd weird and the full part through 2P is
pseudoperfect. These finite-prime events have densities by CRT and
valuation truncation. If an odd weird number exists, then for all
sufficiently large P

    L(P) ≥ P^(−1) exp(−O_w((log log P)²)).

Indeed take Y=2P and specify the entire Y-smooth part to be mp
for a constructed m and P<p≤2P prime. These events are disjoint
since p is recoverable as the largest prime. Their densities are
∏_{q≤Y}(1−1/q)/(mp), with q prime. Apply Mertens and the prime
number theorem, using ∑_{P<p≤2P}1/p ≫ 1/log P. For a *prescribed*
large prime p the analogous loss from p−1 to p is at least
p^(−2) exp(−O_w((log log p)²)) by taking Y=p.

In particular, an upper bound L(P)≤P^(−1−ε) on any unbounded
sequence for one ε>0 would prove nonexistence. This is a one-way
transition probability, not the signed change in the density of
weird smooth parts. The available [upper estimate](cutoffrate.md)
is only O(1/log P). The argument does not close that gap.

## Preparing a fixed product

Write I=σ/id, y=log Y, λ=59/40, c=g/(8(S+g)).
Choose a sufficiently large constant z depending on w. Starting at
B=z^(1/t), take consecutive primes into a until the next prime q
would make log I(a) reach or exceed log t−z^(−2). Then q∼z by
the prime number theorem with classical remainder: the product of
1+1/p from B through v z for any fixed v>0 is
t + log(v)/log B, up to o(1/log B). Take B larger than all primes of w. Put

    d₀=log(t/I(a)),    u₀=log(1/(exp(d₀)−1)).

Then z^(−2)<d₀≤z^(−2)+log(1+1/q), so q−O(1)≤exp(u₀)≤z².

The full prime band [B,2B) in a has product M and ≫ B/log B primes.
By the [local band proof](../rough_pair_digits.md) the subset sums
of its proper divisors cover [R,T(M)−R], with T(v)=σ(v)−v,
R≤B^6 and maximum gap G≤4B² (or use the dyadic band starting
at the first power of two ≥B, replacing B in these two bounds by
2B). Here log M≫B and T(M)≫M/log B. The local proof needs only
the band prime count. We fix z, hence R and G, before sending Y
to infinity.

## Prime choices

Use scales u₀,u₁,...,u_J,u_{J+1}=y. For i≥2 require

    u_{i+1}=λ u_i−(λ−1)C

with C a sufficiently large constant depending on c. Starting from
y work backwards until u₂ first falls below 1.35λ u₀. It then
exceeds 1.35u₀. Put u₁=√(u₀u₂). The first two ratios are at most
√(1.35λ)<λ. Choose z large relative to C, so all ratios exceed
1.1 and every step has u_{i+1}≤λu_i−(λ−1)C. Geometric summation gives

    J=log y/log λ+O_w(1),
    A=∑_{i=0}^J u_i=y/(λ−1)+O_w(log y).

At each i=0,...,J choose a prime r_i decreasing the current
positive log deficit d by log(1+1/r_i) to a value in

    [exp(−u_{i+1}),2 exp(−u_{i+1})]   for i<J,
    [c/Y,2c/Y]                        for i=J.

At x=1/(exp(d)−1) the new deficit would be zero. Here x is between
constant multiples of exp(u_i). By the derivative 1/(r(r+1)) of
the new deficit, the allowed interval has length ≫_w exp(2u_i−u_{i+1})
and lies above x by distances of that order. Thus r₀>q, and all
prime choices are strictly increasing, since successive log scales
differ by at least 0.1u_i. Length is at least a large constant times
x^0.525 by the choice of C, since 2−λ=0.525.

Use [Alweiss and Luo](https://arxiv.org/abs/1707.05437) at δ=0.525:
each interval [v−v^0.525,v] for large v contains ≫v^0.525/(log v)^k
primes for an absolute k, by their count of consecutive pairs.
Packing disjoint such intervals with v comparable to x gives at least
exp(2u_i−u_{i+1}−O_w(log u_i)) choices per step. Their logs are
u_i+O(1). Thus h=a∏r_i gives log h=A+O_w(log y) and the log number
of distinct h is at least A−y−O_w((log y)²), by telescoping and
unique factorization. Finally log(r_J)=y/λ+O_w(1). This proves the size and count claims.

## Representations before the last multiplication

For m=wh the lower divisors (those not divisible by h) weigh
S T(h). Any subset of the upper proper ones summing to at most m
leaves a gap at least gh, and that gap is attainable. Hence

    D=gh−S T(h)=(S+g)h(1−exp(−d_final))

is exactly g(m), with gh/(16Y)≤D≤gh/(4Y). In particular D tends
to infinity and I(h)→t.

The proper divisors of h cover [R,T(h)−R] in subset sums. To see
this, start with the proper M digits and scale them by all divisors
of h/M. Each new prime r translates the current central interval
by r times the old sums. They join if rG is at most the old interval
length. The maximum gap stays ≤G since the low fringe persists and
reflects at the top. The condition holds for the remaining primes
of a by log M≫B. Before r_i the log length is at least
log T(M)+∑_{j<i}log r_j−O(1). This exceeds log G+log r_i since
u_i≤u₀+0.475∑_{j<i}u_j, u₀=O(log z), and each log r_j=u_j+O(1).
The omitted proper digits are M times proper divisors of h/M;
each is ≤h/B, smaller than the available length ≫h/log B.
Insert them individually. Next lift through the full powers in w. For q^a, take the sums
before this lift and use independent copies at scales q^j through
j=a. At j≥1 the preceding central length is at least q^(j−1)
times the original length, so it absorbs the scaled gaps q^j G
since q is fixed. The fringe argument again preserves the gap.
Coprimality keeps the digits distinct. This covers [R,S T(h)−R].

For 2≤b≤Y, Db lies in this interval since S T(h)=gh−D.
Take a divisor sum of m equal to Db there, and append b times
a closest proper undershoot of m. The families are disjoint when
b does not divide m, since no divisor of m is then divisible by b.
They are proper in mb and give mb exactly.

Finally for p in the stated prime range, deleting p fails by the
positive D. Deleting any prime r of h leaves a multiplier of w with
index I(h)(1+1/p)/(1+1/r)<t, too little to supply the gap gh
with h replaced by that multiplier. For any proper divisor v of w,
scaling gives g(v)/v≥g/w and I(v)<I(w), so 1+g(v)/σ(v)>t.
Eventually I(hp) is below every such threshold. This excludes
all single prime deletions and therefore all proper divisors.

[Finite checks](uniformflip.py) · [Output](uniformflip.log).
The examples test interval membership and deletion inequalities,
including an even weird base. They do not verify the analytic inputs
or establish a starting Y. Ordinary argument for review outside Lean.
