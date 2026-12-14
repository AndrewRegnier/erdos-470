# Projecting the mixed product onto its prime-order factors

Suppose \(n\) is odd, \(3\nmid n\), and \(\sigma(n)=2n+3=q^A r^B\) with primes \(5<q<r\), positive exponents, and at least one mixed local divisor sum. The mixed sums have the form \(G_q(p)=qr^b\), with \(p\equiv r\equiv1\pmod q\). Each pure \(q\)-sum \(G_\ell(p)=q^j\) has odd prime length \(\ell\) and \(\operatorname{ord}_q(p)=\ell\). The product \(P\) of the pure \(q\) bases satisfies \(P\equiv a\pmod q\), where \(a=-2/3\). [Local structure and product identity](mixed_common_modulus.md)

## Required lengths and their exact products

Let \(D=\operatorname{ord}_q(a)\) and let \(M\) be the product of the distinct odd prime divisors of \(q-1\). For \(\ell\mid M\) denote by \(P_\ell\) the product of the pure \(q\) bases of length \(\ell\), with empty product one. The group of \(M\)-th roots modulo \(q\) is the direct product of its prime-order subgroups. In particular
\[
 D\mid M,\qquad P_\ell\equiv a^{e_\ell}\pmod q,
 \qquad
 e_\ell\equiv1\pmod\ell,\quad e_\ell\equiv0\pmod{M/\ell}.
\]
Indeed, raising \(P\) to \(e_\ell\) preserves precisely its order-\(\ell\) factor. The exponent can also be computed using \(D\) in place of \(M\) for \(\ell\mid D\). Every \(\ell\mid D\) must occur as a pure \(q\) length. If a length occurs with \(\ell\nmid D\), it requires at least two distinct bases since a single base has order \(\ell\).

Ljunggren's square-repunit theorem makes each pure cost \(j\) odd at the allowed bases \(p\ge5\). Thus \(G_\ell(p)\equiv q\pmod{24}\). If \(q\equiv2\pmod3\), the sum forces \(p\equiv1\pmod3\) and \(\ell\equiv2\pmod3\). If \(q\equiv3\pmod4\), the sum forces \(p\equiv1\pmod4\) and \(\ell\equiv3\pmod4\). These restrictions apply to **every prime factor of \(D\)**. [Congruence proof and references](mixed_twenty_nine_local.md)

For a required length \(\ell\mid D\), suppose its only bases have cost one. Monotonicity of \(G_\ell\) gives exactly one base, and \(G_\ell(p)=q\) gives \(p<q\). Hence the least positive representative of \(a^{e_\ell}\) must itself be a prime base giving \(G_\ell(p)=q\). A failed test forces proper cost at this specific length. At \(\ell<29\), the nonexceptional perfect-power bound makes such a failure decisive. [Bugeaud and Mihăilescu, Theorem 1](https://doi.org/10.7146/math.scand.a-15038)

Three examples illustrate independent failures of the order and projection tests.

| \(q\) | \(D\) | Obstruction |
| --- | --- | --- |
| 1063 | \(3\cdot59\) | The length-three projection is \(343\), which cannot give a cost-one source, and proper cost is impossible at length three. |
| 1163 | \(7\cdot83\) | The residue \(q\equiv2\pmod3\) rules out the required length 7. |
| 1423 | \(3^2\cdot79\) | The order is divisible by 9. |

For an exact replay:

~~~python
from math import isqrt, prod

def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))

for q, factors in [(1063, (3, 59)), (1163, (7, 83)), (1423, (3, 3, 79))]:
    assert prime(q) and all(map(prime, factors))
    a = -2 * pow(3, -1, q) % q
    order = prod(factors)
    assert pow(a, order, q) == 1
    assert all(pow(a, order // ell, q) != 1 for ell in set(factors))
    if q == 1063:
        exponent = 59 * pow(59, -1, 3)
        projection = pow(a, exponent, q)
        assert projection == 343 and 1 + projection + projection**2 != q
    elif q == 1163:
        assert q % 3 == 2 and 7 % 3 == 1
    else:
        assert order % 9 == 0
~~~

## The local screen leaves a set of prime density zero

At every pure \(q\)-sum of length \(\ell\), the identity \(q^j-1=pG_{\ell-1}(p)\), oddness of \(j\), and the 2-adic form of LTE give
\[
       v_2(q-1)=v_2(p+1)+v_2(\ell-1)-1\ge v_2(\ell-1).
\]
Thus every prime factor \(\ell\) of \(D\) satisfies \(v_2(\ell-1)\le v_2(q-1)\). This finite, \(q\)-only screen already passes a set of density zero relative to the primes. It therefore excludes almost all potential smaller primes before choosing any larger partner.

Fix \(k\ge3\). For a finite set \(L\) of primes in the class \(1\pmod{2^k}\), the following events are independent in prime density, even within any fixed reduced residue class of \(q\) modulo \(2^k\):
\[
  q\equiv1\pmod\ell
    \quad\text{and}\quad
    a\text{ is an }\ell\text{-th power nonresidue modulo }q
    \qquad (\ell\in L).
\]
Each event has relative density \(1/\ell\). In fact, set \(F=\mathbf Q(\zeta_{2^k\prod_{\ell\in L}\ell})\), and let \(K\) be the compositum of the extensions \(F(a^{1/\ell})\). The valuation of \(a\) at a prime of \(F\) over 2 is the ramification index \(2^{k-1}\). Since \(\ell\) is odd, adjoining the root gives a cyclic extension of degree \(\ell\). These extensions have distinct prime degrees, so the compositum has the product degree and the lifts of any element of \(\operatorname{Gal}(F/\mathbf Q)\) vary independently in the \(\ell\) coordinates. The cyclotomic Frobenius conditions \(q\equiv1\pmod\ell\) are independent by the Chinese remainder theorem and have densities \(1/(\ell-1)\). For a cyclotomic Frobenius fixing \(\zeta_\ell\), the lifts act on the roots of \(X^\ell-a\) by translations. Precisely one translation fixes a root, so the nonresidue condition holds for \(\ell-1\) of the \(\ell\) choices. The events are conjugacy invariant and Chebotarev gives the claimed densities, with finitely many ramified primes irrelevant.

When one of these events holds, \(D\) is divisible by \(\ell\). If \(q\not\equiv1\pmod{2^k}\), the 2-adic inequality rules this out. Thus the upper relative density of primes passing the screen in each fixed class other than 1 is at most \(\prod_{\ell\in L}(1-1/\ell)\). The sum of reciprocals of the primes \(1\pmod{2^k}\) diverges, so this upper bound tends to zero along increasing finite sets \(L\). For each \(k\), the primes passing the screen have upper density at most \(1/2^{k-1}\) relative to the primes. Letting \(k\) grow proves density zero.

The necessity of the screen uses only \(r\equiv1\pmod q\), since the product identity also holds under that condition in the absence of mixed sums.

## Lifting the product modulo powers of \(q\)

Write \(t=v_q(r-1)\). For each mixed base \(p\), let \(b\) be its cost at \(r\), and for each pure base let \(j\) be its cost at its sole support prime. Define
\[
 T=\min\left(
 \{j: p\text{ pure }q\}\;\cup\;
 \{t+v_q(b):p\text{ mixed}\}\;\cup\;
 \{t+v_q(j)+v_q(p-1):p\text{ pure }r\}
 \right).
\]
Then
\[
              T\le v_q(2^D+3^D).
\]

At a pure \(q\) base of length \(\ell\), the factor in \(nP\) is \(p^\ell\) and \(p^\ell-1=(p-1)q^j\) has valuation \(j\). At a pure \(r\) base of length \(\ell\), the factor in \(nP\) is \(p^{\ell-1}\), with
\[
 p^{\ell-1}-1=(r^j-1)(1-p^{-1}).
\]
Its valuation is \(t+v_q(j)+v_q(p-1)\) by LTE. At a mixed base write \(h=p-1\), a multiple of \(q\). In \(G_q(1+h)/q-1\), the linear term \((q-1)h/2\) has valuation \(v_q(h)\). All higher terms have larger valuation, including the last term \(h^{q-1}/q\). Since \(G_q(p)/q=r^b\), LTE gives \(v_q(p-1)=t+v_q(b)\), which is also \(v_q(p^{q-1}-1)\).

It follows that \(nP\equiv1\pmod{q^T}\). There is a pure \(q\) base since \(q>5\), so \(T\le A\) and \(n\equiv-3/2\pmod{q^T}\). Therefore \(P\equiv a\pmod{q^T}\). Every pure \(q\) base satisfies \(p^\ell\equiv1\pmod{q^T}\), so the order of \(P\) modulo \(q^T\) divides \(M\). Reduction modulo \(q\) is injective on this prime-to-\(q\) torsion because its kernel has order \(q^{T-1}\). The lifted order is thus \(D\), which is odd. Expanding \(a^D-1\) yields the bound.

In particular, if \(q^2\nmid2^D+3^D\) and every pure \(q\) cost exceeds one, then \(v_q(r-1)=1\). In that case there must be a mixed cost \(b\) coprime to \(q\), or a pure \(r\) cost \(j\) coprime to \(q\) at a base \(p\not\equiv1\pmod q\).

The first-order congruence also tracks cancellation between local factors. Define the following in \(\mathbf F_q\), using \(\ell\) for each pure base's length:
\[
 \begin{aligned}
 h_q&=\frac{a^D-1}{qD}, &u&=\frac{r-1}{q},\\
 \beta&=2\sum_{p\text{ mixed}} b+
        \sum_{p\text{ pure }r}j(1-p^{-1}),&
 \gamma&=\sum_{p\text{ pure }q,\;j=1}(p-1)(\ell^{-1}-1).
 \end{aligned}
\]
Reduction modulo \(q^2\) gives
\[
                         h_q+u\beta=\gamma.
\]
Indeed, put \(\alpha=\sum_{p\text{ pure }q,\;j=1}(p-1)\). A mixed factor satisfies \(p^{q-1}-1\equiv2b(r-1)\pmod{q^2}\) by the same linear expansion. The three factor formulas give \(nP\equiv1+q\alpha+(r-1)\beta\pmod{q^2}\). As \(A\ge2\), substitute \(n\equiv-3/2\) and raise the equation for \(P\) to \(M\). Independently, \(p^\ell=1+q^j(p-1)\) gives \(P^M\equiv1+qM\sum_{j=1}(p-1)/\ell\pmod{q^2}\). Equating these expressions and using \((a^M-1)/(qM)\equiv h_q\pmod q\) gives the asserted congruence. When \(\beta\ne0\), it fixes the next digit of \(r\) modulo \(q^2\) from the local data.
