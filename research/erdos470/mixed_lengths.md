# Geometric lengths at excess three with two divisor-sum primes

The common-modulus argument strengthens the order restrictions below.
It rules out every square length, every shared nonramified order, and
the case where all local sums are mixed. [Common-modulus proof](mixed_common_modulus.md)

Suppose \(n\) is odd, \(3\nmid n\), and
\[
  \sigma(n)=2n+3=q^A r^B
\]
for primes \(q<r\) and positive integers \(A,B\). These hypotheses apply
to any odd weird number of excess three with exactly two divisor-sum
primes. A proper divisor 3 would account for the excess.

Since \(\sigma(n)\) is odd, write \(n=x^2\) with \(x\) odd. For a full
prime power \(p^{m-1}\parallel n\), call \(m\) its length and write
\(G_m(p)=1+p+\cdots+p^{m-1}\). The length is odd and exceeds one.
Every local sum \(G_m(p)\) is either a power of one of \(q,r\) or
divisible by both. Call these sums pure and mixed, respectively.

## Orders and the residue of a mixed base

For every divisor \(d>1\) of \(m\), the primitive-divisor theorem for
\(p^d-1\) gives a prime modulo which \(p\) has order \(d\).
The exceptions in Zsigmondy's theorem have even index in this setting.
This prime divides \(G_m(p)\). Distinct \(d\) require distinct primes,
so \(m\) is an odd prime \(\ell\) or its square \(\ell^2\). In the
square case, the primes of orders \(\ell\) and \(\ell^2\) are \(q,r\)
in some order. The factors \(G_\ell(p)\) and \(G_\ell(p^\ell)\)
are powers of those respective primes. [Zsigmondy's theorem](https://mathworld.wolfram.com/ZsigmondyTheorem.html)

If \(s\) divides a local sum of prime length \(\ell\), then the order
is \(\ell\) when \(p\not\equiv1\pmod s\). When
\(p\equiv1\pmod s\), reduction gives \(s=\ell\). Expanding
\(G_\ell(p)\) modulo \(\ell^2\) in that case gives
\(G_\ell(p)\equiv\ell\pmod{\ell^2}\).
Thus a mixed prime length either gives both primes order \(\ell\), or
has \(\ell=q\), \(p\equiv1\pmod q\), and \(G_q(p)=q r^b\) with
\(\operatorname{ord}_r(p)=q\). In the latter case \(r\equiv1\pmod q\).

We have
\[
  \gcd(q-1,r-1)\mid q^A r^B-1=2(n+1).
\]
Every odd prime dividing this gcd is \(1\bmod4\), since \(n=x^2\).
In particular \(\ell\equiv1\pmod4\) in the square case and in the
mixed prime case with both primes of order \(\ell\).

The whole divisor sum is \(5\bmod24\). For \(s=q,r\), we have
\((2x)^2\equiv-6\pmod s\), and \(s>3\). The splitting condition gives
\(s\equiv1,5,7,11\pmod{24}\) by quadratic reciprocity. Also
\(p\notin\{q,r\}\) for every base, since \(\gcd(n,2n+3)=1\).
If \(s\mid G_m(p)\), then \(p^m\equiv1\pmod s\) and the oddness of
\(m\) makes \(p\) a quadratic residue modulo \(s\).
Write \(E_q=A\), \(E_r=B\). When every \(s\) with \(E_s\) odd divides
the local sum at \(p\), reciprocity gives
\[
  \left(\frac{3}{p}\right)
  =\prod_{s=q,r}\left(\frac{s}{p}\right)^{E_s}
  =(-1)^{((p-1)/2)\sum_{s=q,r} E_s(s-1)/2}=1.
\]
The last sign follows from \(q^A r^B\equiv1\pmod4\). Thus every mixed
base lies in \(\{1,11\}\bmod12\). A pure base lies in these classes
whenever the other divisor-sum prime has even total multiplicity.

## Consequences of a square length

Suppose \(m=\ell^2\) occurs at \(p\), and let
\[
  G_\ell(p)=s^a,\qquad G_\ell(p^\ell)=t^b,\qquad \{s,t\}=\{q,r\}.
\]
Both \(a,b\) are odd. Ljunggren's square-repunit theorem gives
\(G_5(3)=11^2\) as the only square at odd length and positive base
greater than one. Both bases here are at least five.
Since \(p^\ell\equiv p\pmod{24}\), the two factors are congruent
modulo 24. The unit group modulo 24 has exponent two, so
\(s\equiv t\pmod{24}\). It follows from \(q^A r^B\equiv5\pmod{24}\)
that
\[
  q\equiv r\equiv5\pmod{24},\qquad A+B\equiv1\pmod2.
\]
[Ljunggren's theorem as stated in Bugeaud and Mihăilescu, Theorem NL(i)](https://doi.org/10.7146/math.scand.a-15038)

Now \(G_\ell(p)\equiv5\pmod{24}\). Modulo 3 this requires
\(p\equiv1\pmod3\) and \(\ell\equiv2\pmod3\).
Modulo 8, write \(c=(\ell-1)/2\), which is even, and use
\(G_\ell(p)\equiv1+c(1+p)\). Reaching 5 requires
\(c\equiv2\pmod4\) and \(p\equiv1\pmod4\).
Together these give \(\ell\equiv5\pmod{24}\) and
\(p\equiv1\pmod{12}\).

At least one of \(a,b\) exceeds one. Indeed, \(s^a\equiv t^b\equiv1
\pmod p\), so \(a\mid E_s\) and \(b\mid E_t\) would imply
\(\sigma(n)\equiv1\pmod p\), contrary to \(\sigma(n)\equiv3\pmod p\).
In particular, at least one of these local factor exponents is an odd
integer at least three.

Each \(\ell\) from a square length divides \(q-1,r-1\), so
\(x^2\equiv-1\pmod\ell\). Since \(\ell\equiv5\pmod8\),
\(x\) is a quadratic nonresidue modulo \(\ell\). On expanding
\(x=\prod_{p'}(p')^{(m_{p'}-1)/2}\), only lengths
\(m_{p'}\equiv3\pmod4\) can contribute a negative Legendre symbol.
Such a length is prime. It cannot have both \(q,r\) of that order,
and it cannot be \(q\) since \(q\equiv1\pmod4\). Its sum is therefore
a pure prime power. Ljunggren's theorem makes its local multiplicity
odd, so the sum is \(5\bmod24\). Modulo 3 this gives
\(p'\equiv1\pmod3\) and \(m_{p'}\equiv2\pmod3\).
For \(m_{p'}\equiv3\pmod4\), the congruence
\(G_{m_{p'}}(p')\equiv5\pmod8\) requires \(p'\equiv3\pmod8\).
The necessary classes are consequently
\[
  m_{p'}\equiv11\pmod{12},\qquad p'\equiv19\pmod{24}.
\]
Such a base has \((3/p')=-1\), so it belongs to the divisor-sum prime
whose total multiplicity is even. For every prime \(\ell\) giving
a square length, an odd number of these pure bases are quadratic
nonresidues modulo \(\ell\).

## When every local sum is mixed

Suppose every local sum is divisible by both \(q\) and \(r\). The
square-length argument forces every length to be prime. If no length
equals \(q\), all lengths divide \(\gcd(q-1,r-1)\), and hence are
\(1\bmod4\). Then \(n\) is a fourth power. As \(n\equiv-1\)
modulo every length, each length is \(1\bmod8\), since \(-1\) is a
fourth power modulo an odd prime only in this class. For
\(m\equiv1\pmod8\), the local sum \(G_m(p)\) is \(1\bmod8\).
Their product would be \(1\bmod8\), contrary to \(\sigma(n)\equiv5\pmod8\).
Thus some local sum is \(G_q(p)=q r^b\), with \(p\equiv1\pmod q\).

If also \(q\equiv1\pmod4\), every length is still \(1\bmod4\) and
\(n\) is a fourth power. Every length with both primes of that order
is therefore \(1\bmod8\). Some local sum must be \(5\bmod8\), because
lengths \(1\bmod4\) give sums congruent to 1 or 5. This sum must be at
length \(q\). Its residue is \(5\bmod24\), by the split-prime classes,
so its length is \(5\bmod8\) and \(2\bmod3\) by the same local
congruences used above. Thus in this case \(q\equiv5\pmod{24}\).

If \(q\equiv3\pmod4\), its split-prime residue is \(7\) or \(11\bmod24\).
For a base of length \(q\), substitute the mixed-base classes
\(p\equiv1,11,13,23\pmod{24}\) into
\[
  G_q(p)\equiv 1+\frac{q-1}{2}(1+p)\pmod{24}.
\]
Only \(p\equiv1,23\pmod{24}\) yield a residue in
\(\{1,5,7,11\}\), giving \(q\) and \(1\bmod24\), respectively.
Here \(r\) is in neither the \(1\bmod24\) class nor the class of
\(q\), since the global product is \(5\bmod24\). Thus \(q r^b\)
can attain the residue \(q\) only with \(b\) even, and cannot attain
the residue 1. Every base of length \(q\) satisfies
\(p\equiv1\pmod{24q}\), and its sum is \(q\) times a square.

The other lengths are \(1\bmod4\) and their local sums are 1 or
5 modulo 24. Since \(q\) is \(3\bmod4\), the number of factors of
length \(q\) is even, and their product is \(1\bmod24\). There must
therefore be a length \(\ell\ne q\) whose sum is \(5\bmod24\).
The same congruences give \(\ell\equiv5\pmod{24}\). For every such
\(\ell\), an odd number of the bases of length \(q\) are quadratic
nonresidues modulo \(\ell\). Indeed, \(x^2\equiv-1\pmod\ell\) makes
\(x\) a nonresidue, and all other base exponents in \(x\) are even.

The bases of length \(q\) alone cannot give abundance. To see this,
let \(p<p'\) be two such bases, with \(G_q(p)=q r^b\) and
\(G_q(p')=q r^{b'}\), so \(b'>b\) by monotonicity. The solutions of
\(z^q\equiv1\pmod{r^b}\) are the powers of \(p\), since the \(q\)
distinct roots modulo \(r\) lift uniquely. Modulo \(q r^b\), the
solutions with \(z\equiv1\pmod q\) are therefore represented by
\(1,p,\ldots,p^{q-1}\). These are all smaller than \(q r^b\).
The distinct prime \(p'\) belongs to one of their classes and exceeds
\(q r^b\). Charging reciprocal bases after the first to the strictly
increasing exponents at their predecessors gives the bound
\[
  \sum_{\text{bases }p\text{ of length }q}\frac1p
  \le \frac1{2q+1}+\frac1{q(r-1)}<\frac12.
\]
The first term uses \(p\equiv1\pmod q\) and oddness, and improves to
\(1/(24q+1)\) when \(q\equiv3\pmod4\). The reciprocal bound gives
an abundancy index below two for the product of these full powers,
using \(\prod(1-1/p)\ge 1-\sum 1/p\).
Thus the all-mixed case always has a length different from \(q\).
When \(q\equiv1\pmod4\), this forces a prime \(1\bmod8\) dividing
\(\gcd(q-1,r-1)\).
