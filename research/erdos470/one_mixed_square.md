# A square with one exceptional divisor sum

Let $n$ be an odd abundant square with $3\nmid n$. Suppose that, for some prime $q$, the divisor sums of all but at most one of its full prime powers are positive powers of $q$. There is no restriction on the prime divisors or multiplicities of the remaining local sum. Then $q>10^{442}$, $\log q<10^{24}$, and at least 176 distinct odd prime lengths occur among the $q$-power local sums. This includes an excess-three weird candidate with $\sigma(n)=q^h r$ for distinct primes $q,r$. In that application $3\nmid n$, since the divisor 3 would represent its excess.

Call the number of distinct lengths among the pure local sums $t$. Every such length divides $q-1$, and after the smallest base at each length the sum of the remaining reciprocal bases is at most $t/(q-1)$. The case $q=2$ has no pure local sum, as the integer is a square. For odd $q\le10000$, we have $t\le4$ since twice the product of the first five odd primes exceeds 10000. At $101\le q\le10000$ the largest index contribution of the $t$ first bases and the exceptional base is at most the product of $p/(p-1)$ for $p=5,7,11,13,17$, less than 1.847. Multiplying by $1/(1-4/100)$ leaves it below two. At $13\le q\le97$, we have $t\le2$; the first three prime ratios starting at 5, times $1/(1-2/12)$, give less than two. At $q=7,11$ there is at most one length and the first two ratios times $6/5$ suffice. At $q=3,5$ there are no odd lengths. This excludes all these primes.

For $q>10000$ the bound $t/(q-1)\le4/10000$ follows from $q-1\ge2\prod_{i=1}^t\ell_i$ with distinct odd primes $\ell_i$. Use the Mersenne exponent-one baseline $M$ of the pair checker and omit its factor $4/3$ at 3. The exceptional base costs at most $5/4$ above this baseline, including when it is Mersenne. Multiplying by the allowance for later bases at each length still leaves a baseline strictly smaller than $M$, since
\[
               (3/4)(5/4)/(1-4/10000)<1 .
\]
The remaining upgrades are exactly one at the smallest base of each length. Thus the entire [175-slot common-repunit exclusion](cost_stratified.md) applies to these $t$ bases. The [four-logarithm upper bound](length_leaders.md) also applies verbatim, using $t\le\log q/\log 3$. This proves the two numerical bounds on $q$.

All the pure full powers belong to the [effectively finite higher-power set](fixed_sigma_support.md) for this finite range of $q$. In particular their product $C$ is effectively bounded. At any fixed positive excess $e$, an exceptional power $p^a$ satisfies
\[
   [2C-(2C-\sigma(C))p]p^a=\sigma(C)+e(p-1).
\]
For deficient $C$ the bracket must be positive; this bounds $p$ and the displayed identity determines $p^a$. For an abundant $C$, scaling the full divisor sum bounds $p^a\le e/(\sigma(C)-2C)$. If $C$ is perfect, every multiple is pseudoperfect; for the positive-excess equation itself the identity gives $2C(p^a-1)=e(p-1)$ and $a$ is even and at least two, which bounds $p$. With no exceptional coordinate one just tests $C$. Thus even with the exceptional local sum unrestricted, the fixed-excess family is effectively finite. Enumeration over the resulting bounds has not been performed.
