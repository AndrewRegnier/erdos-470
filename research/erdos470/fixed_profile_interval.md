# Deciding pseudoperfectness in a fixed cofactor with two free prime powers

Let $m\ge1$ and let $P$ be a finite set of at least two primes coprime to $m$. Write $K=\prod_{p\in P}p$, $N_A=mK^A$, and $J=I(m)\prod_{p\in P}p/(p-1)$ where $I(m)=\sigma(m)/m$. The following finite test decides whether some $N_A$ is pseudoperfect. Equivalently it decides whether any assignment of exponents on the free primes is pseudoperfect, since any finite assignment divides some $N_A$.

For each ordered pair of distinct free primes $p_i,p_j$, choose two distinct ratios $p_i^u/p_j^v$ in $(1/2,1)$ as in the [fixed-support interval proof](saturated_power_crossing.md). Let $U,V$ bound the exponents $u,v$. Put $H=mK^{\max(U,V)}$. Form the finite set $D$ of integers $1<d\le H$ dividing some $N_A$, and calculate
\[
 L=J-1-\sum_{d\in D}1/d.
\]
The answer is affirmative exactly when there is a subset of $D$ with reciprocal sum $s$ satisfying **$0\le1-s<L$**. All inputs to this test are computed by finite integer and rational arithmetic. No estimate of the least successful exponent is required.

**The middle range.** Whenever both $t$ and $N_A/t$ exceed $H$, some coordinate of $t\mid N_A$ has exponent at least $V$ and some coordinate has spare capacity at least $U$. They can be chosen distinct for $A\ge U+V$: otherwise both eligible sets would be the same singleton, and a different coordinate would have exponent less than $V$ and spare capacity less than $U$. The two ratios for the chosen ordered pair turn $t$ into two distinct divisors strictly between $t/2$ and $t$, of total greater than $t$.

Apply the [Birch seed construction](saturated_power_crossing.md) with a fixed $T>H$ and width greater than $2T$. For all sufficiently large $A$ every seed term is below $N_A/H$. Append the remaining divisors $t<N_A/H$ in increasing order. Up to $2T$ the seed width suffices. After that the two predecessors exceed $T$, were appended after the seed, and already provide the necessary width. The subset sums from these weights contain $[C,B_A-C]$, where $B_A$ is their total and $C$ is independent of $A$. After dividing the proper weights by $N_A$, the omitted weights are exactly the reciprocals of the coarse denominators in $D$. Thus $B_A/N_A$ increases to $L$ and remains strictly less than $L$ at finite $A$, by the geometric series for divisor sums.

If $0<1-s<L$, then $N_A(1-s)$ is integral for sufficiently large $A$ and belongs to $[C,B_A-C]$ because both endpoint margins grow without bound. If $s=1$ the coarse terms suffice. Conversely every successful finite representation gives a coarse subset with deficit at most $B_A/N_A<L$ after scaling to a sufficiently large exponent. This proves the test, including the open upper endpoint.

**A shorter test when tails overlap.** Start with the attainable limiting target interval $[0,L)$ supplied by the criterion (targets here are rational with denominator dividing some $N_A$). Reinsert the coarse weights in decreasing order of denominator. Whenever $1/d$ is at most the total subsequent reciprocal mass, the two half-open intervals overlap or touch. In particular if
\[
  \sum_{e>d,\ e\mid mK^\infty}1/e\ \ge 1/d
\]
for every coarse $d>1$, every such target below $J-1$ can be represented on some finite $N_A$. Here divisibility by $mK^\infty$ means divisibility by some $mK^A$. Each fixed coarse sum is finite, and a target strictly within one of its intervals invokes exactly the finite test just proved.

Abundance alone leaves an actual obstruction at general fixed cores. For $m=70$ and $P=\{1009,1013\}$, the closest normalized undershoot is $1/70$. All new reciprocal rows together contribute only $I(70)(1009\cdot1013/(1008\cdot1012)-1)=2021/495880<1/70$. Thus all $N_A$ are weird. This example uses an even core. At odd cores the overlap condition leads to a [simultaneous crossing at 3, 5 and 7](small_prime_profile_crossing.md).
