# The equation $35u-32\sigma(u)=1$ through three prime factors

Let $u$ be odd and coprime to 105. If $u$ has at most three distinct prime factors, with arbitrary positive exponents, the solutions of

\[
35u-32\sigma(u)=1
\]

are exactly $11$ and $7{,}767{,}947=11\cdot547\cdot1291$. Their divisor sums are 12 and 8,496,192. The case $u=1$ gives left-hand side 3. The proof closes the supports and exponent ranges by exact rational inequalities, then checks the remaining finite cases. [Exact checker](anchor105_equation.py)

Since $\sigma(105)=192$, the equation is equivalent to $2m-\sigma(m)=6$ for $m=105u$ in this coprime class. The two corresponding deficient integers are $1155$ and $815{,}634{,}435$.

## Determining the final prime from the other factors

Write a solution as $u=mr^a$ with $r$ a fresh prime and $a\ge1$. Put $S=\sigma(m)$ and $D=35m-32S$. Every divisor of $u$ has index below $35/32$, since the index is nondecreasing under divisibility, so $D$ is a positive integer. Multiplying out the geometric divisor sum gives

\[
(35m-Dr)(r^a-1)=(D-1)(r-1).
\]

Since $r^a-1\ge r-1$, this yields $Dr\le35m\le Dr+D-1$ and determines $r=\lfloor35m/D\rfloor$. In particular $D=1$ forces $r=35m$, which is composite. If a solution contains 11, its exponent there must be one because $\sigma(11^2)/11^2=133/121>35/32$. Thus $u=11r^a$ cannot solve the equation, since the prefix $m=11$ has $D=1$. For a sole prime power, the support bound below forces $r=11$ and its exponent must be one.

In the squarefree case $u=11qr$, the equation factors as $(q-384)(r-384)=147841=163\cdot907$. Both $q$ and $r$ exceed 384, since $35(11q)-32\sigma(11q)=q-384>0$ and likewise for $r$. The pair $(1,147841)$ gives composite $q=385$, and the pair $(163,907)$ gives the primes $547,1291$.

## Bounding supports and exponents

Write $I(n)=\sigma(n)/n$. If a prefix has index at most $U<35/32$ and value at least $M$, and $s$ primes remain, all at least $r$, then a necessary condition for a solution is

\[
\frac{35}{32}\le U\left(\frac{r}{r-1}\right)^s+\frac{1}{32 M r^s}.
\]

This uses multiplicativity, the upper bound $I(p^a)<p/(p-1)$, and $u\ge M r^s$. The right-hand side is decreasing in $r\ge2$ and tends to $U$. Beginning with the empty prefix, the inequality bounds the smallest prime by 11, 22, or 33 for support sizes 1, 2, or 3. The smallest prime is at least 11 by coprimality and oddness. To bound the second prime use $U=12/11$ if the first prime is 11, and $U=p/(p-1)$ otherwise. These bounds are strictly below $35/32$.

For the third prime, the index of the first two primes needs a bound uniform over both exponents. For this step and the final exponent check, fix a list of distinct primes and possibly some exact powers. With some exponents free, replace their local indices by $p/(p-1)$ and multiply by the index of the fixed part. Call this upper bound $V$. If at least one prime is free, $V$ cannot equal $35/32$. Indeed, the largest free prime divides the numerator of its own local limit and divides no denominator in the other limits or the fixed part. It remains in the reduced numerator of $V$, whereas it is above 7. With no free prime, the exact index has odd denominator and again cannot equal $35/32$.

- If $V<35/32$, that row already gives an upper bound on all its exact indices.
- If $V>35/32$, find an integer exponent $b$ such that putting all free exponents at $b$ gives index at least $35/32$. Such a $b$ exists by convergence of the prime-power index to its limit. Every admissible point has a free exponent less than $b$. Branch over a choice of that prime and the exponents from 1 through $b-1$. Each branch fixes another exponent. Any branch with minimum index at least $35/32$ closes immediately.

This produces finitely many rows, each with $V<35/32$, covering all admissible exponents. For the two-prime prefix use the maximum of their bounds $V$ as $U$ in the next-prime inequality. When checking the equation on a full support, each row gives $u\le1/(35-32V)$, since $(35-32I(u))u=1$. The exact check enumerates only exponent vectors within that product bound. Some branches overlap and the solution set deduplicates them.

Run `python3 research/erdos470/anchor105_equation.py` from the repository root. The search considers 1, 97 and 19,482 increasing prime supports respectively, and the largest split threshold used in checking full supports is 6. These counts include supports discarded before any exponent point needs to be checked. The argument classifies the equation in the stated support range and by itself gives no classification at four or more primes.
