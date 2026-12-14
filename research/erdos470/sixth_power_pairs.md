# Excess two excludes a sixth power of one odd prime

No odd integer $n$ satisfies $\sigma(n)=2(n+1)$ and $\operatorname{oddpart}(n+1)=q^6$ for an odd prime $q$. The five-exception lower bound gives five or six exceptional prime powers, each with local divisor-sum odd part $q$ or $q^2$. Every other prime is Mersenne and occurs to exponent one. [Five-exception lower bound](excess_two_four_complete.md)

## The two smallest exceptional bases

Write $p<r$ for the two smallest exceptional bases. Bound the exponent-one Mersenne contribution by
\[
 M_1=\frac{8192}{8191}\prod_{s\in\{3,7,31,127,8191\}}\frac{s+1}{s}.
\]
At a Mersenne exceptional base $s$, charge the upgrade $U(s)=s^2/(s^2-1)$ to account for saturation beyond its exponent-one contribution. At any other exceptional base charge $U(s)=s/(s-1)$. Each $U(s)$ is at most $s/(s-1)$ and at most $5/4$. Exact rational comparisons give
\[
 M_1(27/26)^6\le2,\qquad M_1(5/4)(559/558)^5\le2.
\]
Therefore $p<27$ and $r<559$. For each pair in this rectangle, multiply $M_1U(p)U(r)$ by the four largest upgrades at distinct larger primes. The replay evaluates larger primes below 1000 explicitly and supplies four copies of $1000/999$ for possible larger bases. An upper bound greater than two retains 117 pairs, including the 96 in the fifth-power case. The largest base in these pairs is 541, and the largest Mersenne base is 127. [Mersenne estimate](prime_power_smooth_excess_two.md) · [Fifth-power pairs](fifth_power_pairs.md) · [Exact saturation replay](sixth_power_pairs.py)

## Local divisor sums at the two bases

Since $n$ is odd and $\sigma(n)=2(n+1)$, one has $\gcd(n,\sigma(n))=1$, so the single-prime-support exclusion rules out every $q<10{,}000$. Its exponent classification gives only exponents one and three among odd exponents, with the cubic base necessarily Mersenne. At exponent one an exceptional base $s$ has $q\le(s+1)/2$, which gives $q\le271$ for the retained pairs. At exponent three one has $q\le(s^2+1)/2$, which gives $q\le8065$. Both smallest exceptional exponents must therefore be even, with full local divisor sums $G_u(p)$ and $G_v(r)$ at odd prime lengths $u,v$. [Single-prime support classification and small-prime bound](smooth_divisor_sums.md)

If either local divisor sum is $q^2$, Ljunggren's square-repunit theorem gives only $G_5(3)=11^2$ at odd length. The other positive square solution has length four. The odd-length square has $q=11$, already covered by the small-prime exclusion. Thus both local divisor sums equal $q$. [Bugeaud and Mihăilescu, Theorem NL(i)](https://doi.org/10.7146/math.scand.a-15038)

## Exhaustion of the common repunits

For every retained pair, the periodic congruence replay tests the equation
\[
 (r-1)p^u-(p-1)r^v=r-p
\]
at the periods below. At a period $W$, it uses the prime powers whose Euler totients divide $W$. On these factors a unit power is determined by the exponent modulo $W$. A nonunit power vanishes above the largest such prime-power exponent, which is at most the bit length of $W$. The replay checks prime lengths through that bit length and all prime divisors of $W$ exactly before enumerating residues coprime to $W$. It also imposes the exponent congruences from the equation modulo powers of $p$ and $r$ by computing discrete logarithms. A disjointness check on the resulting residues excludes the pair for all prime lengths. [Periodic congruence checker](repunit_pair_wheel.py)

| Period | Remaining pairs |
|---:|---:|
| 360 | 33 |
| 1800 | 9 |
| 12600 | 6 |
| 27720 | 3 |
| 65520 | 2 |
| 646 | 1 |
| 1012 | 0 |

The final two periods exclude $(17,19)$ and $(11,23)$, respectively. Reproduce the full replay with `python3 research/erdos470/sixth_power_pairs.py`. The script asserts that the remaining list is empty. [Exact replay](sixth_power_pairs.py)

The separate PARI/GP checker also closed all 21 new pairs. It ran 21 direct length-three checks, excluded 70 cubic cases by modular screening, and solved the 14 remaining cubics with certification. Each cubic returned only the point $(1,1)$, which gives lengths one. The GP replay used a 128 MB stack for the final nine pairs. [Certified cubic checker](repunit_pair_thue.py)
