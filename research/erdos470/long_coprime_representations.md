# Rough primitive pseudoperfect numbers with long representations

Fix an integer $a\ge1$ and set $M=2^a$. For all sufficiently large $B$, there is an odd squarefree primitive abundant and pseudoperfect integer $n$ with every prime factor in $(B,B^{T}]$, where $T$ depends only on $M$. Every prime factor is $1\bmod M$, and every divisor $d\mid n$ satisfies $\gcd(d,\sigma(d))=1$. Every representation of $n$ by distinct proper divisors uses at least $M+1$ terms. Every representation of its excess uses at least $M-2$ distinct proper divisors. In this note primitive abundant means that every proper divisor is deficient.

The construction uses several polynomial-length intervals of primes. It prevents $p\mid q+1$ for all selected primes $p<q$, as in the unrestricted greedy construction. A lower bound for the abundance overshoot then allows the rough excess theorem to certify pseudoperfectness. [Unrestricted greedy construction](greedy_sigma_graph.md) · [Rough excess theorem](rough_fixed_gap.md)

## The cost of removing internal conflicts

Uniformly in positive even $k$, the number of primes $p\in[P,2P)$ for which $kp-1$ is prime is
\[
 \ll \frac{k}{\varphi(k)}\frac{P}{(\log P)^2}.
\]
To verify uniformity, sieve the two forms $m$ and $km-1$. The number $\nu(\ell)$ of forbidden classes modulo a prime $\ell$ is one if $\ell\mid k$, and two otherwise. In particular it is one at $\ell=2$. For squarefree $d$, the Chinese remainder theorem gives the count $P g(d)+O(\prod_{\ell\mid d}\nu(\ell))$ in the simultaneous forbidden classes, where $g(d)=\prod_{\ell\mid d}\nu(\ell)/\ell$. The Selberg upper-bound weights give $P/G(z)+O(z^4)$, where
\[
 G(z)=\sum_{\substack{d\le z\\d\ {\rm squarefree}}}
 \prod_{\ell\mid d}\frac{g(\ell)}{1-g(\ell)} .
\]
The remainder constant is absolute, from the bound $|\lambda_d|\le1$ and $\prod_{\ell\mid d}\nu(\ell)\le d$. Choose $z=P^{1/8}$. Both forms are larger than $z$ on the primes being counted. [Selberg weights and remainder](split_tail_sieve.md)

For a sufficiently small absolute $\eta>0$, put $u=z^\eta$. At least half the Euler weight from primes $\ell\le u$ lies on products at most $z$. Under its normalized product measure the expected logarithm is $\sum_{\ell\le u} g(\ell)\log\ell\ll\log u$, so Markov's inequality gives this claim. Thus
\[
 G(z)\ge\tfrac12\prod_{\ell\le u}(1-g(\ell))^{-1}
 \ge\tfrac12\frac{\varphi(k)}k\prod_{\ell\le u}(1-1/\ell)^{-2}
 \gg \frac{\varphi(k)}k(\log P)^2.
\]
For the middle inequality, a prime dividing $k$ contributes the correction $1-1/\ell$ relative to $(1-1/\ell)^{-2}$. Every other local factor is at least $(1-1/\ell)^{-2}$. Including all prime divisors of $k$ in the correction can only lower the product. This proves the uniform pair count.

Consider any primes in $(Y,Y^{1+\delta}]$, with $0<\delta\le1$. Each internal conflict $p\mid q+1$ with $p<q$ has $q=kp-1$ for even $k\le Y^\delta+1$. In a dyadic range $P\le p<2P$ its larger endpoint has reciprocal at most $2/(kP)$. Hence the reciprocal mass of larger endpoints of all conflicts is at most
\[
 \ll
 \sum_{\text{dyadic ranges}}
 \frac{1}{(\log P)^2}
 \sum_{k\le Y^\delta+1}\frac1{\varphi(k)}
 \ll \left(\delta+\frac1{\log Y}\right)^2.
\]
Here the dyadic ranges may start at $Y$, and there are $O(1+\delta\log Y)$ of them. The estimate $\sum_{k\le K}1/\varphi(k)\ll\log(2K)$ follows from $k/\varphi(k)=\sum_{d\mid k}\mu^2(d)/\varphi(d)$ and the convergent series $\sum_d\mu^2(d)/(d\varphi(d))$. Deleting the larger endpoint of every conflict leaves an internally compatible set.

## A stage adds a fixed amount of reciprocal mass

Suppose the previously selected primes are at most $Y^{1/4}$ and have
\[
 H=\sum_{\text{previous }p}\frac1{p-1}\le 3/4.
\]
Start with primes $q\equiv1\bmod M$ in $(Y,Y^{1+\delta}]$, with $\delta>0$ fixed in terms of $M$. Their reciprocal mass is $\log(1+\delta)/\varphi(M)+o(1)$ by the prime number theorem in fixed progressions and partial summation. For each previous $p$, the additional condition $q\equiv-1\bmod p$ gives one reduced residue class modulo $Mp$. For sufficiently large $Y$, all these distinct moduli are at most $Y^{1/3}$. Bombieri–Vinogradov, applied at each endpoint $t\ge Y$ in the stage, controls the sum of the absolute discrepancies over these moduli by $O(t/(\log t)^3)$. The usual Bombieri–Vinogradov range contains $Y^{1/3}$ for all such $t$. Partial summation and a union bound then show that deleting primes blocked by a previous $p$ costs at most
\[
 H\frac{\log(1+\delta)}{\varphi(M)}+o(1).
\]
The error is uniform in the previous prime set for the given $M,\delta$.

Now delete the larger endpoints of internal conflicts as above. The remaining mass is at least
\[
 \frac{\log(1+\delta)}{4\varphi(M)}
 - O\!\left(\left(\delta+\frac1{\log Y}\right)^2\right)+o(1).
\]
Choose a sufficiently small positive $\delta$, depending only on $M$, so the term of order $\delta^2$ is smaller than half the positive main term. Every sufficiently large stage then retains reciprocal mass bounded below by a positive constant depending only on $M$.

## The first crossing and the smaller replacement

In each stage order the surviving primes and pair successive primes, starting from the smallest. Discard any final unpaired prime. Select the larger of each pair, reserving the smaller as a possible replacement. The selected primes have at least half the surviving reciprocal mass minus $1/(2Y)$. Indeed the reciprocals of all odd-position primes after the first are bounded by those of the preceding even-position primes. Thus a full stage selects reciprocal mass at least $c_M>0$ for sufficiently large $Y$.

Start at $Y_1=B$ and set $Y_{j+1}=Y_j^{4(1+\delta)}$, so every new stage satisfies the prior-prime cutoff. Stop at the first selected prime $q$ for which the product becomes abundant. Before this stop the prefix product has index less than two. Equality would make a product greater than one perfect, which contradicts coprimality with its divisor sum. That coprimality holds for every prefix since all chosen primes are odd and no smaller one divides the larger one's successor. A larger odd prime cannot divide a smaller one's successor. For each deficient prefix,
\[
 H=\sum_p\log(1+1/p)+O\!\left(\sum_{j>B}j^{-2}\right)
 \le \log 2+O(1/B)<3/4.
\]
Thus the assumption for each successive stage holds up to the crossing. Every full stage raises the logarithm of the index by at least $c_M/2$, from $\log(1+1/p)\ge 1/(2p)$. A number of stages bounded in terms of $M$ therefore suffices, and every prime used is at most $B^T$ for some $T=T(M)$.

Let $p<q$ be the reserved partner of the crossing prime, and use $p$ instead of $q$ in the final product $n$. The partner $p$ exceeds every previously selected prime because the pairs were formed consecutively within a stage above all earlier stages. It satisfies every conflict exclusion. The product before the crossing is still deficient and is now obtained by deleting the largest prime $p$ of $n$. Since the factors $1+1/r$ decrease with the prime $r$, this deletion has the greatest index among prime deletions. Every proper divisor is therefore deficient. Replacing $q$ by $p$ increases the index by at least $1/p-1/q\ge1/(pq)$, giving
\[
 I(n)-2\ge B^{-2T}.
\]
All primes of $n$ exceed $B$. The rough excess theorem bounds the relative excess of a rough weird integer by $B^{-cB}$ for an absolute $c>0$. For sufficiently large $B$ this is smaller than $B^{-2T}$, so the abundant $n$ is pseudoperfect. [Rough excess theorem](rough_fixed_gap.md)

Finally write $r=\omega(n)$. Abundance and roughness force $r\ge a$ for sufficiently large $B$, since $(1+1/B)^{a-1}<2$. We have $\sigma(n)\equiv2^r\equiv0\bmod M$ and $n\equiv1\bmod M$. Every divisor is $1\bmod M$. The excess is $-2\bmod M$, so its representations use at least $M-2$ terms. Any representation of $n$ has a number of terms congruent to 1 modulo $M$. A single proper divisor is smaller than $n$, so the next possible count is $M+1$. Complementation ensures that the excess representations exist as well.
