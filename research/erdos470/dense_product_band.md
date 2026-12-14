# A dense subset-sum theorem at the actual excess

For a fixed weird base $w$, every weird $wk$ with all primes of $k$ above $B>P^+(w)$ satisfies
\[
 I(wk)\le F(w)+O_w(B^{-1/2}).
\]
The proof uses a theorem of Szemerédi and Vu about distinct subset sums. A separate proof below gives an explicit band count with a logarithmic loss using the constants of Bringmann and Wellnitz.

## A square-root count from long progressions

Szemerédi and Vu's Lemma 9.3 states that there is an absolute $C$ such that the subset sums of any set of at least $C\sqrt L$ distinct integers in $[1,L]$ contain an arithmetic progression of length $L$. We only use a progression with $L$ terms. [Lemma 9.3](https://arxiv.org/html/math/0507539)

Let $d>K\sqrt P$ distinct primes in $[P,2P)$ divide the number, with a sufficiently large absolute $K$. Split off two groups of $a=\lfloor d/4\rfloor$ primes each, leaving at least half for the replacement proof. Form the two lists $X,Y$ of products of two different primes within the respective groups. Each has $N=\binom a2$ distinct elements bounded by $U=4P^2$. All are proper divisors of the product $M$ of the full band prime powers. Take $L=4U$. For large $P$, $N\ge C\sqrt L$, so the subset sums of $X$ contain $A,A+q,\dots,A+(L-1)q$ with $q\ge1$. Since this fits within the total of $X$, $q\le UN/(L-1)\le N/3$.

At least $q-1$ elements of $Y$ are units modulo $q$. Indeed $q\le N/3<P^2$, so at most one prime of the second group divides $q$, spoiling at most $a-1$ of its products. Take any $q-1$ of these units. Their subset sums meet every residue modulo $q$: adjoining a unit grows a nonempty residue set by at least one until it fills the cyclic group. This includes the empty list for $q=1$. If $E$ is the sum of the selected units, then $E\le U(q-1)$. Choosing a residue subset and filling with the progression gives *every* integer from $A+E$ to $A+(L-1)q$. Its width exceeds $U$ even for $q=1$.

This interval may sit off center. The full weight of its seed (all of $X$ and the selected members of $Y$) is at most $2UN=O(P^4)$. Attaching an optional weight at most the current width plus one preserves the lower endpoint and increases the upper endpoint and total by that weight. The earlier-divisor replacement argument applies to all remaining weights above $U$ because $d^2>K^2P$ and at least half the primes were reserved. Its smaller replacement divisors use a reserved prime and hence are outside the seed. The complete band therefore has a central interval of radius at most $2UN$, since both endpoint losses are bounded by the original total of the seed. The proper-divisor total exceeds twice this radius for large $P$. The maximum gap remains at most $4P^2$ by the earlier-divisor comparison on the full list. [Replacement and lifting argument](rough_pair_digits.md)

Now sum the band decrements for bands with $d>K\sqrt P$. Their radius costs at most $O(P^4)/P^{K\sqrt P}$ per band. The log-index loss from each omitted band is at most $2K/\sqrt P$. Both dyadic sums converge and the latter is $O(B^{-1/2})$. This proves the displayed estimate with all the quantifiers of the [uniform threshold proof](uniform_rough_threshold.md). The numerical value of the absolute constant from Lemma 9.3 has not been extracted here.

## An alternative with specified density constants

The uniform rough-multiplier estimate improves to
\[
 I(wk)\le F(w)+O_w\bigl(B^{-1/2}\log\log B\bigr)
\]
when $w$ is weird, every prime of $k$ exceeds $B>P^+(w)$, and $wk$ is weird. Use the band summation and finite undershoot lemma in the [uniform threshold proof](uniform_rough_threshold.md). This note proves the replacement band criterion. It also yields the same finite detection conclusion at every fixed tolerance.

Theorem 4.2 of Bringmann and Wellnitz says the following for a finite set of $N$ distinct positive integers with largest element $U$ and total $V$. There are explicit absolute constants $C_i$ such that, if $N^2\ge C_1U\log(2N)$ and for every integer $b>1$ more than $C_2 V/N^2$ elements are not divisible by $b$, then every integer of $[\lambda,V-\lambda]$ is a subset sum, with $\lambda=C_3UV/N^2$. These are the paper's constants for maximum multiplicity one. [Theorem 4.2 and definitions 3.1–3.2](https://arxiv.org/html/2010.09096#S4.Thmtheorem2)

Let $P$ be a sufficiently large power of two, $j=\lceil\log\log P\rceil$, and let $d>100j\sqrt P$ distinct primes divide the number in $[P,2P)$. As before $M$ is the product of their full prime powers. Reserve at least half the primes as a buffer and choose $j$ disjoint groups of $t=\lfloor d/(2j)\rfloor$ primes each from the rest. Let $X$ consist of the $N=t^j$ products formed by choosing one prime per group. Unique factorization makes these distinct proper divisors. We have $U\le(2P)^j$ and
\[
 N^2/U\ge (t^2/(2P))^j\ge 1000^j
\]
for sufficiently large $P$. Since $\log(2N)\le\log 2+j\log(2P)$, this dominates $C_1\log(2N)$ for all sufficiently large $P$. For any $b>1$, fix a prime dividing $b$. At most $N/t$ products contain it. Thus at least $N(1-1/t)$ products avoid $b$, exceeding $C_2V/N^2$ since $V\le NU$ and $N^2/U\to\infty$. The theorem supplies an integer radius $R=\lceil\lambda\rceil$ with $R/V\to0$ and $V-2R>4P^2$. In particular this conclusion specifies the interval's endpoints as well as its common difference one. An upper bound for $R$ is $V\le(2P)^{2j}$.

Append all remaining proper divisors of $M$ in increasing order. The two-prime replacement proof applies since the buffer contains at least $d/2$ primes and $\binom{\lfloor d/4\rfloor-3}{2}>8P$. For a divisor above $4P^2$ the replacements are distinct smaller divisors containing buffer primes, hence outside $X$. Divisors at most $4P^2$ fit the initial width. The maximum-gap estimate for the full sumset applies independently of the chosen seed. Thus the band attains $[R,\sigma(M)-M-R]$ and the maximum gap is at most $4P^2$. Since $M\ge P^d$, the sum over retained dyadic bands of $R/M$ above $B$ is $O(B^{-2})$. The same lifting and undershoot decrement apply. [Replacement and lifting proofs](rough_pair_digits.md) · [Audited finite implication](BandDecrement.lean)

In a discarded band $d\le 100\lceil\log\log P\rceil\sqrt P$, its entire log index costs at most $2d/P$. Summing $P=2^iP_0$ costs $O(\log\log P_0/\sqrt{P_0})$, since $\lceil\log\log(2^iP_0)\rceil\le 2+\log\log P_0+i$ and both geometric sums converge. This gives the claimed bound. The elementary seven-degree proof remains independent of the cited structural theorem.

For $v$ supported below the band, its scaled deficiency or undershoot must reach the actual lifted interval before this gives a representation. In particular at a least odd weird number whose last block is such a band and whose complementary part is deficient, abundance forces the absolute excess into the low fringe: if it is at least $R$, the complementary target is inside the interval (the other endpoint exceeds the excess by at least $M$). The case of excess below $R$, including excess two, remains open.
