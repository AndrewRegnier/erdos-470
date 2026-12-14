# Explicit bounds for a mixed divisor sum at length five

Let \(p\) and \(r\) be primes, with \(p\equiv1\pmod5\), \(r>5\), and
\[
   \Phi_5(p)=p^4+p^3+p^2+p+1=5r^b,\qquad b\ge1.
\]
There are at most **637** such bases \(p\) for a fixed \(r\), and at most
**636** with \(b\ge3\). This applies to the mixed local sums with
smaller divisor-sum prime 5 in the excess-three setting.

## The exponent and height bounds

Apply Bérczes–Evertse–Győry to \(f(X)=\Phi_5(X)\) with the scalar
coefficient of \(y^m\) equal to 5, \(x=p\), \(y=r\), and \(m=b\).
The field is \(K=\mathbf Q\), and \(S\) consists of its single infinite
place. Thus \(d=s=|D_K|=P_S=Q_S=1\) and \(\mathcal O_S=\mathbf Z\).
The degree is \(n=4\), and the roots of \(f\) are the four distinct
nontrivial fifth roots of unity. The paper's combined logarithmic
height \(\widehat h\) is \(\log 5\). The maximum defining the height
is 5 at the infinite place and 1 at every finite place.
The integer \(r>5\) is neither zero nor a root of unity.
[Published paper, p. 730, Theorems 2.1–2.3](https://doi.org/10.5486/pmd.2013.5748)

For \(b\ge3\), Theorem 2.3, equation (2.7), gives
\[
 b\le (10n^2s)^{40ns}|D_K|^{6n}P_S^{n^2}
       \exp(11nd\widehat h)
   =160^{160}5^{44}=:M<3\cdot10^{383}.
\]
The same inequality holds directly for \(b=1,2\).

For \(b\ge3\), Theorem 2.1, equation (2.4), gives the explicit
height bound
\[
 \log\max\{p,r\}\le
   24^{896b^3}\,5^{512b^2}
   \le 24^{896M^3}\,5^{512M^2}.
\]
The latter expression is uniform in \(b\). For \(b=2\),
Theorem 2.2, equation (2.6), supplies
\[
 \log\max\{p,r\}\le 16^{54272}\,5^{12800}.
\]
These bounds give finiteness with effective size bounds for \(b\ge2\);
the exponent-one equation alone is outside the height theorems.

## How many bases can share \(r\)?

Order two distinct bases as \(p<p'\), with costs \(b<b'\) by
monotonicity. The order of \(p\) modulo \(r\) is five, since the
only prime that can divide both \(\Phi_5(p)\) and \(p-1\) is 5.
The five roots of \(z^5=1\) modulo \(r^b\) are represented by
\(1,p,p^2,p^3,p^4\) because their reductions are distinct and
all roots lift uniquely. These powers are \(1\bmod5\), so the
same representatives give the five roots modulo \(5r^b\) with
that residue modulo 5. All representatives are below
\(\Phi_5(p)=5r^b\). The prime \(p'\) has the required residue
and equals none of the representatives, so \(p'>5r^b\).
It follows that
\[
 5r^{b'}=\Phi_5(p')>p'^4>(5r^b)^4,
 \qquad b'\ge4b+1.
\]
Thus the \(j\)-th cost in increasing order is at least
\((4^j-1)/3\), and it is at least
\((10\cdot4^{j-1}-1)/3\) when counting only costs at least three.
The following exact inequalities give the two counts.

~~~python
M = 160**160 * 5**44
assert M < 3 * 10**383
assert 4**637 - 1 <= 3 * M < 4**638 - 1
assert 10 * 4**635 - 1 <= 3 * M < 10 * 4**636 - 1
~~~

If two or more bases share \(r\), the largest cost is at least five.
The uniform superelliptic height bound at that base then bounds \(r\)
and every smaller base in the same family by monotonicity.
