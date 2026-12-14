# Twin-prime Pell indices with at most three distinct prime divisors

Let $x_n=((\sqrt3+\sqrt2)^n-(\sqrt3-\sqrt2)^n)/(2\sqrt2)$ at positive odd index $n$. If $n$ has at most three distinct prime divisors, of arbitrary multiplicities, then
\[
 \frac{\sigma(x_n^2)}{x_n^2}<\sqrt3<\frac{97}{50}.
\]
Thus none of these indices supplies a $k=1$ twin-prime excess-two solution. Every index support of size at most three is covered. [Required ratio](twin_pell_excess_two.md) · [Exact certificate](twin_few_index.py)

## A uniform bound by rank

For every prime $r\mid x_n$, its exact rank $d>1$ divides $n$, it divides $x_d$, and $r\equiv\pm1\pmod{2d}$ and $r\equiv\pm1\pmod{12}$. The rank is the order of $\beta=5+2\sqrt6$ in characteristic $r$. These facts follow from the norm equation and Frobenius. As $x_d<\alpha^d$ for $\alpha=\sqrt3+\sqrt2$ and each such prime is at least $2d-1>\alpha$, there are at most $d$ distinct primes at rank $d$. Pairing the allowed integers $2kd-1,2kd+1$ gives
\[
 \sum_{r\text{ of rank }d}\frac1{r-1}
 \le \sum_{k=1}^{\lceil d/2\rceil}\frac1{kd-1}
 \le \frac{1+\log d}{d-1}.
\]
Each local logarithmic divisor-sum contribution is less than $\log(r/(r-1))<1/(r-1)$. It therefore suffices to bound the reciprocal sum over all ranks dividing the index. [Rank proof](twin_prime_index.md)

## Ranks at most 10,000

First take $r\le10^6$. The checker enumerates the primes exactly with a sieve and computes the rank of each prime $r\equiv\pm1\pmod{12}$ in the ring $\mathbb F_r[t]/(t^2-6)$. In the split case the two components of $\beta$ are inverses, so they have the same order. Since $(3/r)=1$, Frobenius gives the initial exponent $r-(2/r)$, where $(2/r)$ is determined by $r\bmod 8$. Strip the powers of two. If the remaining odd exponent fails to give 1, the rank is even and cannot divide $n$. Otherwise remove prime factors from the exponent as long as modular powering still gives 1. The final exponent is the exact odd rank.

For each odd rank $d\le10{,}000$, group its reciprocal sum by the set of distinct primes dividing $d$. Round each reciprocal up to the next multiple of $10^{-9}$. An index supported on three primes can contain at most three singleton rank supports, three pair supports and one triple support. Summing the largest contributions in each of those three categories, even if the supports cannot occur together, gives the certified upper bound $277008643/10^9<7/25$. This also bounds indices supported on fewer primes.

Next take $r>10^6$. Since $\alpha<16/5$ and $(16/5)^{10}<10^6$, at most $d/10$ such distinct primes can occur at rank $d$. Their reciprocal contribution is at most $d/(10\cdot10^6)$. Pad the index support to three odd primes if necessary and order them as $\ell_1<\ell_2<\ell_3$. Each exponent vector $(i,j,k)$ gives
\[
 d=\ell_1^i\ell_2^j\ell_3^k\ge d_0=3^i5^j7^k.
\]
There are exactly 72 nonzero exponent vectors with $d_0\le10{,}000$. Each contributes at most $10{,}000/(10\cdot10^6)$ when its actual rank is at most $10{,}000$. Their total is bounded by $9/125$.

## Ranks above 10,000

Write $D=10{,}000$. The function $(1+\log d)/(d-1)$ decreases for $d>1$. For the 72 nonzero exponent vectors with $d_0\le D$, this bounds the possible high-rank contribution by $72(1+\log D)/(D-1)<72\cdot11/(D-1)$. For the other exponent vectors use $d\ge d_0>D$ and
\[
 \frac{1+\log d}{d-1}\le
 \frac{D}{D-1}\,
 \frac{1+(6/5)i+(5/3)j+2k}{3^i5^j7^k}.
\]
The full geometric sum in the last fraction is
\[
 \frac32\cdot\frac54\cdot\frac76
 \left(1+\frac{6/5}{2}+\frac{5/3}{4}+\frac26\right).
\]
Subtract the terms with $d_0\le D$, including the all-zero vector, to obtain the tail. The checker verifies the combined high-rank bound is less than $107/1000$. It also verifies the logarithm estimates by rational lower bounds for the corresponding exponentials.

The three reciprocal bounds add to less than $7/25+9/125+107/1000=459/1000<1/2$. Exponentiating and using $e<3$ proves the claimed ratio bound. The case $n=1$ has $x_1=1$.

Using the divisor-sum constraints and tighter estimates gives an unconditional lower bound of 27 distinct index primes within the $k=1$ construction. [Stronger certificate](twin_index_support.md)
