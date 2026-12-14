# At least three odd factors in the reduced numerator of a squarefree candidate

If an odd squarefree number $n$ is weird, the odd part of $\sigma(n)/\gcd(n,\sigma(n))$ has at least three prime factors, counted with multiplicity. This is a computational exclusion with a symbolic prepass and an exact subset-sum verification.

Run the following from the repository root with Python assertions enabled. The prepass uses the standard library. The final verifier uses `python-flint` for proved primality and exact factorization. The reported final run used version 0.9.0.

```sh
python3 research/erdos470/two_odd_factors_prepass.py --jobs 4
python3 research/erdos470/two_odd_factors.py
```

The prepass is the longer calculation. Its 555 seed searches can also be divided into contiguous slices using `--offset` and `--limit`, where the limit is an exclusive seed index. Each seed prints its index and bounds upon completion. The completed calculation used indexes 0 through 7 in one run and 8 through 554 in another, and their union was checked for missing or duplicate indexes.

## Prime jumps while defects remain

For an increasing prime prefix $m$, write $s=\sigma(m)$, $g=\gcd(m,s)$, $k=m/g$, and $h=\operatorname{oddpart}(s/g)$. When appending $p$, the value of $h$ is multiplied by $v/\gcd(v,k)$, where $v=\operatorname{oddpart}(p+1)$. Every earlier prime $q$ satisfies $q+1<p$, so $p$ does not divide $s$. The odd factors of $p+1$ can cancel only against factors of $k$. Thus every prefix has at most as many odd reduced numerator factors as the original integer.

Assign the earliest occurrence of each odd prime in the divisor sum to its vertex if it belongs to the support. At most two odd factor occurrences are unassigned. These assignments form a decreasing forest. A leaf is a Mersenne prime unless its successor uses an unassigned occurrence, in which case the leaf is exceptional. The roots at a prefix are the primes dividing $k$. When $h$ already has $j$ prime factors counted with multiplicity, the remaining budget is $R=2-j$. [Forest argument](dyadic_forest.md)

Suppose the prefix has positive deficiency $D=2m-s$, there are $r$ roots, and the next prime is $p$. The full suffix decomposes into at most $r$ paths entering from distinct old roots, paths starting at new Mersenne leaves, and at most $R$ paths starting at exceptional leaves. For a path starting at $q\ge p$, the inverse abundancy factor is at least $1-2/(q+1)$. For $p\ge5$, the Mersenne exponents in the tail are odd. Their reciprocal loss sums to at most $8/(3(p+1))$ by a geometric series. Consequently an abundant completion requires

\[
(p+1)D < (4r+16/3+4R)m.
\]

At the empty prefix this also holds when the next prime is 3, since $D=m=1$, $r=0$, and $R=2$. The integer endpoint in the prepass allows equality, which only enlarges the search. The final verifier uses the strict endpoint.

## Bounding both odd factors

Before the first unassigned occurrence, each next prime that preserves $h=1$ has the form $2^a d-1$, where $a\ge1$ and $d$ is the product of some roots. The prepass follows every deficient prefix of this form under the jump bound with $R=2$. It visits 593 prefixes, including 33 nondeficient ones. There are 555 deficient seeds with a next-prime range. The largest first-carrier endpoint is 652,900,296,865. This gives $h<2^{40}$ if both unassigned occurrences arise together.

If just one new factor $\ell$ appears at the first transition, the carrier $p$ has $p+1=2^a d\ell$. Fix the seed, $a$, and the subset product $d$. Write $\ell=2u+1$ and keep an interval of integers $u$ allowed by the jump bound and by increasing order. There is then one root depending on $u$. Before the second unassigned occurrence, an ordinary extension either uses constant roots only or consumes the sole variable root and replaces it with the new prime. In the latter case the new prime is a positive multiple of the old variable root minus one. It follows that all primes in each family are fixed or affine increasing functions of $u$.

On such an interval the abundancy index is nonincreasing. Exact binary searches trim to the deficient values and bound the next prime at the left endpoint. For each candidate ordinary extension, increasing order is an affine inequality. The jump inequality also holds on an initial part of the interval because both the candidate prime and $D/m$ are nondecreasing there. These tests preserve all possible continuations. Singleton intervals use the corresponding integer search. Trial divisors, a residue wheel, and strong Miller–Rabin witnesses discard only inputs that are composite. A retained pseudoprime can increase the upper bound without compromising coverage.

At each state with a possible second carrier, its endpoint $P$ bounds the second new odd factor by $P+1$. The product of this endpoint plus one with the largest current $\ell$ bounds the new $h$. The prepass establishes $h<2^{113}$ through the first nondeficient prefix. It processes 43,583,033 symbolic states and 211,294 fixed continuation states. The largest second-carrier endpoint is 778,692,401,723,780,602,926,007.

## Interval certificates at the 113-bit bound

Let $F=113$, or use the actual bit length of $h$ once both odd factors have appeared. Write $s=g h2^B$ and $c=k-h2^{B-1}>0$, so $D=2gc$. Each ordinary root leaf $2^b-1$ divides $h2^{B-1}+c$. The Mersenne congruence bound gives $b\le F+\operatorname{bit\_length}(c)$. [MersenneBound.lean](MersenneBound.lean)

Let $T_F$ count the Mersenne prime exponents up to $F+1$, computed by Lucas–Lehmer. There are at most $T_F+\operatorname{bit\_length}(c)-1\le T_F+c-1$ ordinary root leaves. Nonleaf roots use distinct children among the primes of $g$. At most $j$ exceptional leaves are already present, and $j+R=2$. Thus $r+R\le\omega(g)+T_F+c+1$. The jump bound gives

\[
\frac pm < \frac{2\omega(g)+2T_F+7}{g}.
\]

This right-hand side is nonincreasing under extensions with $F$ fixed. Every new prime factor of $g$ increases the numerator by two and multiplies the denominator by at least three.

The verifier uses $S=s-m$ and a proper-divisor certificate that covers $[L,S-L]$ and every positive multiple of $\gcd(2m,s)$ below $L$. Let $A$ bound the sorted insertion deficits and $W=S-2L+1$. The sufficient tests are

\[
Wg\ge A(2\omega(g)+2T_F+7)m,\qquad m\le W+3S.
\]

With $L$ fixed, both $W/m$ and $S/m$ are nondecreasing under extension. For the next prime, these tests give $Ap\le W$ and $m\le W+pS$. Append the $p$-multiples of the old proper divisors in order, then append $m$. Each new weight is at most the preceding total minus $2L-1$, preserving the covered interval. Each new insertion deficit is nonpositive. Swapping inverted adjacent weights cannot increase the maximum insertion deficit, so the sorted list still has bound $A$. The small-sum stride divides the stride at every descendant. At the first abundant prefix $x$, the excess is therefore attained. Its distance to the top subset sum is $x$, which is at least $L$ since the seed interval is nonempty and the deficient seed has $m>S$. Taking the complement represents $x$, and scaling represents $n$. A perfect prefix is represented by all its proper divisors.

The final search visits 75,563 prefixes. It certifies 45,345 subtrees by intervals and checks 3,332 nondeficient prefixes by exact subset sums. It prunes 4,458 prefixes whose prime endpoint is at most their last prime. The largest raw endpoint is 4,190,294,471, and the largest endpoint requiring a scan over all odd integers is 182,693.
