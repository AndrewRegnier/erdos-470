# Appending two prime powers to a unit solution

Let $35u-32\sigma(u)=1$, $A=35u$, and let $p<q$ be two distinct fresh odd primes. If $up^a q^b$ is another unit solution with $a,b>0$, then
\[
 (a,b)\in\{(1,1),(2,1),(2,2)\}.
\]
This is a uniform restriction, independent of the size and support of $u$. From the [unit-prefix recurrence](prefix_six_tree.md) we know $p>A$. Put $D=A p^a-(A-1)\sigma(p^a)=1+(p-A)\sigma(p^{a-1})$ and $B=A p^a$. The last prime satisfies
\[
 (B-Dq)\sigma(q^{b-1})=D-1 .
\]
Since $1<D<p^a$, this gives $q=\lfloor B/D\rfloor$ and $b\le a$.

For the other bound clear both geometric denominators in the original equation. With $C=A^2-A-(p-A)(q-A)$, this gives
\[
 C p^a q^b=(A-1)(p^{a+1}+q^{b+1}-1)-(p-1)(q-1)>0 .
\]
In particular $p<2A$, and $q<A+(A^2-A)/2=A(A+1)/2$ since $p-A\ge2$.

Suppose $a\ge3$. At $b=1$ the exact equation is
\[
 [(A-1)p(q+1)-A(p-1)q]p^a=(A-1)(q+1)-(p-1).
\]
The right side is positive and less than $p^3$, impossible. For $b\ge2$ we have $0<C<(A-1)(p/q^2+q/p^3)$. If $q<2p$, the sum is less than $(A-1)/p+2/p<1$. If $q\ge2p$, its first term is below $1/4$ and the second is below $(A-1)A(A+1)/(2p^3)<1/2$. This again contradicts integrality. This proves the exponent restriction.

The [exact checker](unit_two_primes.cpp) tests every admissible exponent pair and every odd $A<p<2A$ coprime to 105 at both known unit cores. It derives $q$ by one division and accepts an integer row only on the exact last-prime identity. All intermediate values fit in 128 unsigned bits: $B<4A^3$, $D<p^2<4A^2$, $q<A(A+1)/2$ for an actual solution (for arbitrary tested rows $q\le B/D\le A p/(p-A)$ when $a=1$, and $B/D\le A p/(p-A)$ when $a=2$ as well). With $A<2.72\cdot10^8$ these give ample room. The only prime row above 11 is $547,1291$, both at exponent one. Above $u=7767947$ the only integer rows after the coprimality filter have exponent pair $(1,1)$ and are rejected by primality as in the [factorization audit](prefix_six_tree.py). Neither core has any row at $(2,1)$ or $(2,2)$. Thus a further unit multiple of the larger core requires at least three new distinct primes. Unit solutions outside these divisibility chains are a separate open case.
