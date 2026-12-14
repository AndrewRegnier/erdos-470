# No odd excess-three square has smaller divisor-sum prime 31

There is no odd integer \(n\) coprime to 3 with
\(\sigma(n)=2n+3=31^A r^B\), where \(r>31\) is prime and \(A,B>0\).
This excludes every odd weird number of excess three with smaller
divisor-sum prime 31. The proof uses published bounds for complex
linear forms in logarithms and for primes in arithmetic progressions.

## The only local sum involving 31 comes from \(5^2\)

Write \(n=x^2\), since \(\sigma(n)\) is odd. The common-modulus
argument makes every local length an odd prime and every mixed
sum a ramified sum \(G_{31}(p)=31r^b\), with \(p\equiv r\equiv1
\pmod{31}\). A pure sum \(31^j=G_\ell(p)\) has
\(\ell\mid30\), so \(\ell=3\) or 5. The square-repunit theorem
makes \(j\) odd, because the only square repunit of odd length
has base 3. Length five gives \(G_5(p)\equiv1\pmod4\), whereas
\(31^j\equiv3\pmod4\). At length three the Nagell–Ljunggren theorem
excludes \(j>1\) for a prime base. The equation at \(j=1\)
gives \(p=5\). Thus the only pure local sum supported on 31
is \(G_3(5)=31\), and it can occur at most once.
[Common-modulus proof](mixed_common_modulus.md) ·
[Nagell–Ljunggren theorem, Theorem NL(i)–(ii)](https://doi.org/10.7146/math.scand.a-15038)

If a mixed sum occurs, \(r\equiv1\pmod{31}\). Every pure \(r\)
sum is then \(1\pmod{31}\), so at its base
\((p-1)G_\ell(p)=p^\ell-1\) gives \(p^{\ell-1}\equiv1\pmod{31}\).
Here \(p\not\equiv0\pmod{31}\) since \(\gcd(n,\sigma(n))\mid3\).
Every mixed base is also \(1\pmod{31}\).
Consequently \(n\equiv1\pmod{31}\) if the pure 31 sum is absent,
and \(n\equiv5^2\equiv5^{-1}\pmod{31}\) if it occurs.
The equation \(2n+3\equiv0\pmod{31}\) would give \(5\equiv0\) in
the first case or \(2+3\cdot5\equiv0\) in the second case.
Neither is possible. Hence there are no mixed sums, and necessarily
\(A=1\) and \(5^2\parallel n\). Every other local sum is a pure
power of \(r\).

## The remaining bases are large and \(1\bmod12\)

The residue \(31r^B\equiv5\pmod{24}\) implies that \(B\) is odd
and \(r\equiv11\pmod{24}\), since the unit group modulo 24 has
exponent two. At each remaining base \(p\), write
\(G_\ell(p)=r^j\). Again \(j\) is odd by the square-repunit theorem,
so \(G_\ell(p)\equiv11\pmod{24}\). An odd length at a base
\(-1\bmod3\) gives \(G_\ell(p)\equiv1\pmod3\). Likewise
a base \(-1\bmod4\) gives \(G_\ell(p)\equiv1\pmod4\).
The residue 11 therefore forces \(p\equiv1\pmod{12}\).

Reducing at \(p\) gives \(r^j\equiv1\pmod p\) and \(31r^B\equiv3
\pmod p\), hence \(p\mid31^j-3^j\). At cost \(j=1\) this gives
\(p\mid28\), which yields no prime \(1\bmod12\). If \(j>1\),
the Bugeaud–Mihăilescu base bound gives \(p\ge10^6\).
In the three exceptions, the base on the right-hand side of the
perfect-power equation is one of \(7,11,20\). Here \(r>31\).
[Published base bound, Lemma 3](https://doi.org/10.7146/math.scand.a-15038)

## A bound on the total multiplicity \(B\)

Apply the quadratic ideal and logarithm argument over
\(\mathbf Q(\sqrt{-6})\) with \(\gamma=2x+\sqrt{-6}\) and
\(N=31r^B\). The same argument for the smaller prime 5 uses
squared prime ideals, so it needs no generator adjustment for 31.
In detail, choose \(\delta_s\) of norm \(s^2\) generating the
square of the selected prime ideal over each \(s=31,r\).
Then \(Q=\gamma^2/\bar\gamma^2=\alpha_{31}\alpha_r^B\),
where \(\alpha_s=\delta_s/\bar\delta_s\) has logarithmic
height at most \(\log s\). For \(B\ge2\), we have
\(0<|Q-1|<7/\sqrt N<1/2\), so its principal logarithm
satisfies
\[
  0<|\Lambda|<14/\sqrt N,\qquad
  \Lambda=\log\alpha_{31}+B\log\alpha_r-2k\log(-1),
  \qquad |2k|\le B+2.
\]
[Quadratic factorization and height proof](mixed_norm_cost.md)

The Baker–Wüstholz constant for three logarithms over this
quadratic field is below \(10^{14}\). The three modified
heights, in order, are at most \(4,\log r,2\), since
\(\log31<4\), \(\log r>\pi/2\), and all the principal
arguments have magnitude at most \(\pi\). Consequently
\[
  -8\cdot10^{14}(\log r)\log(B+2)<\log|\Lambda|
       <\log14-\tfrac12(\log31+B\log r).
\]
Thus \(B<6+16\cdot10^{14}\log(B+2)\). At \(B_0=10^{17}\)
the right side is less than \(6+16\cdot10^{14}\cdot40<B_0\),
and \(B\) minus that side has positive derivative for \(B\ge B_0\).
This gives \(B<10^{17}\), with \(B=1\) covered directly.
[Published logarithm bound, pp. 19–20](https://doi.org/10.1515/crll.1993.442.19)

## Saturated index of the remaining bases

For \(Y=10^{14}\) and \(J=200{,}000\), the distinct bases \(p>Y\)
at a fixed cost \(j\le J\) have product dividing \(31^j-3^j\).
Their reciprocal sum is at most \(4j/(28Y)\), using
\(\log31<4\) and \(\log Y>28\). Sum over the odd costs up to
\(J\) and use \(\sum_{1\le j\le J,\ j\ \mathrm{odd}}j=(J/2)^2\).
At costs above \(J\), use \(\sum j=B\) to bound the number of
bases by \(B/J\). This gives total mass above \(Y\) at most
\[
   T=\frac{4(J/2)^2}{28Y}+\frac{10^{17}}{JY}
    =\frac{351}{70000}<0.0051 .
\]

On \(10^6\le p\le Y\), bound the product of \(p/(p-1)\) over
all primes \(1\bmod12\). The density of this single reduced
class is \(1/4\). Put \(E(t)=\theta(t;12,1)-t/4\) and
\(C=8\cdot10^9\). Theorems 1.9 and 1.2 of Bennett, Martin,
O'Bryant and Rechnitzer give
\(\lvert E(t)\rvert\le3\sqrt t\) up to \(C\) and
\(\lvert E(t)\rvert\le t/(840\log t)\) for \(t\ge C\).
Partial summation with \(1/(t\log t)\) bounds the log-product
by \(\tfrac14\log(14/6)+z\), where
\[
 z=\frac{3}{1000\cdot12}
    +\frac{6}{1000}\left(\frac1{12}+\frac1{144}\right)
    +\frac{1}{840\cdot28^2}
    +\frac1{840}\left(\frac1{18}+\frac1{2\cdot18^2}\right)
    +\frac1{10^6}
    <\frac1{1000}.
\]
The last term bounds the difference between the reciprocal sum and
the log-product by telescoping \(1/(p(p-1))\). The integral bounds
use \(\log t>12\) in the first interval and \(\log C>18\) in the
second. Since \((14/6)^{1/4}<1237/1000\), the middle product is
less than \((1237/1000)/(1-z)<1.24\).
[Published progression bounds](https://doi.org/10.1215/ijm/1552442669) ·
[Partial summation derivation](split_fifteen_mertens.md)

Including the factor at 5 and using the reciprocal bound for
the tail gives
\[
  \frac{\sigma(n)}{n}
    <\frac{31}{25}\,\frac{1237/1000}{(1-z)(1-T)}<1.55.
\]
The rational comparisons may be checked directly.

~~~python
from fractions import Fraction as F

z = (F(3, 1000*12) + F(6, 1000)*(F(1, 12) + F(1, 144))
     + F(1, 840*28**2) + F(1, 840)*(F(1, 18) + F(1, 2*18**2))
     + F(1, 10**6))
T = F(4*100000**2, 28*10**14) + F(10**17, 200000*10**14)
assert F(1237, 1000)**4 > F(14, 6)
assert z < F(1, 1000)
assert T == F(351, 70000) < F(51, 10000)
assert F(31, 25)*F(1237, 1000)/((1-z)*(1-T)) < F(155, 100)
~~~

This contradicts \(\sigma(n)=2n+3\).
