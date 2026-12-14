# Run 215 — A covered proper prefix with no bound on the largest prime

Write I(v)=σ(v)/v, D(v)=2v−σ(v), R(v)=σ(v)−v. A prefix takes
all powers of all prime factors through a cutoff. Let N be primitive
abundant with least prime P tending to infinity. Neither the rank,
the exponents nor the greatest prime Q have an upper restriction.

**There is a proper prefix V>1 with**

    0 < 2−I(V) ≪ √(log P/P),
    [B,R(V)−B] covered by sums of distinct proper divisors of V,
    B = V^o(1).

In fact if q is its largest prime, B≪q^(5/2) and deleting any
one full prime power leaves a cofactor greater than every fixed
power of q, uniformly as P grows. This is a written asymptotic
result. The existence of a window on a prefix does not imply it
survives arbitrary extensions.

## One step on a current number v

Let q be its largest prime. Set H=max(P,(log q)^6). Test dyads
[X,2X) starting at H and doubling while X≤q. Call the dyad rich
if at least n≥K√(X log X) distinct primes of v lie in it, for
a sufficiently large absolute K. For large P we have H≤q.

**No rich dyad.** Keep only the prime powers below H. The loss
in log I is at most

    ∑_{X=H,2H,…} O(√(log X/X)) ≪ √(log H/H)

by geometric summation and the bound −log(1−1/p)≤2/p. If the
new prefix is nonempty its largest prime q′ is below H and hence
below √q, since this requires H>P.

**Rich dyad.** Choose any such X. If there is a divisor u of v
with 1<u<X satisfying

    u ∑_{d|v, d>u} 1/d < 3,

keep exactly the prime powers with base ≤u. Every discarded divisor
exceeds u, so the loss in I, hence also in log I, is at most 3/u.
The sum includes all n block primes, so u<6X/n≪√(X/log X)<√q.
This step is nonempty and the new largest prime q′≤u.

**Otherwise stop.** We prove the proper window at v. Reserve one
block prime b. Apply [Bringmann–Wellnitz Theorem 4.2](https://arxiv.org/html/2010.09096#S4.Thmtheorem2)
to the other n−1 primes A. In the notation of the [audit](audit214.md),
multiplicity is 1, max A≤2X, and n²≥K²X log X pays the density
constant for sufficiently large K. Each d>1 divides at most one
prime, and the almost-divisor threshold is O(X/n)=o(n). Thus
A has a central window of radius L≪X²/n and width ≫nX, since
L/(nX)≪X/n²=o(1). This width exceeds b. Including its scaled copy
bA gives radius B=(b+1)L≪X³/n and width ≫nX² by overlapping
translates. These are distinct proper digits. The width exceeds
both 4X² and 2B.

Append the remaining proper digits in increasing order. For
z≥4X², put u=v/z. If u<X, the stopping test ensures that the
earlier digits have total ≥3z by divisor complementation. If u≥X,
at least r≥n/2 prime factors in the block are all present in z
or all absent from z. Use the following exchanges.

* For absent primes choose d|z by multiplying factors until
  4X²≤d<4X²q. For j=⌊log d/log(2X)⌋ replace d with any product
  of j distinct absent primes. Each image is strictly smaller.
* For present primes take t|u by multiplying factors until X≤t<Xq.
  With j=⌊log t/log X⌋+1 replace any j distinct present primes
  by t. The images are earlier divisors since tz divides v.

In either case the images are distinct and their total divided by z
is at least (r/(2j))^j/(2X), by binom(r,j)≥(r/j)^j.
Here 2≤j≤2+log q/log X≤r/8 since log q≤X^(1/6).
As x log(r/(2x)) is increasing up to r/8, the lower bound is
at least (r/4)²/(2X)≫log X. Thus at z≥max(4X²,2B)
the already inserted mass pays z+2B−1. Smaller digits fit by
the initial width. This proves the window. Finally each full
prime deletion leaves at least X^(n−1), whose logarithm divided
by log q tends uniformly to infinity. This proves the size claims.

## Termination and total cost

Start with v=N/Q^a where Q^a exactly divides N. Primitivity
gives I(v)<2 and saturation gives I(v)>2(1−1/Q). All later
numbers are deficient prefixes. At a nonempty move, the loss
in log I is O(√(log q′/q′)) by either bound above. Each move
has q′≤√q. Reading backwards from the last nonempty prefix,
the bounds therefore sum to O(√(log P/P)), since the ratio
of √(log(x²)/x²) to √(log x/x) is √(2/x).
Even a putative final move to 1 would cost only an additional
O(√(log P/P)), contradicting the initial log index near log 2.
Strict descent now proves termination and the theorem.

More generally start at any prefix M of index 2−o(1), in particular
the near-perfect M below log Q in [Run 214](run214.md). The same
argument gives 2−I(V)≤2−I(M)+O(√(log P/P)), and in this case
B≪(log Q)^(5/2). No uniform statement for fixed small P is implied.

## What remains after the descent

Starting from V, append the remaining fresh prime powers p^a in
order, keeping B fixed, while

    pB+2B−1 ≤ R(m)

at the current prefix m. By [Sparse210.restart](Sparse210.lean)
this gives a window at the enlarged prefix. The spacing is at most
B by the endpoints, pR(m)≥m since I(m)→2, and repetitions of p
can only increase the insertion budget. At every proper intermediate
prefix m, I(V)≤I(m)<2. At completion E≥B suffices.

Thus if N is weird with E≥B, there is a failed step with

    p > (R(m)−2B+1)/B = m^(1−o(1)),
    E > R(m)−B = (1−o(1))m.

The second inequality uses the proper m-window itself. With k
remaining distinct primes we also have D(m)<2mk/p=O(kB) from
Euler saturation. In particular a tail of bounded rank forces a
deficiency smaller than every fixed power of m.

**A single remaining prime is excluded unless D(m)=1.**
Indeed if N=mp^a is abundant, pD(m)<2m. At a failed step
D(m)=O(B), so p≥D(m)+2B and 3(D(m)+2B)≤m for large P.
[Last215.last](Last215.lean) applies for D(m)≥2 at every exponent.
To see the mechanism write R=m−D. Primitive deletion gives
E+p≤σ(m). The unscaled window and its translate by m cover the
target unless R−B<E<m+B. In this middle case adding p works
when p+2B≤R+1, since p≥D+2B. Otherwise 3p>2m, whence D=2
by saturation. Then p<m and mp is already nondeficient, forcing
a=1 by primitivity. Its excess 2m−2−2p is too small for the
middle case. When D=1 a higher exponent is likewise impossible
since p<2m forces mp nondeficient. A linear tail with D=1
would require an odd almost-perfect base, necessarily square.

For descent from the near-perfect prefix below log Q, E<B forces
E<Q. Every deletion except Q then has cofactor at least Q times
a quantity growing faster than B, by the block size at V. Thus
[Rigid213](Rigid213.lean) applies at those primes. At Q write
N=CQ^a. If a≥2 the identity

    (2C−QD(C)) σ(Q^(a−1)) = E+D(C)

gives 0<2C−QD(C)<D(C) since E<Q and D(C)≥1. If a=1 and
E<D(C) the linear floor also follows. The possible remaining
exception is the linear deletion with D(C)≤E<B. In particular
this argument does not automatically give the stronger Q^63
cofactor tests from Run 214.

## Why blind window propagation cannot finish the argument

For large prime P take V₀ the product of the primes from P through
P²/2. The prime number theorem with its classical error gives
I(V₀)=2−(log 2)/log P+o(1/log P). It has a proper window by
[the first block](lit214.md), using X=P and the optional prime
mass test. Append consecutive primes above Y=exp(P³) until first
abundance. This happens below Y² by Mertens. No prefix is perfect
since its largest prime cannot divide any earlier prime plus one,
and deleting the largest factor maximizes the proper index.
The prefix below log Q is exactly V₀ and 2−I(V₀)=O(1/log log Q).
Nevertheless every integer strictly between σ(V₀) and Y is missing,
since log σ(V₀)=O(P²). The old radius therefore cannot propagate
across even this one jump. This is a statement about holes, not
the actual excess. Several remaining primes after a failed step,
or the small fringe itself, still require new arguments.
