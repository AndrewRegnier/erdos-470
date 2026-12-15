# Run 230 — Audit of the shifted Euler factors and tail spread

The cluster theorem, its failed-prefix application and the conditional
absolute bound in [Run 229](run229.md) hold as stated. This written
check takes the [Run 227 product bound](run227.md) and
[composite payment lemma](run225.md) as inputs. It uses the standing
deficiency assumption on proper full subproducts.

## Integer constraint

Write t_i=y_i−p and u=w+1. For a linear exponent the shift by one
is exact. For a higher exponent the unshifted geometric factor loses
a relative q_i^(−a_i−1)≤p^(−3). Thus each actual factor equals

    1 + 1/p + (1−t_i)/p² + O(u²/p³).

The product is 1+j/p+C/p² with error O(j³u²/p³). Indeed pairs
contribute the binomial coefficient at second order with total
error O(j²u/p³), and terms of order at least three in the factor
increments cost O((j/p)³). Multiplying by Ap gives the claimed
error m^(−2ε+o(1)) for 0<ε<1/2. Since |C|=O(j²+ju), in the branch
|e|<1/(3jmp) we obtain

    j(Dp−Aj)−DC = (Aj/p−D)C − jmp e + o(1).

Here Aj/p−D=O(m^(−1/2−ε+o(1))) by the same expansion, so the
first term is o(1). Integrality forces zero. Solving gives
∑y_i=2mj²/D−j(j−1)/2. In particular x_j=2mj/D and
x_1−1=Aj/D, verifying the comparison product exactly.

## Gain after finite-exponent corrections

All comparison points are p(1+o(1)). For f(x)=log(x/(x−1)),
f''(x)=(2x−1)/(x²(x−1)²). Take c to be half its minimum on
the joint interval. Then g=f−cx² is convex, and the sum of
g'(x_i)(y_i−x_i) is nonnegative by ordering and zero mean of
the displacements. The ordering holds even when a shift reduces
an odd-prime gap from two to one. The log gain is therefore at
least cΔ before corrections, with c=(1+o(1))/p³.

The pairwise variance bound sums 3t²−4t+1 with multiplicity
j−t and divides by j, yielding (j−1)(j−2)(3j+1)/12.
After subtracting j this is at least 5j³/128 for j≥4
(the ratio increases from j=4). Thus the uniform relative errors
in c and in the log correction leave a positive constant margin.
For three primes the smallest possible adjacent gaps are 1,2 in
either order or both at least 2. The variance excess is at least
8/3 with at most two corrections if a shift occurs, and at least
6 with at most three otherwise. For two linear factors the excess
is at least 3/2 with no correction. These estimates transfer to e
by e=2(exp(log gain)−1). No general two-prime sign is needed.

## Truncation and endpoint

Failure gives p≥m^(1−o(1)), while saturation gives
D/(2m)<∑1/q≤k/p, hence p=m^(1+o(1)). For Y=m^(2+δ),
j/p≥D/(2m)−k/Y gives j≫D/B→∞. For a proper truncation,
the retained index is below two and exceeds
2∏_{q>Y}(1−1/q)≥2−2k/Y, with products over discarded tail
primes. Thus jmp|e|=o(1), and the required positive gain is
impossible. For the full tail the product bound gives both
jmp|e|=o(1) and e=o(j³/p³). This excludes every fixed power
saving below the square-root spread in both cases.

When w=Q−p≤H the full spread implies Q=m^(1+o(1)) and
J=2B+⌈Q/w⌉=o(m). For coefficient sum s from J to 2R−J,
the Q coefficient has diameter min(s,2R−s)−2B. Scale one
fills the step w and the resulting diameter is at least
H+w(J−2B)≥Q. Left endpoints advance by p or Q. Complementing
all three coefficients gives equal losses L=B+pJ+wB.
The width R(1+p+Q)−2L exceeds both BQ and m(1+p+Q)/2
eventually. Proper m-sums have gaps at most B by the covered
interval and the two extremes. Thus remaining prime blocks fit
with unchanged losses and width increment Rq.

All primes precede p², and m∑1/q>D/2>2B. Applying Block225.pay
with W=T and all tail primes pays Bz for each composite divisor
in increasing order, since width stays at least half m times
the sum of included scales. This includes repeated prime powers.
The remaining digits mz for proper z|T are ≤N/p and fit in
width ≥N/2. The final interval is [L,N+E−L]. Since N>L,
weirdness forces E<L≪BQ+Q²/w≤m^(3/2+o(1)).
