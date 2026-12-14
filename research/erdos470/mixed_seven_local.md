# Local sums containing seven at excess three

Suppose \(n\) is odd, \(3\nmid n\), and
\(\sigma(n)=2n+3=7^A r^B\) with \(r>7\) prime and \(A,B>0\).
Every local sum containing 7 has length seven, with the form
\[
  G_7(p)=7r^{2h},\qquad h\ge1,\qquad p\equiv1\pmod{168}.
\]
In particular, \(r\equiv1\pmod7\), and \(A\) counts the bases of these
local sums. This conclusion has no cutoff on any prime or multiplicity.

## Excluding a pure local sum

First, \(p^2+p+1\) is never a proper perfect power for any prime
\(p\ge5\). The classical Nagell–Ljunggren theorem states that when
\(3\) divides \(m>2\), the only positive-base solution of
\[
  \frac{x^m-1}{x-1}=y^j,\qquad x,y>1,\quad j\ge2
\]
is \((x,m,y,j)=(18,3,7,3)\). This is Theorem NL(ii) on p. 177
of Bugeaud and Mihăilescu. The exception has composite base.
[Published statement](https://doi.org/10.7146/math.scand.a-15038)

Every geometric length is prime by the common-modulus argument.
In a pure local sum \(G_\ell(p)=7^j\), the primitive divisor has
order \(\ell\) modulo 7. The only odd prime divisor of \(7-1\) is
3. Then \(p^2+p+1=7^j\) forces \(j=1\) by the preceding theorem
and \(p=2\) by the quadratic equation. This contradicts oddness.
[Common-modulus proof](mixed_common_modulus.md)

## The mixed local sums have even cost at \(r\)

Since \(7\mid\sigma(n)\) and pure local sums are excluded, some
local sum uses both primes. The common-modulus argument makes
every such sum ramified at the smaller prime. It has length seven
and equals \(7r^b\), with \(p\equiv1\pmod7\) and
\(r\equiv1\pmod7\). Mixed bases satisfy \(p\equiv1,11\pmod{12}\).
Among the four classes \(1,11,13,23\bmod24\), substitution into
\(G_7(p)\equiv1+3(1+p)\pmod{24}\) gives \(7,13,19,1\),
respectively. The divisor-sum primes lie in the split classes
\(1,5,7,11\bmod24\), so a mixed local sum must be 1 or 7
modulo 24. The global congruence \(7^A r^B\equiv5\pmod{24}\)
requires \(r\equiv5\) or \(11\pmod{24}\). Hence \(7r^b\bmod24\)
can be 1 or 7 only when \(b\) is even, and the resulting local
residue is 7. Thus \(p\equiv1\pmod{24}\), giving
\(p\equiv1\pmod{168}\). [Mixed-base criterion](mixed_lengths.md)

The resulting length-seven equation is hyperelliptic,
\(G_7(p)=7(r^h)^2\). Bérczes–Evertse–Győry, Theorem 2.2
at degree six, gives the explicit bound
\[
  \log\max(p,r)\le 24^{274752}7^{64800}.
\]
Here \(K=\mathbf Q\), \(S\) consists of the infinite place,
and the combined logarithmic height is \(\log 7\).
The hyperelliptic equation is the remaining local obstruction.
[Published bound, p. 730](https://doi.org/10.5486/pmd.2013.5748)
