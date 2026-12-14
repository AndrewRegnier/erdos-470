# A uniform exponent budget for the moving affine equation

For any hypothetical missing actual excess in the [remaining four-tail family](four_tail_cases.md), the tail exponents belong to a **fixed finite set**, even as the core, center and last prime vary. This size-independent observation makes fixed-profile obstructions applicable to a moving shift. It gives neither a numerical cutoff on the core nor a disproof for profiles still open.

It suffices to consider the remaining large-core case $m\ge10^8$. The four primes are in $[P,2m^2]$, the first three are at most $5P/4$, and $m\le P+40$. The actual excess is $e=m+x$ with $x=P+O(20)$, hence $0<e<3P$. The polynomial bound on the last prime is essential and comes from the [deficient-triple estimate](far_four.md).

For any subset of the tail exponents already fixed at their actual values, use exact indices there and replace the others by $p/(p-1)$. Let $U/D$ be this upper index **without cancellation**, so $D$ is the product of the frozen prime powers and the remaining factors $p-1$. Let $I=\sigma(k)/k$ be the actual tail index. The integer
\[
 Z=\sigma(m)U-2mD=D\big(e/k+\sigma(m)(U/D-I)\big)
\]
is positive. If a free coordinate remains, write $v$ for the smallest actual free prime power $p^a$. The actual factor divided by its saturated upper factor is exactly $1-p^{-(a+1)}$. Hence $0\le U/D-I\le (U/D)\sum_{\rm free}p^{-(a+1)}\le 8/(Pv)$, using $U/D<2$. Also $k\ge vP^3$, and $\sigma(m)<2(P+40)$. Consequently $1\le Z<18D/v$, i.e. $v<18D$. Freeze this coordinate. The new denominator is $D'=Dv/(p-1)<19D^2/P$.

Initially $D<(5P/4)^2 P(2(P+40)^2)<4P^5$. By induction after $i$ coordinates have been frozen,
\[
 D<\frac P{19}(76P^4)^{2^i}.
\]
Thus the $(i+1)$st frozen power satisfies $v<P(76P^4)^{2^i}$ for $0\le i\le3$. In particular the fourth exponent is less than $33+8\log(76)/\log(P)<35$ for $P\ge10^8-40$, and every tail exponent is at most 34. Along an unbounded sequence, the four exponents in order of their **prime powers** are eventually at most $5,9,17,33$ respectively. If the powers are equally ordered either choice works. At the exceptional last prime $q=m+x-17$, the initial bound improves to $D=O(P^4)$, giving eventual bounds $4,7,13,25$.

The conclusion also explains the role of exact excess in this argument. Saturation approximates the actual index while leaving a rational value whose denominator is controlled explicitly. The strictly positive excess forces the cleared rational numerator to be an integer at least one. Once an exponent exceeds the current budget, even that single unit is too large.
