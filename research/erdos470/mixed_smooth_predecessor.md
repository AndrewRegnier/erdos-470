# The smaller divisor-sum prime cannot have a 23-smooth predecessor

Suppose \(n\) is odd, \(3\nmid n\), and
\(\sigma(n)=2n+3=q^A r^B\), where \(q<r\) are primes and \(A,B>0\).
Then \(q-1\) has a prime factor at least 29. This excludes all smaller primes with that predecessor condition with no cutoff on \(n\), \(r\), or the
multiplicities.

## Reducing the smooth predecessor to two primes

The case \(q=5\) is already excluded, and \(q\ge5\) because
\(\sigma(n)\) is odd and coprime to 3. Suppose all prime factors of
\(q-1\) are at most 23. The common-modulus argument gives a pure
local sum supported on \(q\) when \(q>5\). Every such sum has an
odd prime length \(\ell\mid q-1\), hence \(\ell\le23\). Theorem 1 of
Bugeaud and Mihăilescu implies that a proper perfect-power repunit has
no prime divisor of its length below 29 outside the three classical
solutions. Those exceptions have length four, base three, or
composite base 18. Thus every pure local sum supported on \(q\)
has cost one. At such a base \(p\), \(G_\ell(p)=q\equiv1\pmod p\),
so \(p\mid q-1\) and \(p\le23\).
[Exclusion at five](mixed_five_exclusion.md) ·
[Common-modulus argument](mixed_common_modulus.md) ·
[Published repunit theorem](https://doi.org/10.7146/math.scand.a-15038)

Check the seven bases \(5,7,11,13,17,19,23\) and eight prime lengths
\(3,5,7,11,13,17,19,23\). Testing the necessary split-prime classes
modulo 24 and stripping the primes up to 23 from \(G_\ell(p)-1\)
leaves exactly the following three rows.

| Base | Length | Repunit | Primality |
| ---: | ---: | ---: | --- |
| 5 | 3 | 31 | Prime |
| 13 | 5 | 30,941 | Prime |
| 23 | 3 | 553 | \(7\cdot79\) |

The first is already excluded. At \(q=30{,}941\), every pure \(q\)
sum has cost one. If a mixed sum occurred, the product \(P\) of
the pure \(q\) bases would satisfy \(q\mid 3P+2\) and
\(2P\mid q-1\), forcing \(q=5\). Thus there are no mixed sums.
The unique pure \(q\) base and length give \(13^4\parallel n\)
and \(A=1\). Every other local sum is a pure \(r\)-power.
[Exclusion at 31](mixed_thirty_one.md) ·
[Checked mixed-sum product lemma](MixedSupportCost.lean)

## The pure \(r\) bases

Write \(G_\ell(p)=r^j\) at each pure \(r\) base. The
square-repunit theorem makes \(j\) odd. Reduction modulo \(p\)
gives \(p\mid q^j-3^j\), since \(qr^B\equiv3\pmod p\) and
\(r^j\equiv1\pmod p\). The effective Nagell–Ljunggren base
bound makes \(j=1\) for \(p<10^6\). Such a prime divides
\(q-3=2\cdot31\cdot499\), so the saturated index from these
bases and \(13^4\) is at most
\((13/12)(31/30)(499/498)\).
[Published square and base bounds, Theorem NL(i) and Lemma 3](https://doi.org/10.7146/math.scand.a-15038)

We have \(r^B\equiv1\pmod{24}\), since \(q\equiv5\pmod{24}\)
and \(\sigma(n)\equiv5\pmod{24}\). The base \(p\) has odd order
modulo \(r\), so it is a quadratic residue there. Quadratic
reciprocity implies \((r/p)^B=1\), because either \(B\) is even
or \(r\equiv1\pmod4\). The congruence \(qr^B\equiv3\pmod p\)
therefore gives the character condition \((3q/p)=1\).

## Explicit multiplicity bound

The quadratic factorization of \(2x+\sqrt{-6}\), with \(n=x^2\),
and the three complex logarithms are as in the two-prime norm
argument at 5. For \(N=qr^B\) and \(B\ge2\), this gives
\[
  0<|\Lambda|<14/\sqrt N,\qquad
  \Lambda=\log\alpha_q+B\log\alpha_r-2k\log(-1),\qquad
  |2k|\le B+2.
\]
The three modified heights in the Baker–Wüstholz inequality are
at most \(21/2,\log r,8/5\), respectively. In fact
\(h_{\rm abs}(\alpha_s)\le\log s\), the principal argument
contributes at most \(\pi/2\), and \(\log q<21/2\).
Using their constant below \(10^{14}\), comparison with
the upper bound on \(|\Lambda|\) gives
\[
     B<6+\frac{168}{5}\,10^{14}\log(B+2).
\]
At \(B_0=1.35\cdot10^{17}\) the right side is below \(B_0\),
using \(\log(B_0+2)<40\). The difference \(B\) minus that side
increases thereafter, giving \(B<B_0\).
The case \(B=1\) meets the same bound.
[Norm factorization and logarithm estimates](mixed_norm_cost.md) ·
[Published theorem](https://doi.org/10.1515/crll.1993.442.19)

## Three large-base intervals

On \([10^6,10^{10}]\), the segmented sieve includes only primes
with \((3q/p)=1\). By reciprocity at \(q\equiv1\pmod4\), this means
that the sign of \((3/p)\), read modulo 12, matches that of
\((p/q)\), read from the nonzero squares modulo \(q\).
The replay found 454,974,013 primes, of which 227,491,938 meet
the character condition. Rounding each reciprocal up to an integer
multiple of \(2^{-48}\) gives their reciprocal sum at most
\[
   \frac{71855049880978}{281474976710656}<0.256.
\]
The sieve processes all odd integers in disjoint blocks, marking
multiples of the odd primes through \(10^5\) starting at their
squares. The endpoints are composite, and the log-product
correction \(\sum 1/(p(p-1))\) is at most \(10^{-6}\).
Thus the saturated product in this first interval is at most
\(\exp(0.256001)\).
[Segmented sieve](mixed_smooth_predecessor.cpp)

On \([10^{10},10^{13}]\), allow every prime. For \(t\) in this
interval, write \(\theta(t)\) as the sum of the two reduced
classes modulo 3 and the term \(\log3\). Theorem 1.2 of
Bennett, Martin, O'Bryant and Rechnitzer bounds the discrepancy
of those two classes from \(t\) by \(2t/(840\log t)\).
Partial summation uses those two classes directly, since
3 lies below the interval. The resulting saturated product is
at most \((13/10)/(1-z)\), where
\[
  z=\frac{2}{840}\left(\frac1{20^2}+\frac1{26^2}
             +\frac1{20}+\frac1{2\cdot20^2}\right)+10^{-10}.
\]
Here the first two terms bound the endpoints and the next two
bound the error integral out to infinity. The last term is the
log-product correction.
[Published progression estimates](https://doi.org/10.1215/ijm/1552442669) ·
[Partial summation derivation](split_fifteen_mertens.md)

Above \(Y=10^{13}\), use \(J=10^6\). For each odd \(j\le J\),
the product of the distinct bases with that cost divides
\(q^j-3^j\). Hence there are at most \(j\log q/\log Y\)
such bases exceeding \(Y\). The remaining costs contribute
at most \(B/J\) bases. Using \(\log Y>29\) and
\(\sum_{1\le j\le J,\ j\ \mathrm{odd}}j=(J/2)^2\), the
reciprocal mass is at most
\[
   T=\frac{(21/2)(J/2)^2}{29Y}+\frac{1.35\cdot10^{17}}{JY}
     <0.022552.
\]
This last part has saturated product at most \(1/(1-T)\).
All the factors together bound \(\sigma(n)/n\) by less than
\(1.928\), contradicting abundance.

## Exact replay

~~~sh
clang++ -std=c++17 -O3 -pthread research/erdos470/mixed_smooth_predecessor.cpp -o /tmp/mixed-smooth-predecessor
/tmp/mixed-smooth-predecessor 8
~~~

The finite preliminary scan and final rational comparisons can
also be checked directly.

~~~python
from fractions import Fraction as F
from math import factorial, isqrt

primes = (2, 3, 5, 7, 11, 13, 17, 19, 23)
survivors = []
for p in primes[2:]:
    for ell in primes[1:]:
        q = (p**ell - 1)//(p-1)
        if q % 24 not in (1, 5, 7, 11):
            continue
        remaining = q-1
        for l in primes:
            while remaining % l == 0:
                remaining //= l
        if remaining == 1:
            is_prime = all(q % d for d in range(2, isqrt(q)+1))
            survivors.append((p, ell, q, is_prime))
assert survivors == [(5, 3, 31, True), (13, 5, 30941, True), (23, 3, 553, False)]
assert all(499 % d for d in range(2, isqrt(499)+1))
assert 30941-3 == 2*31*499

assert sum(F(21, 2)**k/factorial(k) for k in range(18)) > 30941
assert sum(F(40)**k/factorial(k) for k in range(65)) > 135*10**15+2
assert sum(F(9, 4)**k/factorial(k) for k in range(18)) < 10
# Upper bound for exp(9/4), using a geometric majorant after term 18.
a = F(9, 4)
assert sum(a**k/factorial(k) for k in range(18)) + a**18/factorial(18)/(1-a/19) < 10
assert 13*F(9,4) > 29

assert F(71855049880978, 2**48) < F(256, 1000)
v = F(256, 1000) + F(1, 10**6)
ev = sum(v**i/factorial(i) for i in range(6)) + v**6/factorial(6)/(1-v/7)
z = F(2,840)*(F(1,20**2)+F(1,26**2)+F(1,20)+F(1,2*20**2)) + F(1,10**10)
T = F(21,2)*F(500000**2,29*10**13) + F(135*10**15,10**19)
assert T < F(22552, 10**6)
assert F(13,12)*F(31,30)*F(499,498)*ev*F(13,10)/((1-z)*(1-T)) < F(1928,1000)
~~~
