# A global lower bound on the odd part of the divisor sum at small excess

Let $n$ be odd and weird, let $e=σ(n)-2n$, and let $t$ be the odd part of $σ(n)$. With $L=\lceil\log_2(2et)\rceil$ one has
\[
 \log_2 n\ \le\ 12L^2+33L+8 .
\]
There is no restriction on primitivity, prime support, or exponents. Thus at each fixed positive excess, $t\ge 2^{c\sqrt{\log_2 n}}$ for an absolute $c>0$ and all sufficiently large $n$ depending on the excess. In particular, for the excess-two witness problem this bound involves just $n$ and the odd part of $n+1$. The proof permits substitution of a better estimate for the total of the relevant dyadic exponents at any particular $t$.

If $e$ is odd, $σ(n)=t$ and $n<t$. If $4\mid e$ then $σ(n)=2t$ and $n=t-e/2$. Otherwise put $e=2d$ with $d$ odd and $n+d=t2^B$. If $B≤1$ the claimed bound is immediate. Below take $B≥2$.

Write $H$ for the product of the exact prime powers of exponent at least two. The higher-power lemma gives $H≤t^3$, hence $v_2(σ(H))≤6L$ since $σ(H)≤H^2$. Each remaining prime $p$ has exponent one. Write $p+1=c2^a$ with $c$ odd and $a≥1$. The product of these $c$ divides $t$. We have
\[
 B=v_2(σ(H))-1+\sum_p a.
\]
[Higher-power lemma](HigherPowerOddPart.lean)

**Non-Mersenne primes.** For $c>1$ put $B=qa+j$, $0≤j<a$, and $u=dc^q$. Reducing $t2^B=n+d$ modulo $p$ and multiplying by $c^q$ gives $t2^j\equiv u\pmod p$. If either $t$ or $u$ is at least $p$ then $p≤tu$. For $0<j<a$ with both reduced, multiply by $c2^{a-j}$ to get the inverse rotation. Both shifted terms are even, while the reduced residues are odd. They must therefore both be at least $p+1$. Multiplying and cancelling $c2^a=p+1$ gives $p+1≤tu$. If $j=0$ and $t≠u$, the nonzero difference is divisible by $p$, so $p≤tu$ again. [Kernel-checked scaled rotation](MersenneRotation.lean)

At every prime covered by these alternatives, $p+1≤2tdc^q$. Taking base-two logarithms, with $w=\log_2 c$, gives
\[
 a≤L+\frac{B}{a}w,\qquad a≤L+\sqrt{Bw}.
\]
There are at most $L$ primes with $c>1$, and their $w$ sum to at most $L$. Cauchy–Schwarz therefore bounds the sum of these ordinary $a$ by $L^2+L\sqrt B$.

The exceptional equality $j=0,\ t=dc^q$ gives $n/d+1=(p+1)^q$. Here $q≥1$ because $B>0$. For a non-Mersenne prime $p$, the integer $p+1$ cannot be a proper perfect power. Indeed, if $p+1=z^k$ with $k≥2$ then $z-1$ divides $p$, forcing $z=2$ and $p$ Mersenne. Every positive integer greater than one has a unique primitive perfect-power base, obtained by dividing the exponents in its prime factorization by their gcd. Hence at most one non-Mersenne prime $p$ can yield this equality. [Kernel-checked uniqueness](PrimeSuccessorPowers.lean) If $q=1$ then $n=dp$. As $p$ has exact exponent one, $p\nmid d$ and $σ(n)=(p+1)σ(d)=2d(p+1)$ makes $d$ perfect. Its proper-divisor representation scales to $n$, contradicting weirdness. Thus any such equality consumes $a≤B/2$.

**Mersenne primes.** If $t≠d$, the ordinary rotation bound gives $2^a≤\max(td,d+1)$ at every exponent-one Mersenne prime. Their lengths $a$ are distinct positive integers at most $L$, with sum at most $L^2$. If $t=d$ then the exceptional equality above is impossible for $c>1$ and $q≥1$. Each selected Mersenne prime dividing $d$ has $a≤1+\log_2 p$, so these lengths sum to at most $2L$. The remaining selected Mersenne primes divide $n/d=2^B-1$, hence their lengths are distinct primes dividing $B$. For composite $B$ their sum is at most $B/2+2$. For prime $B$ the only possible length is $B$ itself; presence of $p=2^B-1$ again gives $n=dp$ with a perfect proper divisor. [Single rotation](fixed_core_excess_window.md) · [Kernel-checked divisor budget](MersenneOrderBudget.lean)

In either case the combined allowance for the Mersenne primes and the single exceptional non-Mersenne equality is at most $B/2+L^2+2L+2$. Adding the other terms gives
\[
 B≤B/2+2L^2+L\sqrt B+8L+2 .
\]
Using $L\sqrt B≤B/4+L^2$ and $\log_2 n≤B+L$ finishes the proof.

The integer budget assembly also passes the kernel. Its local Cauchy–Schwarz statement uses natural-number weights; the application above uses real logarithms and remains an ordinary proof. [Integer budget](OddPartSizeBudget.lean)

The global bound and assembly are ordinary mathematics. The linked modular rotation, order budget, and individual higher-power estimate have separate Lean proofs. At excess two, the [inverse search](oddpart_inverse.md) enumerates the finite candidates for an individual $t$ more efficiently than using the displayed size bound.

At excess two, the exact-power exception yields a specific witness construction. At length two it recovers the prime-neighbor deficiency equation. At every odd prime length the odd part of the predecessor prime's successor must have at least 91 prime factors with multiplicity. [Successor power reduction](successor_power_orders.md)
