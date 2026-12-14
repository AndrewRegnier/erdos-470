# A small prime in every two-prime divisor sum of an odd weird number

Let $n$ be odd and weird, and suppose $q<r$ are the only prime divisors of $\sigma(n)$. Then $\log q<10^{50}$. There is no condition on excess, support of $n$, or local geometric lengths. If $2\mid\sigma(n)$ the assertion is immediate. The proof for odd divisor sums below is ordinary mathematics using the real rational Matveev bound and three explicit divisor certificates. In particular it also covers $3\mid n$.

Assign each full power $p^{u-1}$ to the largest prime $z$ of $G_u(p)$. Put $X=\log z$. Suppose for contradiction that $\log q\ge10^{50}$. For each $z$ remove the assigned bases larger than $X^2$. Their total reciprocal mass is less than $10^{-39}$ per group. Indeed the [dyadic packing estimate](smooth_length_escape.md) applies to $S=\{q,r\}$ when $z=r$ and $S=\{q\}$ when $z=q$. Every full length has a prime-length divisor supplying an eligible geometric sum. The threshold 512 works at rank two or one, since $2^{(\ell-1)/2}>\ell$ and $(\ell-1)^2/128>\ell$ there. For lengths below 512 the Euler product estimate has exponent $s\ge1/1020$ and $1-2^{-s}\ge s\log(2)/2$. Thus its constant is at most $512\cdot2(2040/\log2)^2<10^{10}$. The long-length contribution is at most $2W(S)/X^2$ with $W(S)\le2X/\log2<3X$. This proves the mass bound.

There remain at most two bases in the $r$ group and one in the $q$ group. Here are explicit constants for the [two logarithmic comparisons](uniform_smooth_sigma.md). Put $L=2\log X$ and $Y=u\log p$. For a retained base $p\le X^2$ the nonzero quantity $1-(p-1)G_u(p)/p^u=p^{-u}$ gives
\[
 Y<10^{14}L^2 X^2(1+\log(2Y)).
\]
Matveev in at most four rational logarithms has coefficient below $10^{14}$, the heights of $p,p-1$ are at most $L$, the support primes have height at most $X$, and the exponents are at most $2Y$. Since $1+\log(2Y)\le3\sqrt Y$ for $Y\ge1$, this implies $Y\le X^5$ using $9\cdot10^{28}L^4<X$ throughout the range. [Explicit Matveev theorem, Theorem 9.4](https://doi.org/10.4007/annals.2006.163.969)

Suppose there are three retained bases assigned to $r$, or two assigned to $q$. Their nonzero prime-exponent vectors have entries at most $X^6$. They admit an integer relation $c\ne0$ with $|c_i|\le X^{13}$, by the two-by-two minors at rank two or the entries themselves at rank one. For the corresponding product
\[
 U=\prod_i (p_i^{u_i}/(p_i-1))^{c_i},
\]
the valuation at the largest active base is nonzero. On cancelling the related geometric sums we get $|\log U|\le3X^{13}e^{-X}$, since each contains $z$. Thus $|U-1|\le6X^{13}e^{-X}$. The same Matveev bound in at most six rational logarithms gives
\[
 -\log|U-1|<10^{18}(1+18\log X)(2\log X)^6
\]
because all heights are at most $L$ and all coefficients are at most $X^{18}$. This contradicts $-\log|U-1|\ge X-13\log X-\log6$. At $X=10^{50}$ the right side of the Matveev bound is less than $X/2$, and its ratio to $X$ decreases thereafter by logarithmic differentiation. This proves the claim on the three remaining bases.

Among sets of at most three distinct odd primes, the saturated index $\prod p/(p-1)$ is at most $255/128$ except for the triples $3,5,t$ with $t=7,11,13$. This follows by replacing each prime by the least possible smaller one within each case. If an exceptional triple occurs, each of its exponents in $n$ is at least four, since even $G_4(13)<q$. In the three respective cases the following divisors are pseudoperfect, which is impossible for divisors of a weird number. The displayed distinct proper divisors sum to the excess, so their complement represents the divisor itself.

| $t$ | Divisor | Excess representation |
|---|---|---|
| 7 | $945=3^3\cdot5\cdot7$ | $30=3+5+7+15$ |
| 11 | $7425=3^3\cdot5^2\cdot11$ | $30=1+5+9+15$ |
| 13 | $131625=3^4\cdot5^3\cdot13$ | $1014=39+975$ |

The remaining index is at most $(255/128)/(1-2\cdot10^{-39})<2$, contradicting abundance. The smaller-prime bound gives no size cutoff on the larger prime or on $n$ at unrestricted excess.
