# A lower bound of 27 distinct prime divisors of the Pell index

Let $n$ be positive and odd and write
\[
\alpha=\sqrt3+\sqrt2,
\qquad x_n=\frac{\alpha^n-\alpha^{-n}}{2\sqrt2}.
\]
Suppose $7\nmid n$ and $n$ satisfies the nine divisibility implications from the quartic divisor-sum condition. If $n$ has at most 26 distinct prime divisors, then
\[
\log\!\left(\frac{\sigma(x_n^2)}{x_n^2}\right)<\frac{33}{50}
  <\log\!\left(\frac{97}{50}\right).
\]
Thus a $k=1$ twin-prime excess-two solution needs at least 27 distinct prime divisors of its Pell index. The argument allows arbitrary multiplicities beyond the forced divisibilities. [Pell reduction and required ratio](twin_pell_excess_two.md) · [Quartic condition and divisibility implications](twin_divisor_quartic.md) · [Exact certificate](twin_index_support.py)

## Prime divisors at a fixed rank

Every prime $r\mid x_n$ is $1$ or $11$ modulo 12 and has an exact odd rank $d>1$ dividing $n$. Its rank is the order of $5+2\sqrt6$ in characteristic $r$. In particular $r\mid x_d$ and $d\mid r-\left(\frac 6r\right)$. Since $\left(\frac3r\right)=1$, write
\[
r=2jd+\varepsilon,
\qquad j\ge1,
\qquad \varepsilon=\left(\frac2r\right)\in\{-1,1\}.
\]
The conditions $r\equiv\pm1\pmod {12}$ and $\varepsilon=\left(\frac2r\right)$ are periodic in $j$ modulo 12 and depend on $d$ modulo 12. There is at most one allowed sign for each $j$. The allowed $j$ in the first period are as follows. [Rank and norm identities](twin_prime_index.md)

| $d\bmod 12$ | Allowed $j$ from 1 through 12 |
| --- | --- |
| 1, 5 | 6, 7, 11, 12 |
| 3, 9 | 2, 4, 6, 8, 10, 12 |
| 7, 11 | 1, 5, 6, 12 |

In the increasing sequence of admissible $j_i$, one has $j_i\ge2i-1$ and $j_{i+2}-j_i\ge4$. The first inequality follows within the first period and extends by periodicity because a period has at most six entries. The second follows by checking the first two periods. Both inequalities also hold in a subsequence of the admissible $j_i$.

Write $P=10^7$ and $D=79000$. For each $d$ let $T_d$ be the reciprocal sum $\sum 1/(r-1)$ over primes $r>P$ of exact rank $d$. Each such prime divides $x_d<\alpha^d$. The bound $\alpha<63/20$ and the inequality $(63/20)^{14}<P$ show that their number $N$ is at most $d/14$. For $d<100$ this gives $T_d\le100/(14P)<36/10^6$.

The $r$ are in increasing order of $j$. In each of the two subsequences obtained by alternating these primes, their $r-1$ values have first term at least $P$ and gaps at least $c=8d-2$. A subsequence with $M$ terms contributes at most $1/P+\log(1+cM/P)/c$ by integrating $1/(P+ct)$. For $d\ge100$ use $c\ge399d/50$. Summing the two bounds, using concavity of $\log$, and then using $\log(1+t^2)\le 5t/6$ for $t\ge0$ gives
\[
T_d\le \frac2P+\frac2c\log\left(1+\frac{cN}{2P}\right)
\le \frac2P+\frac56\sqrt{\frac{2N}{cP}}
\le \frac2P+\frac56\sqrt{\frac{50}{2793P}}
<\frac{36}{10^6}.
\]
For the logarithmic inequality, the derivative of $5t/6-\log(1+t^2)$ vanishes only at $(6\pm\sqrt{11})/5$, and only the larger point is a local minimum. That point lies between $186/100$ and $187/100$. The certificate verifies $\log(1+(187/100)^2)<(5/6)(186/100)$, so the expression is positive at the local minimum and zero at $t=0$.

For $d>D$, the number $N$ is also at most $d/8$ since each prime is at least $2d-1>(63/20)^8$. When $N>0$, the bound $j_i\ge2i-1$ gives $r_i-1\ge4(d-1)(i-1/2)$. For $i\ge2$, the convexity of $1/t$ gives $1/(i-1/2)\le\int_{i-1}^i dt/t$. It follows that
\[
T_d\le\frac{2+\log N}{4(d-1)}
<\frac{\log d}{4(d-1)},
\]
where $\log 8>2$. The final inequality also holds when $N=0$.

## Summation over an index support

Split into six cases according to the presence of 3, 5 and 11 in the index. In each case, iterate the divisibility implications starting with the primes assumed present to obtain a set $R$ of required primes. Let $F$ contain 2, 7 and the primes assumed absent. For example, when all three are present, $R=\{3,5,11,23,47,109,563,1223,2447,3541,7237\}$ and $F=\{2,7\}$. An index then has room for at most $m=26-|R|$ additional primes.

For $r\le P$ the certificate enumerates primes by a sieve and calculates their exact odd ranks using modular powering. It includes all such ranks, including ranks above $D$. Round each reciprocal up to a multiple of $10^{-9}$ and group by the support of the rank after discarding the cases that intersect $F$ and dropping the primes in $R$. Among groups associated to sets of size $j$, at most $\binom mj$ are contained in the index support. Summing the $\binom mj$ largest group weights for each $j$ bounds the contribution of all primes $r\le P$.

For $r>P$, take $b_1,\ldots,b_m$ to be the $m$ smallest primes outside $R\cup F$. The ordered additional index primes are coordinatewise at least these bases. Use the primes in $R$ together with the $b_i$ as the list of 26 bases $B$. An exponent vector $\mathbf e=(e_b)_{b\in B}$ of a rank dividing the index determines a number $d_0=\prod_{b\in B}b^{e_b}\le d$. When the index has fewer than $m$ additional primes, the unused coordinates have exponent zero. To get an upper bound, allow every nonnegative exponent vector, including arbitrarily large exponents at the required primes.

For each nonzero vector with $d_0\le D$, use the uniform cap $36/10^6$ for $T_d$. For $d_0>D$, the function $\log u/(u-1)$ decreases on $u>1$, so
\[
T_d\le\frac{D}{4(D-1)}\frac{\sum_{b\in B}e_b\log b}{d_0}.
\]
The sum of the last fraction over all vectors is the geometric identity
\[
\sum_{\mathbf e\ge0}\frac{\sum_{b\in B}e_b\log b}{\prod_{b\in B}b^{e_b}}
=\prod_{b\in B}\frac b{b-1}\sum_{b\in B}\frac{\log b}{b-1}.
\]
Replace each $\log b$ by a rational upper bound and subtract the terms with $d_0\le D$ using the same replacements. Every term retained in the resulting tail bounds its original term from above.

The certificate computes all bounds with rational arithmetic. For the logarithms it uses the first terms of the positive series $\log((1+z)/(1-z))=2\sum_{j\ge0}z^{2j+1}/(2j+1)$ and a geometric bound on the remainder. It verifies the six sums are below $33/50$ and that $33/50<\log(97/50)$. The largest bound is approximately $0.659416405$. Since the local abundancy logarithm at each prime $r\mid x_n$ is less than $1/(r-1)$, these sums prove the stated result.

~~~sh
python3 research/erdos470/twin_index_support.py
~~~
