# Finiteness and spacing of weird products of consecutive primes

Only finitely many such products can be weird. The shifted-prime argument in the final section proves finiteness without a numerical cutoff. The overlap argument gives an independent restriction on the possible first crossings.

For every $\eta>0$, two distinct sufficiently large starting primes $b<b'$ of weird consecutive-prime products satisfy
\[
 b'/b>\sqrt2-\eta.
\]
In particular, through starting prime $X$ there are at most $O(\log X)$ such products. This is an ordinary proof. It permits an exceptional product at an isolated start; the original question also permits arbitrary gaps and exponents.

**The only eligible endpoint.** Take all primes from $b$ through the first prime $q$ making the squarefree product $n$ abundant. The product index is the product of $1+1/p$. There is a crossing by divergence, and at it $2<I(n)\le2(1+1/q)$. The strong prime number theorem gives $q\sim b^2$. For details, partial summation of $\pi(x)=\operatorname{Li}(x)+O(x/\log^3 x)$ gives $\sum_{p\le x}1/p=\log\log x+C+O(1/\log^2 x)$. Summing $\log(1+1/p)-1/p$, whose tail is $O(1/x)$, and exponentiating gives $\prod_{p\le x}(1+1/p)=C'\log x+O(1/\log x)$. Applied at $b$ and $q$, the crossing inequality first gives $\log q\sim 2\log b$, and then $\log q=2\log b+o(1)$. Omitting the first factor at the lower endpoint changes the estimates by $O(\log b/b)$.

Choose a full dyadic band $[P,2P)$ inside $[b,4b]$ by taking $P$ the first power of two at least $b$. Write $n=Mv$ for its band product $M$. Its prime count is asymptotic to $P/\log P$, and $T/M=(\sigma(M)-M)/M\gg1/\log P$. The proper-divisor subset sums of $M$ have a central interval of radius $R\le P^6$ and maximum gap at most $4P^2$. The lifted interval using the proper $M$ component extends through all the other primes, since $q=O(b^2)$ and the starting width exceeds $4P^2q$. The omitted proper divisors are $Ms$ with $s\mid v$, $s<v$. Each is at most $n/b$ and the initial lifted width $T\sigma(v)-2R$ exceeds $n/b$. Hence the full proper-divisor sums of $n$ contain $[R,\sigma(n)-n-R]$. The same argument holds on appending the next prime $r<2q$. [Band and lifting proofs](rough_pair_digits.md)

If $n$ is weird, its excess $e=\sigma(n)-2n$ satisfies $0<e<R=O(b^6)$: otherwise the central interval contains the excess, since $n>R$. If $n$ is pseudoperfect every later product is a multiple of a pseudoperfect number. If $n$ is weird, the next product has excess $re+\sigma(n)>R$, and therefore is pseudoperfect by the same interval. Earlier endpoints are deficient or perfect. Thus only the first abundance crossing can be weird.

**Overlap of two crossings.** It suffices to consider $1<b'/b\le\sqrt2-\eta$ for fixed $0<\eta<\sqrt2-1$. The crossing endpoints satisfy $q\sim b^2$, $q'\sim (b')^2$. In particular $b'<q$, and monotonicity gives $q'\ge q$ because the later start omits at least one prime. Write the two interval products as $AC$ and $CD$, with $A$ the removed initial segment, $C$ the common primes and $D$ the appended terminal segment (possibly one if it is empty). Their excesses $e,e'$ satisfy the integer identity
\[
 2C\bigl(A\sigma(D)-D\sigma(A)\bigr)=e'\sigma(A)-e\sigma(D).
\]
This follows by eliminating $\sigma(C)$ from the two multiplicative divisor sums. The bracket is nonzero. If $D=1$, then $A>1$ has index greater than one. Otherwise the largest prime $q'$ of $D$ divides $D\sigma(A)$ and cannot divide $A\sigma(D)$: all primes in the interval are odd, the smaller successors are strictly below $q'$, and $q'$ does not divide its own successor.

By the prime number theorem in the form $\vartheta(x)=x+o(x)$, $\log C=q+o(q)$, $\log A=O(b)=o(q)$ and $\log D=q'-q+o(q)$. The indices of both $A$ and $D$ are bounded by the indices of their full crossing products. Since $q'\le(2-c_\eta)q$ for large $b$, the two terms on the right are $o(C)$, even after multiplication by the polynomial excess bounds. The absolute value of the left is at least $2C$, a contradiction. Taking any fixed spacing factor strictly between one and $\sqrt2$ gives the claimed logarithmic count.

## The shifted-prime argument excludes all sufficiently large starts

The spacing argument above has an independent strengthening: **only finitely many products of consecutive primes can be weird**. To see this, let $x=q\sim b^2$ at a potential first crossing. Goldfeld's theorem, or Bombieri–Vinogradov followed by Brun–Titchmarsh, gives $\gg x/\log x$ primes $s\le x$ with a prime factor $r>x^{11/20}$ of $s+1$, uniformly for all sufficiently large $x$. This is a result about the plus-one shift. Both $r$ and $s$ belong to the interval $[b,q]$ for large $b$: $x^{11/20}>b+1$, and for odd $s$ the large factor is at most $(s+1)/2$. Each such $r$ accounts for at most $1+x/r$ values of $s$. There are therefore more than seven distinct receivers $r$. Each divides both $n$ and $\sigma(n)=\prod_{s\mid n,\ s\ {\rm prime}}(s+1)$, and hence divides $e$. Their product exceeds $b^7$, contradicting $0<e<R\le(2b)^6$. [Shifted-prime theorem and deduction](shifted_prime_sources.md) · [Direct graph argument and omissions](consecutive_graph_extension.md)

There are only finitely many candidate endpoints at bounded starts too. Fix a sufficiently large starting prime $b_0$. Its first abundance crossing is pseudoperfect by the result just proved. Every product beginning at a prime at most $b_0$ and ending beyond that crossing is a multiple of this fixed pseudoperfect block. The finite set left by this proof has not been exhausted; no numerical cutoff for Goldfeld's asymptotic was used.

The cancellation identity and the lower bound on the larger of the two excess-weighted divisor sums are [kernel checked](OverlapExcess.lean).
