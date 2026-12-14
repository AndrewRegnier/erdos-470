# No excess-three odd weird number has divisor sum supported on 5 and one other prime

There is no odd integer $n$ coprime to 3 such that
$\sigma(n)=2n+3=5^A r^B$ for a prime $r\ne5$ and positive $A,B$.
An excess-three odd weird number must be coprime to 3, since otherwise its proper divisor 3 represents the excess. This exclusion has no cutoff on $n,r,A,B$. It is an ordinary proof with an exact finite arithmetic replay.

Write $n=x^2$ since the divisor sum is odd. A local sum means $G_m(p)=1+p+\cdots+p^{m-1}$ for $p^{m-1}\parallel n$. The base is neither 3 nor 5. Every local sum containing 5 has $m=5$ and equals $5r^b$, with $p=1\pmod5$. All other sums are pure powers $r^j$, and $r>10^{442}$. These statements only use oddness, $3\nmid n$, and the arithmetic equation in the theorem. [Order classification and abundancy lower bound for $r$](mixed_five_support.md)

At a mixed base the superelliptic exponent bound and root spacing give $A\le637$. Indeed $A$ counts distinct mixed bases, and their costs increase at least fourfold. In $\mathbf Q(\sqrt{-6})$, the norm of $2x+\sqrt{-6}$ is $2\cdot5^A r^B$. The linear form in the arguments of the two ideal generators gives $B<4\cdot10^{16}$. Both bounds hold simultaneously. [First multiplicity](fifth_cost_bound.md) · [Second multiplicity](mixed_norm_cost.md)

## The pure bases

At a pure base $p$, reduction modulo $p$ gives $r^j=1$ and $5^A r^B=3$. In particular
\[
                  p\mid 5^{Aj}-3^j.
\]
Its length is an odd prime. The square-repunit theorem makes $j$ odd, since the only square repunit at odd length has base 3. Thus $r$ is a quadratic residue modulo $p$, by its odd order. It follows that $(3/p)=1$ for even $A$ and $(15/p)=1$ for odd $A$. In either case the pure primes belong to eight reduced classes modulo 60. The Bugeaud–Mihăilescu base bound implies $p\ge10^6$ whenever $j>1$, since $r$ exceeds the bases of all exceptional perfect powers. [Published square and base theorems, Theorem NL and Lemma 3](https://doi.org/10.7146/math.scand.a-15038)

For $p<10^6$, the cost is therefore one and $p\mid5^A-3$. The two bases 7 and 11 cannot both occur, since their odd prime-length repunits cannot be equal. The periodic checker excludes that pair at period 12,600, including direct checks of the exceptional prime lengths. For every $1\le A\le637$ the replay takes the product of $p/(p-1)$ over all eligible small bases, using the larger factor at 7 if both 7 and 11 divide $5^A-3$. The maximum is $224383/177408$, at $A=557$. [Common-repunit checker](repunit_pair_wheel.py) · [Exact endgame](mixed_five_budget.py)

For $10^6\le p\le10^{14}$, the eight-class partial summation estimate bounds the saturated product by $(153/100)/(1-51/10000)$. In the proof of that estimate use $\log B_0>28$ at the new upper endpoint $B_0=10^{14}$; the exact rational error check is in the endgame. The main factor is $\sqrt{14/6}<153/100$. [Published estimates and derivation](split_fifteen_mertens.md)

For $p>Y=10^{14}$ put $J=10^5$. At each odd $j\le J$, the product of the distinct bases divides $5^{Aj}-3^j$, including at $j=1$. There are at most $Aj\log5/\log Y$ such bases. At costs $j>J$ there are at most $B/J$ since the total cost is at most $B$. Thus the total reciprocal mass above $Y$ is at most
\[
 \frac1Y\left(\frac{637\cdot2(J+1)^2}{4\cdot28}
                +\frac{4\cdot10^{16}}J\right)<0.0052 .
\]

## Putting back the mixed bases

The least mixed base exceeds $r^{1/4}>10^{110}$ from $5r^b=G_5(p)<(11/10)p^4$. Successive mixed bases have ratio greater than $7/4$. They add less than $10^{-100}$ reciprocal mass. For a set of primes of mass $s<1$, the product of their saturated indices is at most $(1-s)^{-1}$, by multiplying the inequalities $\prod(1-1/p)\ge1-\sum1/p$.

The resulting upper bound on $\sigma(n)/n$ is less than $197/100$. This contradicts $\sigma(n)=2n+3$. Run `python3 research/erdos470/mixed_five_budget.py` to check the exact small-base maximum, the pair exclusion, the integration error, the tail, and the final product. The height and prime-distribution theorems enter as published mathematical inputs.
