# A deficient-perfect anchor forces at least 274 new primes

Put $b=3^2 7^2 11^2 13^2=9\,018\,009$. Any odd weird multiple of $b$ has **at least 274 distinct prime divisors outside $\{3,7,11,13\}$**. Exponents are unrestricted. The argument also allows an arbitrary initial sequence of primes satisfying the width bounds below before starting to count those 274. This is an ordinary proof with a finite arithmetic certificate. [Seed checker](deficient_perfect_anchor.py)

Write $T(m)=\sigma(m)-m$. We have $\sigma(b)=2b-819$, with $819\mid b$. The bitset recurrence over the 80 proper divisors of $b$ gives exactly the holes $2,5,6$ in the lower half of $[0,T(b)]$. Complementation reflects these three holes into the upper half. If any of the four anchor exponents is increased, $bp$ is already pseudoperfect. Its excess for $p=3,7,11,13$ is respectively $1384866,310674,126594,87906$, each in the seed's complete interval. Thus it suffices to consider $n=bu$ with $\gcd(b,u)=1$.

Maintain the following property on a prefix $m$. Its proper divisors attain every sum through $T=T(m)$ except possibly $2,5,6,T-6,T-5,T-2$. The attainable sums have maximal runs of at least two integers, with gaps of at most two missing integers. These assertions persist when some of the optional gaps are filled: the two potentially missing consecutive integers are adjacent to attained integers on opposite sides. The interval $I=[7,T-7]$ has width $W=T-13$. The stride 819 divides both $m$ and $\sigma(m)$, and every multiple of 819 through $T$ is attained. Hence any nondeficient prefix is pseudoperfect and settles every larger multiple.

For a deficient prefix and a fresh odd prime $p$ with $3p\le m+W$, the same property holds on every $mp^a$. In particular $p\le W$, since $m\le4W/3$. This last inequality holds at the seed and at later prefixes because $T(m)/m\ge T(b)/b$ and $m\ge b$. To see the lift, combine the lower digits $I$ and $m+I$ with $p$ times the preceding proper-digit set. When $3p\le W$, the translates of $I$ alone join, since consecutive attained high digits differ by at most three. The optional shift by $m$ joins as well, since the high total is at least $T$ and $p\ge3$. When $3p>W$, we have $m-p\le W$. In a run of at least two successive high digits the unshifted and shifted intervals join. For adjacent digits the four offsets, relative to the first, are $0,p,m,m+p$, with successive differences at most $W$. Here $p\le m$ follows from deficiency and the bound on $3p$. Across a gap the jump is at most $3p\le m+W$, so the consecutive run intervals join. The resulting interval is $[7,T(mp^a)-7]$ and the lower fringe persists from the unscaled layer. This inducts on the exponent while the width assumptions concern the fixed base $m$. [Related checked adjacent-pair lemma for one missing digit](AdjacentDigitLayers.lean)

Suppose the remaining tail has at most 273 distinct primes, starting at $p$, and $3p>m+W$. Put $D=2m-\sigma(m)>0$. Abundance or perfection at a finite completion requires
\[
 \frac{D}{2m}<\sum_{\ell\ \mathrm{in\ tail}}\frac1\ell\le\frac{273}{p}.
\]
Indeed the actual tail index is strictly below the saturated product and $\prod(1-1/\ell)\ge1-\sum1/\ell$. Since $p>(m+W)/3$, $m\le4W/3$, and $819\mid D$, these inequalities force $D=819$. Set $X=2m/3$. We now have $p>X-832/3$, hence $p\ge X-277$. All tail primes are coprime to six, so their element of index $i$ (starting at zero) is at least $p+3i-1$, by the spacing of the classes 1 and 5 modulo six. Consequently the reciprocal sum is at most $\sum_{i=0}^{272}1/(X+x_i)$ with $x_i=3i-278$.

This upper bound is strictly smaller than $273/X$. Use
\[
 \frac1{X+x}=\frac1X-\frac{x}{X^2}+\frac{x^2}{X^2(X+x)}.
\]
The checker verifies $\sum x_i^2<(2b/3-278)\sum x_i$ and $\sum x_i>0$. These give the strict comparison for every $m\ge b$. But $273/X=819/(2m)$, contradicting the abundance requirement. Thus every remaining small-support tail either extends the coverage or remains deficient. No universal bound on the number of tail primes follows.

## What remains at exactly 274 primes

The same inequalities give $D=819$ if 274 primes remain after a first width failure that can reach nondeficiency. Their smallest lies in the narrow range $X-277\le p<(274/273)X$, where $X=2m/3$. More generally, for $2\le k\le87$, the $k$th largest remaining prime is strictly below $kX/(k-1)$. Otherwise the $k$ large primes contribute at most $(k-1)/X$ in reciprocal sum. For the other $j=274-k$ primes, the spacing estimate with offsets $x_i=3i-278$ gives $\sum_{i<j}x_i=j(3j-559)/2\ge j$ since $j\ge187$. Also $\sum_{i<j}x_i^2\le538^2j<(X-278)\sum_{i<j}x_i$. The same reciprocal identity as above bounds their sum strictly below $j/X$. This would give a total below $273/X$. This concentration restriction leaves room for one exceptionally large last prime.

At the seed, there is a primitive abundant boundary example. Take $p_1,\ldots,p_{274}$ to be the first 274 primes above $X=6012006$, each to exponent one. The first is 6012011 and the last is 6016319. Exact products verify that their extension is abundant and every deletion of a single prime is deficient, including deletion of one copy of any anchor prime. The first prime fails the coverage width. Moreover $bp_1$ misses the stride-819 sum $42083496$. The lower full digits have total $S=\sigma(b)$, and the upper proper layer lacks digits 5 and 6, so no sum lies strictly between $4p_1+S=42083243$ and $7p_1=42084077$. Thus neither abundance and spacing alone nor a claim that the first lost interval still has full stride coverage can raise the 274 bound.

The completed boundary example is nevertheless pseudoperfect. To see this, the adjacent-digit joins give connected sum intervals within each high run for $bp_1$. Between runs, jumps in the high digits are at most three. Jumps of two still join because $2p_1\le b+W$. The two jumps of three arise from the holes 5, 6 and their reflections. Thus the full proper-sum set contains $[C,T(bp_1)-C]$ for $C=7+7p_1$, and the gap between consecutive attainable sums is at most $G=3p_1-b-W+1=848$. Below the first run interval, the original sums through 7 give gaps of at most three. The upper fringe follows by symmetry. Each later prime $q$ satisfies $qG\le T(bp_1)-2C+1$. Inductively, the unshifted translates of the current interval join using this gap bound, and the translate by the full current prefix $f$ joins since $qT(f)\ge3T(f)\ge f$. The lower fringe inherits the old sums and the upper fringe follows by symmetry, preserving $G$. The resulting interval contains the actual excess, which exceeds $C$, as does $n$. The following independent boundary check uses only integer arithmetic and trial division.

```python
from itertools import islice
from math import isqrt, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


b = 9018009
s = 2 * b - 819
t = s - b
w = t - 13
x = 2 * b // 3
tail = tuple(islice((q for q in range(x + 1, 6016320, 2) if prime(q)), 274))
assert len(tail) == 274 and (tail[0], tail[-1]) == (6012011, 6016319)
p = tail[0]
assert 3 * p > b + w and 2 * p <= b + w
assert (4 * p + s, 7 * p) == (42083243, 42084077)
assert 4 * p + s < 42083496 < 7 * p and 42083496 % 819 == 0
n = b * prod(tail)
sigma = s * prod(q + 1 for q in tail)
assert all(sigma // (q + 1) < 2 * (n // q) for q in tail)
assert all(sigma // (q * q + q + 1) * (q + 1) < 2 * (n // q)
           for q in (3, 7, 11, 13))
c = 7 + 7 * p
g = 3 * p - b - w + 1
assert g == 848 and tail[-1] * g <= s + p * t - 2 * c + 1
assert sigma - 2 * n >= c and n >= c
print("Primitive abundant boundary example, first stride hole, and final coverage verified")
```
