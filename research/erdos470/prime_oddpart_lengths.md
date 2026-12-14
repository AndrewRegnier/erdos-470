# Prime-power odd parts with smooth prime predecessor

There is no odd solution of \(\sigma(n)=2(n+1)\) with \(\operatorname{oddpart}(n+1)=q^h\), where \(h\ge1\), \(q\) is an odd prime, and every prime divisor of \(q-1\) is at most 43. This permits arbitrary \(h\) and arbitrarily many prime factors of \(n\). The finite comparisons use exact rational arithmetic. [Replay](prime_oddpart_lengths.py)

## Local exponent restrictions

Write \(G_d(x)=1+x+\cdots+x^{d-1}\). For every \(p^a\parallel n\), \(\operatorname{oddpart}(G_{a+1}(p))\) is a power of \(q\). Also \(p\ne q\), since \(q\mid n+1\).

Suppose \(a\) is even, and choose an odd prime \(\ell\mid a+1\). The factor \(G_\ell(p)>1\) is odd, hence equals a positive power of \(q\), and \(p^\ell\equiv1\pmod q\). If \(a+1=\ell d\) with \(d>1\), then \(G_d(p^\ell)>1\) is also a power of \(q\) and is congruent to \(d\) modulo \(q\). Thus \(q\mid d\), and \(G_q(p^\ell)\) is a divisor of that power of \(q\). Whenever \(x\equiv1\pmod q\), writing \(x=1+qu\) gives \(G_q(x)\equiv q+qu\sum_{i=0}^{q-1}i\equiv q\pmod{q^2}\). This contradicts \(G_q(p^\ell)>q\). Therefore \(a+1=\ell\). If \(p\equiv1\pmod q\), then \(q\mid\ell\) and the same valuation calculation contradicts \(G_\ell(p)>q\). It follows that \(p\) has order \(\ell\) modulo \(q\), so \(\ell\mid q-1\).

If \(a\) is odd and an odd prime \(\ell\) divides \(a+1\), then both \(G_\ell(p)\) and \(G_\ell(-p)=(p^\ell+1)/(p+1)\) divide \(G_{a+1}(p)\). They are odd, greater than one, and coprime because they divide \(p^\ell-1\) and \(p^\ell+1\), respectively. This is incompatible with a power of \(q\) as the odd part. If eight divides \(a+1\), the same obstruction applies to the odd parts of \(p^2+1\) and \(p^4+1\). Each is greater than one since the even numbers are two modulo eight, and their greatest common divisor is one because \(p^4+1\equiv2\pmod{p^2+1}\). Therefore \(a=1\) or \(3\). At exponent three the odd part of \(p^2+1\) is greater than one and coprime to \(p+1\), so \(p+1\) is a power of two. Cubic factors at the Mersenne bases three and seven have odd parts 5 and 25, respectively, and hence occur only at \(q=5\).

## Uniform upper bounds on the tails

For fixed \(q,\ell\), each value \(q^j\) equals \(G_\ell(p)\) for at most one \(p\), by strict increase in \(p\). Take \(P=8192\). If some such base exceeds \(P\), let \(j_0\) be the least exponent of a value with that property. The inequalities \(p^{\ell-1}<G_\ell(p)<(p+1)^{\ell-1}\) show that a base corresponding to an exponent \(j\ge j_0+b(\ell-1)\) is larger than \(q^b(P-1)\). Each block of \(\ell-1\) consecutive exponents contains at most that many bases. The geometric series therefore bounds their reciprocal sum by \((\ell-1)q/((P-1)(q-1))\). For all even exponents at bases above \(P\), put
\[
 R_q=\frac{q}{(P-1)(q-1)}\sum_{\substack{\ell\mid q-1\\\ell\text{ odd prime}}}(\ell-1).
\]
The index contribution of those factors is at most \((1-R_q)^{-1}\), since \(I(p^a)<(1-1/p)^{-1}\) and \(\prod(1-x_i)\ge1-\sum x_i\).

An exponent-one non-Mersenne prime has successor \(p+1=2^i q^j\) with \(i,j\ge1\). The reciprocal-successor sum over the whole pool is at most \(1/(q-1)\). For \(q\ge7\) the resulting index bound is \((q-1)/(q-2)\). For \(q=3,5\), use exact factors at prime predecessors in the rectangle \(i\le8,j\le6\). The reciprocal-successor sum over its complement is at most \((2^{-8}+q^{-6}-2^{-8}q^{-6})/(q-1)\), giving the factor used in the replay.

The Mersenne bounds use \(4/3\) at three and \(8/7\) at seven before any eligible upgrades, and the saturated index \(p/(p-1)\) for each known base \(p\ge31\). A finite small even exponent can upgrade the index at three or seven. For \(q=5\), use \(40/27\) and \(400/343\) instead. Omit a known Mersenne base equal to \(q\). The Lucas–Lehmer checks give 61 as the next Mersenne exponent after the known pool through 31. For exponents \(j\ge61\), \(1/(2^j-1)\le 2^{1-j}\), so their saturated index product is bounded above by \((1-2^{-59})^{-1}\). [Mersenne pool and checks](mersenne_three_once.py)

## Finite small even exponents

For every odd prime \(p\le8192\) and odd prime \(\ell\le43\), compute \(G_\ell(p)\) and extract exact roots at prime exponents until the result is no longer a perfect power. If \(G_\ell(p)\) is a power of a prime \(q\), this process ends at \(q\). Composite outputs may be retained, preserving an upper bound. Reject it when \(\ell\nmid q-1\), when \(q-1\) has a prime divisor above 43, or when trial division finds a proper factor of \(q\). For each retained \(q\), use at every small base the maximum of the Mersenne bound and the eligible local even-exponent indices. Multiplying this by the successor-pool bound and the even-exponent tail bound may count some primes more than once and so still bounds the true index from above.

The finite replay retained eleven candidates. The largest resulting upper bound is below 1.994440, at \(q=19531\), whose small even factor is \(5^6\). The cases \(q=3,5\) have upper bounds below 1.867283 and 1.938348, respectively. For all other \(q\ge7\), there are no small even exponents to account for. Use the full Mersenne bound, \(6/5\) for the successor pool, and bound \(R_q\) by \(\frac{7}{6(P-1)}\sum_{3\le\ell\le43,\,\ell\text{ prime}}(\ell-1)\). This gives an upper bound below 1.979779. All comparisons with two use the exact fractions. Therefore the entire smooth-predecessor sector is deficient, whereas an excess-two solution would be abundant.

Run `python3 research/erdos470/prime_oddpart_lengths.py` to reproduce the finite comparisons.

This is an independent replay in a sector covered by the earlier [97-smooth predecessor theorem](smooth_divisor_sums.md). That earlier theorem also covers every prime below ten thousand, regardless of its predecessor.
