# Recovering the Mersenne factors from a fixed cofactor

Let \(h\) be a fixed positive odd integer. Seek
\[
n=h\prod_{j=1}^k(2^{a_j}-1),\qquad
2\le a_1<\cdots<a_k,
\qquad \sigma(n)=2(n+1),
\]
where the displayed factors are primes coprime to \(h\). Write \(A=\sum_j a_j\) and \(\sigma(h)=2^v t\) with \(t\) odd. The exact target is
\[
n+1=t2^{A+v-1}.
\]
There is at most one such \(n\) for each \(h\), including \(k=0\). For \(k\ge2\), all exponents are forced successively by the signed prefixes, and the odd part \(t\) gives an unconditional stopping bound.

## Stopping bound from each selected prime

For a selected prime \(q=2^a-1\), its order of \(2\) is \(a\), since \(0<2^j-1<q\) for \(0<j<a\). Reducing the target modulo \(q\) gives
\[
t\equiv 2^r\pmod q,
\qquad 0\le r<a,
\qquad r\equiv -(A+v-1)\pmod a.
\]
The integer \(2^r\) lies in \([1,q-1]\). If \(t>1\), then \(q>t\) would give \(t=2^r\), impossible for odd \(t>1\). The value \(q=t\) would give residue zero. Consequently every selected prime satisfies \(q<t\), so every exponent satisfies \(a\le\lfloor\log_2 t\rfloor\). One may prefilter these exponents by checking that the least nonnegative residue of \(t\) modulo \(q\) is a power of two and that \(q\nmid h\). The target also forces \(\gcd(h,t)=1\), because \(h\mid n\) and \(t\mid n+1\).

If \(t=1\), then \(\sigma(h)\) is a power of two. For an odd prime power \(p^e\) exactly dividing \(h\), \(e\) must be odd because a sum of \(e+1\) odd terms would otherwise be odd and greater than one. Put \(e+1=2m\). The factorization
\[
\sigma(p^e)=(p+1)(1+p^2+\cdots+p^{2(m-1)})
\]
forces \(m=1\). If \(m>1\) is odd, the second factor is odd and greater than one. If \(m\) is even, it is divisible by \(1+p^2\), which is greater than two and is two modulo four. Hence every prime of \(h\) is itself a Mersenne prime at exponent one. For an exceptional cofactor, which excludes such prime powers, this forces \(h=1\). More generally, after absorbing the factors of \(h\), \(n\) is a product of distinct Mersenne primes. For any nonempty such product with exponent set \(J\),
\[
\frac{n}{\sigma(n)}=\prod_{a\in J}(1-2^{-a})
\ge 1-\sum_{a\in J}2^{-a}>\frac12,
\]
since \(J\) is finite and each \(a\ge2\). The case \(n=1\) also fails the target. Thus \(t=1\) yields no solutions.

## The signed prefix recurrence

Suppose \(k\ge2\), and put \(s=(-1)^k\). Then \(A+v-1>a_k\), because \(a_1\ge2\). Every factor \(2^{a_j}-1\) is \(-1\) modulo four, so \(n\equiv -1\pmod4\) determines the unique sign \(s\) from \(s h\equiv-1\pmod4\). For a prefix that has fixed \(a_1,\ldots,a_i\), with \(i<k\), put
\[
X_i=s h\prod_{j=1}^i(1-2^{a_j}).
\]
Writing \(a=a_{i+1}\), each factor \(1-2^{a_j}\) with \(j>i+1\) is one modulo \(2^{a+1}\). Therefore
\[
0\equiv n+1\equiv X_i+1-2^a X_i\pmod{2^{a+1}}.
\]
Since \(X_i\) is odd, this is equivalent to \(\nu_2(X_i+1)=a\). In particular, a valuation larger than \(a\) cannot be repaired by subsequent factors. Since the case \(h=1\) was excluded above, \(X_i+1\ne0\) at every prefix.

An exact algorithm first checks \(k=0\) against the target. For \(k=1\), rearrangement gives
\[
2^{a-1}(2h-\sigma(h))=h-1.
\]
For \(h>1\), test whether the positive quotient \((h-1)/(2h-\sigma(h))\) is an integer power of two giving an admissible \(a\ge2\). For \(k\ge2\), choose the sign modulo four, start at \(X_0=s h\), and iterate \(a=\nu_2(X_i+1)\) and \(X_{i+1}=X_i(1-2^a)\). Stop at the first valuation that fails to give a strictly increasing admissible exponent, including the bound from \(t\). At each prefix of length at least two with parity \(s\), test the exact target using the accumulated exponent sum. The algorithm has at most \(\lfloor\log_2 t\rfloor-1\) accepted successor steps and uses no primality assumptions about undiscovered Mersenne numbers.

## Uniqueness across all lengths

For \(h\ge3\), the target is \(F(J)=\sigma(h)/2\) for
\[
F(J)=\frac{h\prod_{b\in J}(2^b-1)+1}{2^{\sum_{b\in J}b}}.
\]
In fact \(F\) is injective on finite sets of eligible exponents. Suppose two sets first differ at \(a\). Let \(m\) be \(h\) times the common prefix product and \(L\) its exponent sum. For the set \(J\) containing \(a\),
\[
2^L F(J)\le m(1-2^{-a})+2^{-a}=m-(m-1)2^{-a}.
\]
For the set \(J'\) omitting \(a\), the finite product inequality and the positive reciprocal term give
\[
2^L F(J')>m\left(1-\sum_{b>a,\ b\ \mathrm{prime}}2^{-b}\right)
\ge m-\frac{2m}{3}2^{-a}.
\]
Indeed, each eligible exponent is prime. If \(a=2\), summing over all odd \(b\ge3\) gives \((2/3)2^{-a}\). If \(a\) is odd, summing over all odd \(b\ge a+2\) gives \((1/3)2^{-a}\). Since \(m\ge3\), \(m-1\ge2m/3\), so \(F(J)<F(J')\). This proves uniqueness even when one set is empty. The bounds and recurrence concern a fixed \(h\); they impose no bound on the exceptional cofactor itself.
