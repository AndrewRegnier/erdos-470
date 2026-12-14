# An explicit roughness cutoff for kernel 219

Let $M$ be an odd deficient integer of squarefree kernel 219. Suppose
$n=M\prod q^a$ with fresh distinct primes, each $a>0$ even and $a\equiv2\pmod3$. If every $q>P\ge e^{800}$ and
\[
 \frac{4e^{60}}{\sqrt{\log P}} < \log\frac{2M}{\sigma(M)},
\]
then $\sigma(n)\ne2n+2$. In particular $P=\exp(\exp(130))$ suffices at $M=219$. The number of distinct tail primes and their exponents are unbounded. The size of the cutoff reflects elementary constants in a sieve estimate. [General sieve and local argument](split_tail_sieve.md)

Here are explicit bounds to verify the claim. In the sieve for the order $h=3$, omit the primes 3 and 73. The discriminant is $-219=-3\cdot73$. A tester is a prime $r\equiv1\pmod3$ with $\chi_{-219}(r)=-1$. At these primes forbid zero and both residues of order three; elsewhere forbid just zero. Write $\chi_D$ for the Kronecker symbol, and extend all three characters below to be zero on nonunits modulo 219. On primes coprime to 219 the number of forbidden residues is
\[
 \nu(r)=\tfrac32+\tfrac12\chi_{-3}(r)-\tfrac12\chi_{-219}(r)-\tfrac12\chi_{73}(r).
\]
For $u\ge e$ set $\alpha=1+1/\log u$. In each Euler logarithm the terms of degree two or higher have absolute sum at most $\sum_{n\ge2}1/[n(n-1)]=1$. Also $\zeta(\alpha)\ge1/(\alpha-1)$, and deleting primes 3 and 73 from the prime sum costs less than one. The imprimitive $L(\alpha,\chi_{-3})$ is at least $1/4$: in the primitive series every difference of the terms at $3j+1,3j+2$ is positive, and the first difference is at least $1/2$. Deleting the Euler factor at 73 loses at most half. For each of the other two characters the positive Euler product is at most $2+\log219<8$ by summing the first period absolutely and bounding the remaining series by summation by parts using the period 219 and mean zero. It follows that
\[
 \sum_{r\nmid219}\nu(r)r^{-\alpha}\ge\tfrac32(\log\log u-2)
 +\tfrac12(-\log4-1)-(\log8+1)\ge\tfrac32\log\log u-8.
\]
Products of primes in $(2^{j-1},2^j]$ divide the central binomial coefficient at $2^j$. Summing their logarithms therefore gives $\theta(t)\le3t$ for $t\ge2$, and splitting primes at $\sqrt t$ gives $\pi(t)\le10t/\log t$. Thus the terms with $r>u$ have total at most
\[
 30\alpha\int_u^\infty t^{-\alpha}\frac{dt}{\log t}
 \le 60\int_1^\infty e^{-v}\frac{dv}{v}\le60/e<23 .
\]
On the smaller primes $1/r\ge r^{-\alpha}$. In particular $\sum_{r\le u,\ r\nmid219}\nu(r)/r\ge(3/2)\log\log u-40$.

Use the Selberg denominator and weights from the general note, with $z=X^{1/8}$ and $u=z^{1/100}$. The expected logarithm of a product under the normalized Euler weights is at most $3\sum_{r\le u}(\log r)/r\le18\log u$ for $u\ge e$, by partial summation of $\theta(t)\le3t$. Therefore at least half the Euler weight lies at products at most $z$. The denominator satisfies $G(z)\ge e^{-40}(\log u)^{3/2}/2$. If $A(X)$ counts primes avoiding the two forbidden nonzero classes at every tester, the elementary weight error gives, at every $X\ge e^{800}$,
\[
 A(X)\le 2e^{40}800^{3/2} X/(\log X)^{3/2}+X^{1/2}+X^{1/8}
 \le e^{60} X/(\log X)^{3/2}.
\]
Finally $\log(q/(q-1))\le1/(q-1)\le2/q$. Partial summation bounds the logarithm of the entire saturated product over admissible $q>P$ by $2\int_P^\infty A(t)t^{-2}\,dt\le4e^{60}/\sqrt{\log P}$. At the stated example this is $4e^{-5}<0.028$, whereas $\log(438/296)>0.3$.

The conclusion uses the excess-two assumption to restrict the primes, then contradicts abundance. Without the modular restrictions, arbitrary large primes in this exponent class can produce abundance. The argument is an ordinary analytic proof with explicit constants.
