# Pell constraints for a twin-prime square core

Let \(p,q=p+2>5\) be twin primes and let \(x\) be coprime to \(pq\). Suppose \(n=pqx^2\) has divisor-sum excess two. Set
\[
A=\frac{q^2-1}{2},\qquad c=2q-1,\qquad S=\sigma(x^2),\qquad d=2x^2-S.
\]

The twin-prime restrictions give \(q\equiv1\pmod{24}\). Since \(3\mid q-1\), the equation \(AS=pqx^2+1\) gives \(3\nmid x\). The factor \(8\mid A\) forces \(x\) odd, so \(S\) and \(d\) are odd. Multiplying out gives \(Ad=cx^2-1>0\) and \(8A+3=c(c+2)\). It follows that
\[
3d-8=c\bigl((c+2)d-8x^2\bigr).
\]
Write \(k=(3d-8)/c\). Since \(d\ge1\) and \(c>5\), \(k\ge0\). Reducing \(3d-8=ck\) modulo two and three gives \(k\equiv1\pmod 6\). Substitution gives
\[
6x^2=kq^2+4q+2-k,\qquad
(kq+2)^2-6kx^2=(k-1)^2+3,\qquad
S=2x^2-\frac{8+k(2q-1)}{3}.
\]
The first and third equations are proved in Lean. The coefficient \(6k\) has odd valuation at two, so the middle equation is a generalized Pell equation with nonsquare coefficient.

## Local conditions at the primes of the square root

For every \(m\mid x\), the Pell equation makes \((k-1)^2+3\) a square modulo \(m^2\). In particular, for each prime \(r\mid x\), either the norm is a nonzero quadratic residue modulo \(r\), or \(r^2\) divides the norm. The condition modulo \(m^2\) is proved in Lean.

There is also an exact test using the divisor sum. For a Pell solution with \(q,q-2\) twin primes, \(q\equiv1\pmod{24}\), \(k\equiv1\pmod6\), \(\gcd(x,pq)=1\), and \(x^2<S<2x^2\), test every exact prime power \(r^e\parallel x\) by
\[
A\prod_{\substack{t^a\parallel x\\t\ne r}}\sigma(t^{2a})
 \equiv 1-r\pmod{r^{2e}}.
\]
Since \((1-r)\sigma(r^{2e})=1-r^{2e+1}\), these conditions together are equivalent to \(AS\equiv1\pmod{x^2}\). The Pell solution supplies an integer \(S_0=2x^2-(8+kc)/3\) with \(AS_0=pqx^2+1\). Thus \(A\) is invertible modulo \(x^2\) and \(S\equiv S_0\pmod{x^2}\). For \(q\ge73\) and \(x>1\), the equation for \(AS_0\) implies \(x^2<S_0<2x^2\). The common interval has length \(x^2\), hence \(S=S_0\).

For \(k=1\), the norm is \(3\), so all primes of \(x\) are \(1\) or \(11\) modulo \(12\). The smallest possible \(q\) is at least \(73\). It follows that
\[
\frac{\sigma(x^2)}{x^2}
>2-\frac{4q-2}{q^2-1}>\frac{97}{50}.
\]
The product of \(r/(r-1)\) over the first 480 eligible primes is less than \(97/50\). Thus at least 481 distinct primes divide \(x\). The 481st eligible prime is \(7643\) and their product exceeds \(10^{1633}\). The two finite comparisons can be verified with integer arithmetic.

~~~python
from math import isqrt, prod

primes = [
    r for r in range(11, 7644, 2)
    if r % 12 in (1, 11) and all(r % j for j in range(2, isqrt(r) + 1))
]
assert len(primes) == 481
assert 50 * prod(primes[:-1]) < 97 * prod(r - 1 for r in primes[:-1])
assert prod(primes) > 10**1633
~~~

For every \(k\), \(q=x=1\) solves the Pell equation. Multiplying \((k+2)+\sqrt{6k}\) by a positive power of the fundamental unit congruent to \(1\) modulo \(kM\) gives arbitrarily large solutions \(q\equiv x\equiv1\pmod M\). No finite set of trial primes covers this orbit by divisibility of \(q\), \(q-2\), or \(x\).

## Bounded search

The checker enumerates the generalized Pell solution classes using SymPy and advances each distinct positive orbit by the fundamental unit. It checks twin primality and compares the exact divisor sum using the verified prime factorization of \(x\). A direct scan over \(k\le201,\ q\le10^4\) reproduced the Pell enumeration before the primality and coprimality tests.

~~~sh
python3 research/erdos470/twin_pell_excess_two.py 10000 1000000000000000000000000000000
~~~

With SymPy 1.14 and python-flint, the run checked 1,667 parameters, 7,484 Pell orbits, and 103 coprime twin-prime candidates. None had excess two in the tested range.

The [rank-of-apparition bound](twin_few_index.md) now excludes every $k=1$ Pell index with at most three distinct prime divisors, uniformly over their powers.

The [divisor-sum quartic](twin_divisor_quartic.md) restricts all local divisor sums, yielding a sparse-tail theorem at fixed k and forced index powers at k=1.

Combining these constraints with the rank estimates raises the necessary number of distinct index primes to 27. [Proof and replay](twin_index_support.md)
