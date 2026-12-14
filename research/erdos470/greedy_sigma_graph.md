# Abundant rough numbers with every divisor coprime to its divisor sum

For any cutoff $B\ge3$ and any integer $A\ge1$, there is an infinite set $\mathcal P$ of primes above $B$ with divergent reciprocal sum and
\[
 p\nmid \sigma(q^b)\quad\text{for all distinct }p,q\in\mathcal P
 \text{ and }1\le b\le A.
\]
Consequently the finite products of powers of these primes have unbounded abundancy index even if all exact exponents are fixed in advance at a single $1\le a\le A$. Every divisor $d$ of any such product with exponents at most $A$ satisfies $\gcd(d,\sigma(d))=1$. There are also primitive abundant examples with arbitrarily large least prime factor and this same property for every divisor.

### The greedy construction

Set $D=A(A+1)/2$, and begin with primes greater than both $B$ and $D+1$. Process them in increasing order. Select $q$ unless some earlier selected $p$ satisfies either $p\mid\sigma(q^b)$ or $q\mid\sigma(p^b)$ for an exponent $1\le b\le A$. By construction no pair of selected primes violates the claimed condition.

For any fixed selected $p$, the first kind of obstruction depends only on the residue class of $q\bmod p$. Each polynomial $1+x+\cdots+x^b$ has at most $b$ roots modulo $p$, and zero is never a root. Thus the union of forbidden reduced classes has size $r_p\le D<p-1$. The second kind of obstruction has at most $D+A$ distinct primes $q>p$, since all divide
\[
 \prod_{b=1}^A \sigma(p^b)\le 2^A p^D\le p^{D+A}.
\]
Their reciprocal sum is at most $(D+A)/p$.

### A uniform reciprocal bound for blocked primes

For any prime $p\ge3$, any reduced class $u\bmod p$, and $X\ge3$,
\[
 \sum_{\substack{p<q\le X\\q\text{ prime}\\q\equiv u\pmod p}}\frac1q
 \le \frac{C(1+\log\log X)}{p}
\]
for an absolute constant $C$. The range $p<q\le2p$ contains at most one integer in the class. For $X>2p$, Brun–Titchmarsh gives $\pi(t;p,u)\le 2t/((p-1)\log(t/p))$ for $t\ge2p$. Partial summation on $2p<q\le X$ bounds the endpoint by $2/((p-1)\log 2)$ and the integral by
\[
 \frac{2}{p-1}\int_{2p}^{X}\frac{dt}{t\log(t/p)}
 =\frac{2}{p-1}\bigl(\log\log(X/p)-\log\log 2\bigr).
\]
This is uniform in $p$ and $u$. Summing it over the forbidden classes and adding the second obstruction gives total reciprocal mass at most $C_A(1+\log\log X)/p$ among the primes $q>p$ blocked by $p$.

### Forcing divergence

Suppose $\sum_{p\in\mathcal P}1/p$ converges. The product
\[
 \Delta=\prod_{p\in\mathcal P}\left(1-\frac{r_p}{p-1}\right)
\]
is then positive. Every factor is positive, and the sum of its deviations from one converges. Choose a finite initial segment $F$ of selected primes with $\sum_{p\in\mathcal P\setminus F}1/p<\Delta/(2C_A)$.

Avoiding the forbidden classes from $F$ leaves a fixed set of reduced classes modulo $\prod_{p\in F}p$. By the Chinese remainder theorem its fraction of the reduced classes is
\[
 \Delta_F=\prod_{p\in F}\left(1-\frac{r_p}{p-1}\right)\ge\Delta.
\]
The prime number theorem in arithmetic progressions and partial summation give reciprocal mass $(\Delta_F+o(1))\log\log X$ for these primes up to $X$. Below a fixed threshold there are only finitely many primes, and the reverse divisibility exclusions from $F$ remove only finitely many more. Every remaining prime in those classes is selected or is blocked by some earlier selected prime outside $F$. Therefore the same reciprocal mass is at most
\[
 O_F(1)+\sum_{p\in\mathcal P}\frac1p+
 C_A(1+\log\log X)\sum_{p\in\mathcal P\setminus F}\frac1p.
\]
Its coefficient of $\log\log X$ is eventually less than $\Delta$, a contradiction. The proof also works if the starting primes are restricted to a fixed reduced arithmetic progression, after taking $B$ larger than the primes dividing its modulus. The additional progression gives a fixed positive density factor throughout the argument.

### Abundancy consequences

For each $1\le a\le A$, the index of a product with all exact exponents $a$ diverges along the selected prefixes, since $I(p^a)\ge1+1/p$. For any divisor of such a product, multiplicativity of $\sigma$, the pairwise exclusions, and $\sigma(p^b)\equiv1\pmod p$ establish $\gcd(d,\sigma(d))=1$.

Choose an abundant finite product and a divisor minimal among its nondeficient divisors. This divisor is abundant, since a perfect integer greater than one violates coprimality with its divisor sum. Its proper divisors are deficient by minimality, so it is primitive abundant and retains the given roughness and the coprimality property. In the squarefree case the first selected prefix to reach index two already has this property. Its greatest proper-divisor index comes from deleting its largest prime, which returns the preceding prefix. The overshoot in that squarefree construction is at most $2/B$.

For $A=1$, a smaller selected prime $p$ can block a larger $q$ only by $p\mid q+1$, since $q>p+1$ for distinct odd primes. This is exactly the greedy rule with the single rejected residue $-1\bmod p$. Thus avoiding all these divisor-sum congruences, even at every subexponent up to a fixed bound, still permits rough primitive abundant integers. Pseudoperfectness and a prescribed integer excess are separate conditions.
