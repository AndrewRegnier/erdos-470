# Excluding smaller divisor-sum primes through 1000

Suppose $n$ is odd, $3\nmid n$, and $\sigma(n)=2n+3=q^A r^B$ with primes $q<r$ and $A,B>0$. If $q\le1000$, then $q=5$ or $31$. The only pure local sum at any of the 76 split primes through 1000 is $G_3(5)=31$. The result imposes no bound on $r$, $A$, $B$, or the bases of $n$.

## The smaller prime must occur alone at some base

Every local sum is a repunit $G_\ell(p)=1+p+\cdots+p^{\ell-1}$ of prime length $\ell$. A sum containing both $q$ and $r$ has length $q$, satisfies $p\equiv1\pmod q$, and requires $r\equiv1\pmod q$. These facts follow from primitive divisors and $\gcd(q-1,r-1)\mid4$. [Common-modulus and order argument](mixed_common_modulus.md)

If every occurrence of $q$ is in a mixed sum, at least one mixed sum exists. The base of each such sum satisfies $p^{\ell-1}\equiv1\pmod q$. Every other local sum is a power of $r$ and is therefore $1\pmod q$. For such a sum the identity
\[
   (p-1)G_\ell(p)=p^\ell-1
\]
gives $p^\ell\equiv p\pmod q$. Since $q\mid 2n+3$ and $3\nmid n$, we have $q\nmid n$, so cancellation gives $p^{\ell-1}\equiv1\pmod q$ here as well. Multiplying gives $n\equiv1\pmod q$, and hence $q\mid5$. Thus for $q>5$ there must be a local sum $G_\ell(p)=q^j$.

## Screening the pure sums

The splitting condition gives $q\equiv1,5,7,11\pmod{24}$. The primitive-divisor theorem gives $\ell\mid q-1$ for a pure sum $G_\ell(p)=q^j$. Ljunggren's theorem makes $j$ odd since the only positive-base square repunit at odd length is $G_5(3)=11^2$, and $p\ge5$. At length three the Nagell–Ljunggren result excludes every $j>1$ at a prime base because its only perfect-power exception is $G_3(18)=7^3$. For $j=1$ at length three, $p^2<q$ makes the search finite. [Splitting condition](mixed_lengths.md) · [Theorem NL(i) and (ii)](https://doi.org/10.7146/math.scand.a-15038)

Since $p^2\equiv1\pmod{24}$ and the unit group modulo 24 has exponent two, an odd $j$ requires
\[
   q\equiv G_\ell(p)\equiv 1+\frac{\ell-1}{2}(1+p)\pmod{24}.
\]
For $q=11$ the only length is $5$, whose repunit is $1$ or $5$ modulo 8, whereas $11^j\equiv3\pmod8$. For $q=29$ and $53$ the only lengths are $7$ and $13$, respectively. Both lengths are $1\pmod3$, so their repunits are $1\pmod3$ for any base while $29^j$ and $53^j$ are $2\pmod3$. At $q=59$ the sole length is $29$, whose repunit is $1$ or $5$ modulo 8, whereas $59^j\equiv3\pmod8$. Each of these four sectors is therefore excluded for all exponents.

The remaining pairs $(q,\ell)$ are screened with primes through 1000 and the moduli $2^8,3^5,5^3,7^3,11^2,13^2,17^2,19^2$. The checker first tests every prime base $5\le p\le1000$ directly. Each prime divisor of any wheel modulus is at most 1000, so any further base is a unit at every modulus. For each modulus $m$ coprime to $q$, it computes all values $G_\ell(x)\pmod m$ at unit residues $x$. It retains precisely the odd exponent residues $j$ modulo $\operatorname{lcm}(2,\operatorname{ord}_m(q))$ whose $q^j$ occurs among those values. A pair is excluded when one modulus has an empty exponent set or two moduli have disjoint exponent sets after projection to the gcd of their periods. For instance, at $(101,5)$ modulus 11 requires $j\equiv7,9\pmod{10}$ while modulus 31 requires $j\equiv1,3,5\pmod{10}$. This test covers every positive odd exponent. [Exact replay](mixed_twenty_nine_local.py)

The only exact pure sum found at a prime base through 1000 is $G_3(5)=31$. This handles every case with $j=1$ because $p^2<q$. The following pairs survive the residue test and the length-three theorem.

| Smaller prime $q$ | Eligible lengths |
| ---: | :--- |
| 31 | 3 |
| 127 | 7 |
| 457 | 19 |
| 463 | 7, 11 |
| 631 | 7 |
| 683 | 11 |
| 827 | 59 |
| 941 | 5 |
| 967 | 7, 23 |
| 991 | 11 |

## The length-59 equation at 827

Bugeaud and Mihăilescu's Theorem 1 requires length at least 29 for a nonexceptional proper perfect power at prime length. The table leaves only $G_{59}(p)=827^j$ with $j>1$. Choose any prime $t\mid j$ and view the right side as $(827^{j/t})^t$. By Lemma 4,
\[
  t<58^2,\qquad p<2t^{10\cdot59^2\cdot58}.
\]
Since $58^2<2^{12}$, $G_{59}(p)<2p^{58}$, and $827^{10}>2^{96}$, we have
\[
  827^j < 2^{1+58(1+12\cdot10\cdot59^2\cdot58)} < 827^{150000000}.
\]
Lemma 3 gives $p\ge10^6$, so $p$ is a unit at all tested primes, whose maximum is 4441. The replay enumerates the 75 million odd exponents below $150000000$ by bit positions and intersects the allowed exponent classes at 23 primes. The result is empty. A separate calculation that tested each odd exponent against the same residue sets individually also returned zero. [Theorem 1 and Lemmas 3–4, pp. 178–180](https://doi.org/10.7146/math.scand.a-15038) · [Exact replay](mixed_twenty_nine_local.py)
