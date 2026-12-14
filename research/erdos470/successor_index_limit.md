# What would remove the bound on exponent-one factors?

Suppose that $n_i$ is an unbounded sequence of odd primitive abundant integers, with at most $s$ distinct primes in $\sigma(n_i)$ for fixed $s$. Then some finite set of primes $S_0$, and some **infinite** set $A$ of distinct odd primes with $p+1$ supported on $S_0$ for all $p\in A$, satisfy
\[
                         \prod_{p\in A}(1+1/p)\in\mathbf Q.
\]
The product converges. This is a necessary condition. No such set of actual successor primes has been found here, and irrationality for arbitrary subsets is an open step in this approach. This condition concerns the primitive root, where strict deficiency of every proper divisor is available. [Uniform small-base and tail estimates](uniform_smooth_sigma.md)

Indeed, deleting a prime from a largest full prime power gives $I(n_i)\to2$ after taking $n_i\to\infty$. Pass to a subsequence with a fixed number of divisor-sum primes, and each prime in the increasing list either fixed or tending to infinity. The fixed entries form $S_0$. Assign each full prime power of $n_i$ to the largest prime in its own divisor sum.

At a growing entry $R$, the assigned bases $p\le(\log R)^2$ number at most $s$ for all sufficiently large $i$, by the two Matveev estimates including composite geometric lengths. The assigned bases above that threshold cost $1+o(1)$ in total index by the uniform reciprocal bound. There are at most $s$ growing entries. For every one of the at most $s^2$ retained coordinates, pass again to a subsequence with a limiting index $1$, an exact rational prime-power index, or $p/(p-1)$ at a fixed prime whose exponent grows.

The remaining coordinates have their full divisor sums supported on the fixed set $S_0$. Their higher-power part ranges over an effectively finite set and may be fixed on a subsequence. At the exponent-one coordinates, take a diagonal subsequence on which membership of each individual prime stabilizes. The index product tends to the product over that limiting set $A$. For example the sum of reciprocals of all $S_0$-smooth successors is finite by multiplying geometric series; for $p\ge3$, $1/p\le2/(p+1)$. This gives uniform tail control across the subsequence. All other limiting factors were rational, so the product over $A$ is rational.

If $A$ were finite, the entire limit would be an index of an exact finite core times a finite product of saturated factors at distinct primes disjoint from that core. The largest saturated odd prime could not cancel against the exact core denominator, any saturated denominator, or the numerator of the target 2. With none saturated, the exact core would be perfect and would divide all sufficiently late $n_i$. This contradicts primitivity. Thus $A$ is infinite.

There is also a test for overly sparse sequences. Write $p_1<p_2<\cdots$ for $A$ and $D_k=\prod_{i\le k}(p_i+1)$. The reciprocal of the partial product has denominator dividing $D_k$. If the full reciprocal is rational with denominator $d$, its strict distance from that partial reciprocal is at least $1/(dD_k)$. It is at most $\sum_{i>k}1/(p_i+1)$ by the finite product inequality and passage to the limit. For $t=|S_0|$, counting smooth successors in dyadic intervals gives the upper bound $O_{S_0}((1+\log p_{k+1})^t/p_{k+1})$. Thus a sequence for which $p_{k+1}/(D_k(1+\log p_{k+1})^t)$ is unbounded cannot supply the required rational product. For $S_0=\{2\}$ the geometric tail gives the sharper condition $a_{k+1}\le\sum_{i\le k}a_i+O_d(1)$ on the Mersenne successor exponents $p_i+1=2^{a_i}$.

Even excluding every such rational product would yield finiteness of primitive candidates rank by rank. A uniform exclusion or a witness would still be needed for the exact Erdős target.
