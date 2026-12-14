# The two smallest exceptional bases when the odd part is a fifth power

Suppose $n$ is odd, $\sigma(n)=2(n+1)$, and $\operatorname{oddpart}(n+1)=q^5$ for an odd prime $q$. The five-exception lower bound forces exactly five exceptional prime powers, each with divisor-sum odd part exactly $q$. Every other prime is Mersenne and occurs to exponent one. Then $q>211$, and the exponents at the two smallest exceptional bases $p<r$ are both even. In particular, with $G_u(p)=1+p+\cdots+p^{u-1}$, they satisfy
\[
 G_u(p)=G_v(r)=q
\]
for distinct odd primes $u,v$. The following bounds reduce this common-repunit problem to 82 base pairs. [Five-exception lower bound](excess_two_four_complete.md) · [Exact pair replay](fifth_power_pairs.py)

## Upper bounds from abundancy

Use the exponent-one Mersenne bound
\[
 M_1=\frac{8192}{8191}\prod_{s\in\{3,7,31,127,8191\}}\frac{s+1}{s}.
\]
At a Mersenne base $s$, include its exponent-one factor in $M_1$ and charge the ratio $U(s)=s^2/(s^2-1)$ to saturate the exponent. At any other base use $U(s)=s/(s-1)$. In either case $U(s)\le s/(s-1)$, and in particular $U(s)\le5/4$ for every possible exceptional base, including the Mersenne base 3. If $p\ge23$, the upper bound is $M_1(23/22)^5<2$. If $r\ge449$, it is at most $M_1(5/4)(449/448)^4<2$. Both contradict abundance.

For each pair with $p<23$ and $r<449$, multiply $M_1U(p)U(r)$ by the three largest available upper factors at distinct primes above $r$. The checker includes every larger prime below 1000 and three copies of $1000/999$ to bound any choices beyond that cutoff. The upper bound exceeds two for 96 pairs. [Mersenne bound](prime_power_smooth_excess_two.md) · [Exact pair replay](fifth_power_pairs.py)

## Excluding small shared odd factors

An odd exceptional exponent can only be one or three. An odd prime $\ell$ dividing its even geometric length would supply the two nontrivial odd factors $G_\ell(s)$ and $(s^\ell+1)/(s+1)$. A length divisible by eight would likewise supply the odd parts of both $s^2+1$ and $s^4+1$. For exponent one the shared odd prime is $\operatorname{oddpart}(s+1)$. For exponent three the base must be Mersenne and the shared prime is $(s^2+1)/2$. The largest prime furnished by either of these choices over the 96 pairs is 211.

For $q\le211$, the checker tests the odd choices above and all even exponents with $G_{a+1}(s)\le211$ at both bases. Exclude $q$ equal to either base, since $q\mid n+1$, and Fermat primes $q$ by the earlier single-prime odd-part exclusion. The only joint possibility is $p=5$ at exponent two, $r=61$ at exponent one, and $q=31$. At this $q$, the only even exceptional exponent anywhere in $n$ is two at five. At base three the even-exponent sums go from 13 to 121, and at every base at least seven they start above 31. There is no cubic exception, since it would require a square equal to 61. Therefore all other exceptions have exponent one and successor $2^j31$. These add an index factor at most $31/30$ since their reciprocal successors sum to at most $1/31$. The nonexceptional Mersenne product omits 31 since it divides $n+1$. The resulting upper bound is
\[
 M_1\frac{31}{32}\frac{31}{25}\frac{31}{30}<2,
\]
which excludes the remaining small case. [Single-prime odd-part exclusion](prime_power_smooth_excess_two.md)

For $q>211$ both smallest exceptions have even exponents, so the full local divisor sums equal $q$. Their geometric lengths must be prime, because a composite length would factor the sum nontrivially. The two lengths are distinct since the sum for a fixed length increases strictly with the base.

## A prime-square restriction on the pairs

Modulo $p^2$ a common repunit must be $q\equiv1+p$. Multiplying $G_v(r)=q$ by $r-1$ therefore gives
\[
 r^{v-1}\equiv1+p(r-1)r^{-1}\pmod {p^2}.
\]
If $r\not\equiv1\pmod p$ and $r^{p-1}\equiv1\pmod{p^2}$, raising this equality to the $(p-1)$st power contradicts the nonzero coefficient of $p$ on its right. Apply this test in both directions. It eliminates 14 of the 96 pairs.

| $p$ | Remaining $r$ |
| --- | --- |
| 3 | 5, 7, 13, 19, 23 |
| 5 | All primes from 11 through 439 except 43, 107, 149, 157, 193, 199, 257, 293, 307, 349 |
| 7 | 11, 13 |
| 11 | 13, 17, 19 |
| 13 | 17 |

The table gives the pairs left by these necessary conditions. The remaining step is to exclude a common prime repunit for each pair. [Exact pair replay](fifth_power_pairs.py)

Both full common-repunit replays now close the retained pairs. [Complete fifth-power exclusion](pure_prime_frontier.md)
