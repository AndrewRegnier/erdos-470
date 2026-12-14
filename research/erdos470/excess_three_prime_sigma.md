# Excess three with a prime-power divisor sum

There is no odd \(n\) with \(\sigma(n)=2n+3\) and \(\sigma(n)=q^h\) for a prime \(q\) and a positive integer \(h\). The Diophantine step proves that if \(x\) is odd and \(2x^2+3=q^h\), then \(h=1\). This uses the Bilu–Hanrot–Voutier primitive-divisor theorem and a finite calculation at eight prime indices. [Published theorem](https://doi.org/10.1515/crll.2001.080) · [Author report, Theorem 1.4](https://inria.hal.science/inria-00072867/document)

## The quadratic ideal factorization

Suppose \(2x^2+3=q^h\) with \(x\) odd. The value is \(5\bmod8\), so \(q\equiv5\bmod8\) and \(h\) is odd. In particular \(q>3\). Put \(K=\mathbf Q(\sqrt{-6})\), whose ring of integers is \(\mathbf Z[\sqrt{-6}]\) and whose discriminant is \(-24\). Write \(\mathfrak p_2\) and \(\mathfrak p_3\) for its unique primes over \(2\) and \(3\). The Minkowski bound \((2/\pi)\sqrt{24}<4\) represents every ideal class by an ideal of norm at most three. The ideals \(\mathfrak p_2\) and \(\mathfrak p_3\) represent the same class, since \((\sqrt{-6})=\mathfrak p_2\mathfrak p_3\) and each prime has square principal. The class of \(\mathfrak p_2\) is nontrivial because there is no element of norm two. Thus the class group has order two.

For \(\gamma=2x+\sqrt{-6}\), one has \(N(\gamma)=2q^h\). Any ideal above \(q\) dividing both \((\gamma)\) and \((\bar\gamma)\) would divide \(2\sqrt{-6}\), of norm \(24\). It follows that \(q\) splits, and precisely one prime \(\mathfrak q\) above it divides \((\gamma)\). At \(2\) the valuation is exactly one by the norm. Therefore
\[
(\gamma)=\mathfrak p_2\mathfrak q^h.
\]
Since \(h\) is odd, \([\mathfrak p_2\mathfrak q]=1\) in the class group. Choose a generator \(\delta=2a+b\sqrt{-6}\) of \(\mathfrak p_2\mathfrak q\). The even constant coefficient follows from membership in \(\mathfrak p_2=(2,\sqrt{-6})\). Taking norms gives \(2a^2+3b^2=q\). As \(\mathfrak p_2^2=(2)\),
\[
\left(\frac{\delta^h}{2^{(h-1)/2}}\right)
=\mathfrak p_2\mathfrak q^h=(\gamma).
\]
The only units in \(K\) are \(\pm1\), as follows from the norm form \(u^2+6v^2\). Thus \(\delta^h/2^{(h-1)/2}=\pm\gamma\).

## The Lehmer pair

Set \(\alpha=\delta/\sqrt2=a\sqrt2+b\sqrt{-3}\) and \(\beta=\bar\delta/\sqrt2=a\sqrt2-b\sqrt{-3}\). Both are algebraic integers, and
\[
(\alpha+\beta)^2=8a^2,\qquad \alpha\beta=q.
\]
The norm identity and \(q>3\) show that \(a,b\ne0\). The two displayed integers are coprime, since \(0<|a|<q\) and \(q\) is an odd prime. Moreover \(\alpha/\beta=\delta/\bar\delta\) lies in \(K\). The only roots of unity there are the units \(\pm1\), and either value would force \(a=0\) or \(b=0\). This verifies the Lehmer-pair hypotheses.

For odd \(m\) put \(U_m=(\alpha^m-\beta^m)/(\alpha-\beta)\). The binomial expansion has only even powers of the two radicals after division by \(2b\sqrt{-3}\), so \(U_m\) is an integer. At \(m=h\),
\[
\alpha^h=\pm(x\sqrt2+\sqrt{-3}),\qquad U_h=\pm1/b.
\]
Consequently \(b=\pm1\) and \(U_h=\pm1\). This term has no prime divisor. Theorem 1.4 of Bilu, Hanrot and Voutier states that every Lehmer number of index greater than \(30\) has a primitive prime divisor. It follows that \(h\le30\), and oddness gives \(h\le29\). [Lehmer-pair definition and Theorem 1.4](https://inria.hal.science/inria-00072867/document)

## The remaining prime indices

If an odd prime \(\ell\) divides \(h\), then \(U_\ell\) divides \(U_h\) in \(\mathbf Z\). Indeed \(\alpha^\ell,\beta^\ell\) have the forms \(A\sqrt2+B\sqrt{-3},A\sqrt2-B\sqrt{-3}\) with integers \(A,B\), and the same binomial argument shows that \((\alpha^h-\beta^h)/(\alpha^\ell-\beta^\ell)\) is an integer because \(h/\ell\) is odd. Thus \(U_\ell\) must equal some sign \(s\in\{-1,1\}\).

As \(b^2=1\), write \(m=(\ell-1)/2\) and expand
\[
U_\ell=\sum_{i=0}^{m}\binom{\ell}{2i+1}(2a^2)^{m-i}(-3)^i.
\]
Every term except the last is a multiple of \(2\ell a^2\). At \(\ell=3\) the constant is divisible by \(3\), which excludes \(s=\pm1\). For the other possible prime indices, the congruence modulo \(\ell\) selects the sign shown below, and \(a^2\) must divide \(\lvert(-3)^m-s\rvert/(2\ell)\). The latter integer has squarefree odd part in every row. Since \(q=2a^2+3\equiv5\bmod8\), \(a\) is odd, so \(a^2=1\). The last column evaluates \(U_\ell\) at that only candidate.

| \(\ell\) | \(s\) | \(\lvert(-3)^m-s\rvert/(2\ell)\) | \(U_\ell\) at \(a^2=1\) |
| ---: | ---: | ---: | ---: |
| 5 | \(-1\) | \(1\) | \(-31\) |
| 7 | \(1\) | \(2\) | \(-13\) |
| 11 | \(-1\) | \(11\) | \(-1277\) |
| 13 | \(1\) | \(2^2\cdot7\) | \(-17471\) |
| 17 | \(-1\) | \(193\) | \(303041\) |
| 19 | \(1\) | \(2\cdot7\cdot37\) | \(-2277757\) |
| 23 | \(-1\) | \(3851\) | \(62984947\) |
| 29 | \(-1\) | \(5\cdot16493\) | \(4208846849\) |

Every possible prime divisor of \(h>1\) is excluded. A direct check of the finite arithmetic is

```python
from math import comb, isqrt

for ell in (3, 5, 7, 11, 13, 17, 19, 23, 29):
    m = (ell - 1) // 2
    for sign in (-1, 1):
        gap = abs((-3)**m - sign)
        if gap % (2 * ell):
            continue
        quotient = gap // (2 * ell)
        for a in range(1, isqrt(quotient) + 1, 2):
            if quotient % (a * a):
                continue
            term = sum(
                comb(ell, 2 * i + 1) * (2 * a * a)**(m - i) * (-3)**i
                for i in range(m + 1)
            )
            assert term != sign
```

Finally, for odd \(n\), an odd divisor sum requires each exponent of \(n\) to be even, so \(n=x^2\) with \(x\) odd. The preceding argument forces \(h=1\). If \(\sigma(n)\) is prime, multiplicativity forces \(n\) to have exactly one prime divisor, since each nontrivial prime-power divisor sum exceeds one. Such an odd prime power has index below \(p/(p-1)\le3/2\), contradicting \(\sigma(n)=2n+3\).


## Composite perfect powers are excluded too

In fact $2x^2+3$ is never a proper perfect power for odd $x$. Suppose it equals $y^h$, $h>1$, with arbitrary integer $y>1$. Here $h$ is odd, $y\equiv5\pmod8$, and $3\nmid y$: if $3\mid x$, the left side has 3-adic valuation one. No prime dividing $y$ divides $2\sqrt{-6}$. Consequently the same coprime ideal factorization reads $(\gamma)=\mathfrak p_2 A^h$, with integral ideal $A$ of norm $y$, taking the selected prime above each prime factor of $y$ with its multiplicity. The class-number-two argument makes $\mathfrak p_2 A$ principal. Comparing the imaginary coefficient before invoking the primitive divisor theorem still gives $b=\pm1$. Now $y=2a^2+3$ and $3\nmid y$ imply $\gcd(y,8a^2)=1$, so the Lehmer hypotheses and the small-index obstruction hold just as above. Hence an excess-three candidate needs at least two distinct divisor-sum primes, with greatest common divisor one among their multiplicities.

The finite endgame has a separate kernel proof for all odd integer $a$ and every odd prime index through 29. It checks the binomial polynomial at small residue moduli, including 3, 4, 5 and 7. The ideal factorization and Bilu–Hanrot–Voutier steps are ordinary mathematics. [Checked obstruction](ExcessThreeLehmer.lean)
