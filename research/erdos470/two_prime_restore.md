# Two-prime restoration at the deficient-perfect anchor

Let $m\ge b=9018009$ be a prefix containing the deficient-perfect anchor, with the interval property from the one-prime argument. Thus its proper-divisor subset sums attain all integers through $T=\sigma(m)-m$ except possibly $2,5,6$ and their reflections in $T$. Suppose $2m-\sigma(m)=819$. Let $p<q$ be fresh odd primes satisfying

\[
\frac{33}{50}m\le p<q\le\frac{7777}{10000}m,\qquad 3q-2p\le W=T-13.
\]

Then $mp^a q^c$ has the same interval property for all positive exponents $a,c$. As a consequence, any odd weird multiple of the anchor must have at least **319 fresh distinct primes**, even after any initial sequence of valid one-prime width lifts. [One-prime argument and seed](deficient_perfect_anchor.md) · [Finite digit and bound checker](two_prime_restore.py)

## The squarefree two-prime step

Let $B$ be the attainable proper-divisor sums of $m$, and write $I=[7,T-7]$. For every $t\in[0,2T]$, choose $y_t,z_t\in B$ with $y_t+z_t=t$ and $|z_{t+1}-z_t|\le3$. For $0\le t\le14$ use the following row for $z_t$.

\[
0,0,1,0,1,1,3,3,4,1,3,4,4,4,7.
\]

The checker verifies both digits avoid the three low holes, and the difference bound. For $14\le t\le2T-14$ use the two halves obtained by rounding down and up. Both belong to $I$. For $2T-14\le t\le2T$, reflect each digit in $T$ and the index in $2T$. The choices agree at both boundaries and preserve the difference bound. In particular $py_t+qz_t=pt+(q-p)z_t$ increases from 0 to $(p+q)T$. Its increments lie between $4p-3q>0$ and $3q-2p\le W$. Hence the disjoint groups of divisors in layers $1,p,q$ using only proper core digits attain

\[
[7,T-7+(p+q)T].
\]

Adjoin the optional weights $m,mp,mq$. If an interval has $V$ entries, adjoining an optional weight at most $V$ joins the interval to its translate. Each of these weights is smaller than the initial width $W+(p+q)T$, since $T\ge(99/100)m$, $p+q\ge(33/25)m$ and $q<4m/5$. The resulting interval is $[7,S(1+p+q)-7]$ where $S=\sigma(m)$. Its width $S(1+p+q)-13$ is greater than $3pq$, using $S\ge(199/100)m$, $p+q\ge(33/25)m$ and $3pq\le3(4m/5)^2$. Finally add the top layer $pq$ times the proper core digits $B$. The largest gap between consecutive elements of $B$ is at most three. The translates therefore join through the full central interval. The low fringe inherits the attained sums of $m$, and complementation gives the upper fringe. All four layers consist of disjoint divisors, distinguished by the exact $p$ and $q$ valuations, and the top layer alone must omit the full core divisor.

## Two-step exponent blocks

Two elementary facts allow arbitrary exponents. First, write $G(A)$ for the largest difference between consecutive elements of a finite sum set $A$. If $A$ has endpoints 0 and $S_A$ and $C$ has endpoints 0 and $S_C$, then

\[
G(A+R C)\le\max\{G(A),R G(C)-S_A\}.
\]

To check this, consider the midpoint of a gap in the union of translates. If it belongs to the hull of one translate of $A$, the adjacent elements of that translate around it are at distance at most $G(A)$. Otherwise it lies between consecutive hulls. The hull endpoints are attained and their separation is at most $R G(C)-S_A$. This proof also allows overlapping hulls and makes no claim that there is a complete interval within each hull.

The full digit set of $m$ is $A=B\cup(m+B)$, with $G(A)\le\max(3,819)=819$. For $r=p$ or $q$, the proper digits of $mr$ are $A+rB$. The displayed bound gives

\[
G(mr)\le\max(819,3r-S)\le m/3,
\]

where $G(f)$ denotes the gap bound for the proper-divisor sums of $f$. The last inequality uses $r\le(7777/10000)m$ and $m\ge b$. The proper digits of $mr^2$ are the full digits of $m$ plus $r$ times the proper digits of $mr$, so the same bound gives $G(mr^2)\le rm/3$.

Second, consider any block consisting of all divisors of a lower integer $x$ and $R$ times the proper divisors of an upper integer $y$, when these two groups are disjoint and the target integer is $Ry$. Suppose $x$ has the interval property. The lower proper interval of width $W(x)=T(x)-13$ and successive scaled upper sums join if $R G(y)\le W(x)$. Adjoin the optional weight $x$ afterwards. Since $x,y$ are multiples of $m$, scaling the old proper divisors gives $T(x)\ge(99/100)x$ and $T(y)\ge(99/100)y$. In the blocks below $Ry\ge x$, so $W(x)+R T(y)\ge(98/100)x+(99/100)Ry>x$. This joins the optional translate. The low fringe inherits the old lower sums and the upper fringe follows by complementation in the correct total.

Apply this block fact to the three seeds after $(a,c)=(1,1)$.

| Target | Lower $x$ | Scale $R$ | Upper $y$ | Bound for $RG(y)$ |
| --- | --- | --- | --- | --- |
| $mp^2q$ | $mpq$ | $p^2$ | $mq$ | $p^2m/3$ |
| $mpq^2$ | $mpq$ | $q^2$ | $mp$ | $q^2m/3$ |
| $mp^2q^2$ | $mp^2q$ | $q^2$ | $mp^2$ | $q^2pm/3$ |

Each bound is at most $(5/12)x<W(x)$ because $q/p<5/4$. The lower group has scaled prime valuation 0 or 1, and the upper group has valuation at least 2. Coprimality makes these exactly the disjoint divisor layers. In the lower group all divisors are proper in the larger integer; in the upper group excluding the full divisor of $y$ excludes exactly the target itself.

Now fix $c=1$ or 2 and induct on $a\ge3$ with lower $x=mpq^c$, scale $p^2$, and upper $y=mp^{a-2}q^c$. The upper interval property gives $G(y)\le3$, and $3p^2<W(mpq)\le W(x)$. Having obtained all $a$ at $c=1,2$, fix $a$ and induct for $c\ge3$ with lower $x=mp^a q$, scale $q^2$, and upper $y=mp^a q^{c-2}$. Again $3q^2<W(mpq)\le W(x)$. The scale-prime valuation split is exactly as in the seeds. These two inductions cover every positive exponent pair.

## The 319-prime consequence

Suppose a deficient covered prefix $m$ at a first width failure has at most 318 fresh primes remaining, beginning at $p$. A nondeficient completion requires $D/(2m)<\sum 1/r$, where $D=2m-\sigma(m)$ is a positive multiple of 819. The width failure gives $p>(m+W)/3\ge7m/12$. Thus $D<24\cdot318/7<2\cdot819$, so $D=819$. In particular $p>(2m-832)/3\ge(33/50)m$. A single remaining prime cannot supply the requisite reciprocal sum.

If the second prime $q$ exceeded $(7777/10000)m$, then multiplying the reciprocal sum by $m$ would give at most

\[
\frac{50}{33}+317\frac{10000}{7777}<\frac{819}{2},
\]

a contradiction. Also $(7/9-7777/10000)m\ge4160/9$ for $m\ge b$. This and $3p>2m-832$ give $3q-2p\le m-832=W$. Hence the two-prime restoration applies to both exact powers. On any nondeficient restored prefix, the common stride 819 gives a pseudoperfect representation that scales to the whole number. If the restored prefix is deficient, continue scanning the remaining primes. The number remaining decreases and is still at most 318 at any later failure. One-prime lifts cover all intervening primes satisfying the old width condition. This proves the stated lower bound even after any number of initial one-prime lifts.
