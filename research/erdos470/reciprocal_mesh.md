# Maximum gaps in rough divisor subset sums

Let $c>0$. Suppose $B$ is a positive integer and every prime factor of $v$ is at least $B$, with $\sum_{p\mid v}1/p\ge c$. Then the largest step defect of the proper divisor weights, normalized by $v$, satisfies
\[
 \frac{1}{v}\max_{\substack{s\mid v\\s<v}}
 \left(s-\sum_{\substack{t\mid v\\ t<s}}t\right)
 \le B^{-\kappa(c)B}
\]
for some $\kappa(c)>0$. The same bound applies to the maximum gap between consecutive normalized proper-divisor subset sums. No restriction on the prime exponents or the size of the largest prime is needed.

### The reciprocal predecessor mass

For any proper divisor $s=v/d$, its defect divided by $v$ is
\[
 \frac1d-\sum_{\substack{e\mid v\\ e>d}}\frac1e.
\]
Here $d>1$ and hence $d\ge B$. We lower-bound the predecessor mass with squarefree products of primes dividing $v$.

For each positive integer $j\le cB/2$, write $E_j$ for the sum of the reciprocals of all products of $j$ distinct prime factors of $v$. After any choice of fewer than $j$ primes, the sum of the still-available reciprocals is at least $c-(j-1)/B\ge c/2$. Iterating this estimate for ordered choices and dividing by $j!$ gives $E_j\ge(c/2)^j/j!$. Each unordered choice gives a distinct divisor of $v$ by unique factorization.

Set
\[
 B_0=\left\lceil\max\{2,16/c,48/c^3\}\right\rceil,
 \qquad
 \kappa(c)=\min\{c/8,1/B_0\}.
\]
Assume first that $B\ge B_0$ and put $J=\lfloor cB/4\rfloor$. For $3\le j\le J$, the quantities $L_j=B^{j-2}(c/2)^j/j!$ are at least 1. In fact $L_3=Bc^3/48\ge1$, and $L_{j+1}/L_j=(cB/2)/(j+1)\ge2$ for $j+1\le J$.

If $B^{j-2}\le d<B^{j-1}$ for any $3\le j\le J$, all the squarefree products of degree $j$ have denominator at least $B^j>d$. They therefore contribute at least $E_j\ge B^{-(j-2)}\ge1/d$ to the predecessor mass. The intervals cover every $B\le d<B^{J-1}$. For $d\ge B^{J-1}$, the individual reciprocal is at most $B^{-(J-1)}\le B^{-cB/8}$, using $J-1\ge cB/8$ for $cB\ge16$. This bounds the defect in both ranges. For $1\le B<B_0$, every reciprocal is at most $1/B\le B^{-\kappa(c)B}$. The argument also works for real $B\ge1$.

### From step defects to gaps

Process the proper divisor weights in increasing order. If the current subset sums form $X$ of total weight $T$, adding a weight $s$ takes the union $X\cup(X+s)$. The two ranges $[0,T]$ and $[s,T+s]$ either overlap, so the previous maximum gap still bounds the gaps in the union, or have a new gap of length $s-T$. Starting from the singleton sumset $\{0\}$, induction bounds the largest gap by the largest step defect.

For example, a uniform abundancy lower bound $I(v)\ge1+\eta$ implies the hypothesis with $c=\eta/(1+\eta)$. Indeed,
\[
 1-\sum_{p\mid v}1/p\le\prod_{p\mid v}(1-1/p)\le 1/I(v).
\]
Thus a positive fixed amount of abundancy above 1 makes the normalized gaps at most $B^{-\kappa B}$ as the least prime factor grows.
