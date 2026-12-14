# Multiplicative orders at the resonance $e=2\,\operatorname{oddpart}(\sigma(n))$

Let $n$ be odd, write $\sigma(n)=2^{B+1}t$ with $t$ odd, and suppose its excess is $e=\sigma(n)-2n=2t$. Then $B\ge1$ and
\[
 n=t(2^B-1).
\]
These hypotheses apply in particular if $n$ is odd weird at this resonance. The order argument only uses the stated equation and the divisor-sum factorization.

For a prime length $\ell$, write $M_\ell=2^\ell-1$. Call $\ell$ eligible if $M_\ell$ is prime, $M_\ell\parallel n$, and $M_\ell\nmid t$. If $h$ lengths are eligible, at least
\[
 2^h-h-1
\]
distinct non-Mersenne primes divide $n$. Each supplies an odd factor of a distinct local divisor sum, so
\[
 2^h-h-1\le\Omega(t)
 \qquad\text{and}\qquad
 e\ge2\cdot3^{\,2^h-h-1}.
\]

## The eligible orders and their count

The order of 2 modulo a Mersenne prime $M_\ell$ is $\ell$. It divides $\ell$, and no smaller positive power can give residue 1 because $0<2^i-1<M_\ell$ for $1\le i<\ell$. Eligibility places $M_\ell$ in $2^B-1$, hence $\ell\mid B$.

The order-six exception does not reduce the count. If lengths 2 and 3 were both eligible, then $6\mid B$, so $9\mid 2^B-1$ from $2^6-1=63$. This contradicts eligibility at length 2, which requires $3\parallel n$. More generally, lifting the exponent at any eligible $M_\ell$ gives
\[
 v_{M_\ell}(2^B-1)=1+v_{M_\ell}(B/\ell).
\]
Thus $M_\ell\nmid B$ for an eligible $\ell$, and the two lengths $\ell$ and $M_\ell$ cannot both be eligible.

For every subset of at least two eligible lengths, take its squarefree product $j$. These $2^h-h-1$ products are distinct composite divisors of $B$, and none is 6. The order result below supplies a prime $r_j$ with $\operatorname{ord}_{r_j}(2)=j$. Then $r_j\mid 2^B-1$, so $r_j\mid n$. Distinct orders give distinct primes. None is Mersenne, since a Mersenne prime always has prime order for the base 2.

A non-Mersenne prime is exceptional at any positive exponent. More explicitly, if an odd prime power has power-of-two divisor sum, its geometric length has no odd prime factor, since this would give an odd geometric divisor greater than one. Its length is also not divisible by four, since the sum would then contain the factor $p^2+1$ with nontrivial odd part. Its length is therefore two, and its base is Mersenne. Thus each of the forced non-Mersenne primes supplies at least one odd factor to $t$, counted with multiplicity.

The same argument counts all composite orders dividing $B$, including nonsquarefree orders, and gives the potentially stronger bound
\[
 \#\{r:r\mid n,\ r\ {\rm prime\ and\ non\!-\!Mersenne}\}
 \ \ge\ \tau(B)-1-\omega(B)-\mathbf1_{6\mid B}.
\]
There is an additional contribution at prime orders $\ell\mid B$ for which $M_\ell$ is composite. Every prime factor of $M_\ell$ has order $\ell$ and is non-Mersenne. In this case there are at least two different such factors. If $M_\ell=q^d$ were a proper prime power, its residue 3 modulo 4 would force $d$ odd. For odd $d>1$, the quotient $(q^d+1)/(q+1)$ would then be an odd integer greater than one dividing $2^\ell$. Consequently each such prime order contributes at least two more distinct non-Mersenne primes.

Let $c(B)$ count the prime divisors $\ell$ of $B$ for which $M_\ell$ is composite. Among the other $\omega(B)-c(B)$ prime orders, exactly $h$ are eligible. Each of the rest has $M_\ell\mid2^B-1$ with $v_{M_\ell}(n)\ge2$, since either $M_\ell\mid t$ or the exponent-one condition fails. These Mersenne bases are also exceptional. Thus the stronger count of exceptional bases gives
\[
 \Omega(t)\ge \tau(B)-1+c(B)-h-\mathbf1_{6\mid B}.
\]

## An elementary proof of the order result

The base-2 case of the Bang–Zsigmondy theorem states that for every integer $j>1$ except 6 some prime has exact order $j$ for the base 2. In this case it also follows directly from the cyclotomic factor $\Phi_j(2)$.

For an odd prime $r\mid\Phi_j(2)$, put $d=\operatorname{ord}_r(2)$. Then $d\mid j$ since $\Phi_j(2)\mid2^j-1$. Suppose $d<j$ and put $m=j/d>1$. The cyclotomic product and Möbius inversion give
\[
 v_r(\Phi_j(2))
   =\sum_{s\mid m}\mu(m/s)\,v_r(2^{ds}-1)
   =\sum_{s\mid m}\mu(m/s)\,v_r(s).
\]
Only divisors of $j$ that are multiples of $d$ contribute to the first sum. In the second equality, lifting the exponent contributes $v_r(2^d-1)+v_r(s)$, and the constant term cancels because $m>1$. The last sum is 1 when $m$ is a positive power of $r$ and 0 otherwise. Indeed $v_r(s)=\sum_{i\ge1}\mathbf1_{r^i\mid s}$, and for each $r^i\mid m$ the sum of $\mu(m/s)$ over $r^i\mid s\mid m$ is 1 exactly when $m=r^i$. Hence a nonprimitive prime divisor of $\Phi_j(2)$ must satisfy $j=d r^a$ with $a\ge1$, and occurs only to exponent one in $\Phi_j(2)$. Since $d\mid r-1$, this $r$ must be the largest prime factor of $j$. In particular there is at most one nonprimitive prime divisor of $\Phi_j(2)$.

It remains to show $\Phi_j(2)>P^+(j)$ for composite $j\ne6$. By the cyclotomic product,
\[
 \Phi_j(2)
 =2^{\varphi(j)}\prod_{s\mid j}(1-2^{-s})^{\mu(j/s)}
 \ge 2^{\varphi(j)}\prod_{s\ge1}(1-2^{-s})
 >2^{\varphi(j)-2}.
\]
The first three factors of the infinite product give $21/64$, and its tail is at least $1-\sum_{s\ge4}2^{-s}=7/8$, so the product is greater than $1/4$. If $P=P^+(j)\ge7$, then $\varphi(j)\ge P-1$, giving $\Phi_j(2)>2^{P-3}>P$. For $P=5$, the bound suffices when $\varphi(j)\ge8$, and the only smaller-totient composite case is $j=10$, with $\Phi_{10}(2)=11$. For $P=3$, the bound suffices when $\varphi(j)\ge4$, and the only smaller-totient composite case is $j=6$. For $P=2$, use $\Phi_{2^k}(2)=2^{2^{k-1}}+1>2$ for $k\ge2$. At $j=6$, the factorization $2^6-1=3^2\cdot7$ shows the exception directly. A prime $j$ is immediate since every divisor prime of $2^j-1$ has nontrivial order dividing $j$.

## Examples of the order count

These are factorizations of $2^B-1$ illustrating the arithmetic bounds. The resonance condition on the full divisor sum of $n$ is a further requirement.

- At $B=10$, $2^{10}-1=3\cdot11\cdot31$. If $t$ is coprime to 3 and 31, the eligible lengths are 2 and 5, and the non-Mersenne prime 11 has the sole forced composite order 10. At $B=15$, the analogous identity $2^{15}-1=7\cdot31\cdot151$ has the sole forced composite order 15. Thus the one-prime requirement for two eligible lengths can be exact in $2^B-1$.
- At $B=30$, $2^{30}-1=3^2\cdot7\cdot11\cdot31\cdot151\cdot331$. The three non-Mersenne primes have orders 10, 15 and 30. Order 6 is absent, and length 2 is ineligible because the base 3 appears squared. The all-composite-divisor bound is exact here.
- At $B=70$, the possible eligible lengths 2, 5 and 7 yield four required orders $10,14,35,70$. The primes 11 and 43 have orders 10 and 14, while $\Phi_{35}(2)=71\cdot122921$ and $\Phi_{70}(2)=281\cdot86171$ each give two primes of their corresponding order. The order count is a lower bound on the prime count since a single order can have several prime realizations.
