# Excess three with smaller divisor-sum prime seven or eleven

There is no odd $n$ coprime to three with $\sigma(n)=2n+3=q^A r^B$, where $q=7$ or $11$, $r>q$ is prime, and $A,B>0$. A short congruence excludes these two primes and most other choices below 1000. The proof at 31 and the independent index proofs at 7 and 11 use the Brun–Titchmarsh inequality.

## A short obstruction for small divisor-sum primes

The common-modulus argument gives prime local lengths and makes every mixed local sum $G_q(p)=qr^b$, with $p\equiv r\equiv1\pmod q$. A pure $q$-power local sum has length $\ell\mid q-1$ and $p^\ell\equiv1\pmod q$. If some mixed sum exists, every pure $r$-power local sum is 1 modulo $q$. Reducing $(p-1)G_m(p)=p^m-1$ modulo $q$ then makes its full prime power $p^{m-1}$ equal to 1 modulo $q$, since $p\ne q$. Mixed bases already contribute 1. Hence the product of the bases of the pure $q$ sums is $n^{-1}\equiv-2/3\pmod q$. An empty product forces $q=5$. With no mixed sum a pure $q$ sum must exist, since $q$ divides $\sigma(n)$. [Length classification](mixed_common_modulus.md)

For $q\le1000$ with every odd prime divisor of $q-1$ below 29, Theorem 1 of Bugeaud and Mihăilescu excludes a pure $q$ sum of cost greater than one. Their exceptional solutions have no odd prime base $p\ge5$ at odd length. At cost one, testing $G_\ell(p)=q$ is finite since $p<q$. For all split $q\le1000$ the only such equality is $G_3(5)=31$. Thus every split $q\le1000$ outside $5,31$ and the list below is excluded. The remaining primes have an odd prime divisor at least 29 in $q-1$, so the length cutoff alone leaves those pure local sums unresolved. [Nagell–Ljunggren theorem](https://doi.org/10.7146/math.scand.a-15038)

```
59 83 107 149 173 179 223 227 269 293 317 347 367 389 439 467
509 557 563 587 607 653 659 683 773 797 821 823 827 941 947 971
```

The case $q=5$ has a [separate exclusion](mixed_five_exclusion.md). For $q=31$, a mixed sum would require $5\equiv-2/3\pmod{31}$, which is false. With no mixed sum, $A=1$ and the only pure 31 sum occurs at $5^2$. The global residue $31r^B\equiv5\pmod{24}$ forces odd $B$ and $r\equiv11\pmod{24}$. A pure $r$-power local sum of cost one forces $p\mid31-3=28$, hence $p=7$. For odd $\ell$, $G_\ell(7)$ is 1, 9 or 17 modulo 24, excluding that base. Every pure $r$-power base is therefore at least $10^6$ by Lemma 3 of Bugeaud and Mihăilescu. Its odd cost makes $G_\ell(p)\equiv11\pmod{24}$. Modulo 3 this forces $p\equiv1\pmod3$. Modulo 4 the formula $G_\ell(p)\equiv1+(\ell-1)(1+p)/2$ forces $p\equiv1\pmod4$. Thus all pure $r$-power bases lie in the one class $1\pmod{12}$.

The norm estimate below also gives $B<10^{17}$ at $q=31$, $A=1$. The height for $\alpha_{31}$ is at most $7/2$, so the bound becomes $B<6+1.4\cdot10^{15}\log(B+2)$, and fails for $B\ge10^{17}$. The quadratic condition $(93/p)=1$ below reduces to $(31/p)=1$ because $p\equiv1\pmod{12}$. This leaves $15$ classes out of $120$ modulo 372. The Brun–Titchmarsh bound below, on $[10^6,10^{14}]$, has main factor at most $(11/3)^{1/4}<1.385$ and logarithmic error less than $0.012$, using $\log372<6$ and $\log10>2$. Above $10^{14}$ the same argument as below gives reciprocal mass less than 0.011 using $A=1$ and $\log31<7/2$. Including the index at $5^2$, bounded by $5/4$, gives a total bound less than $\tfrac54\cdot1.385/[(1-0.012)(1-0.011)]<1.8$.

## Independent index bounds at seven and eleven

### Bounds on the multiplicities

The common-modulus argument gives prime local lengths. Every mixed local sum has the form $G_q(p)=q r^b$ at a prime $p\equiv1\pmod q$. A pure $q$-power local sum must have length 3 at $q=7$ or 5 at $q=11$, since its length divides $q-1$. At lengths 3 or 5, Theorem 1 and the listed exceptions of Bugeaud and Mihăilescu exclude proper powers with prime base $p\ge5$. The sum at cost one exceeds $q$ since $p\ge5$. Thus every occurrence of $q$ comes from a mixed sum, and $A$ is the number of mixed bases. [Length classification](mixed_common_modulus.md) · [Nagell–Ljunggren theorem](https://doi.org/10.7146/math.scand.a-15038)

Put $d=q-1$. The explicit superelliptic exponent theorem applied to $G_q(p)=q r^b$ gives $b\le (10d^2)^{40d}q^{11d}=:M_q$ for $b\ge3$, while $b=1,2$ meets the same bound directly. The field, places and height are as in the [length-five calculation](fifth_cost_bound.md), with polynomial degree $d$ and combined logarithmic height $\log q$. For any two mixed bases $p<p'$ with costs $b<b'$, the roots modulo $r^b$, combined with $p'\equiv1\pmod q$, give $p'>q r^b$. Thus $b'\ge d b+1$, and $d^A-1\le(d-1)M_q$. Exact integer comparison yields $A\le860$ for $q=7$ and $A\le1315$ for $q=11$. [Published exponent theorem, Theorem 2.3](https://doi.org/10.5486/pmd.2013.5748) · [Root spacing](mixed_common_modulus.md)

The quadratic norm calculation in $\mathbf Q(\sqrt{-6})$ uses the same class group and branch correction as [the bound at five](mixed_norm_cost.md). Squaring the ideal factorization gives $Q=\gamma^2/\bar\gamma^2=\alpha_q^A\alpha_r^B$, where $\gamma=2x+\sqrt{-6}$, $n=x^2$, and $\alpha_s$ is the quotient of a generator of the squared selected ideal at $s$ by its conjugate. In the Baker–Wüstholz estimate the three modified heights are at most $5/2,\log r,2$, since $\log q\le\log11<5/2$. The constant remains below $10^{14}$. Taking the principal logarithm of $Q$ uses the coefficient of $\log(-1)$ of absolute value at most $A+B+1$. For $B\ge2$, the upper bound is $|\log Q|<14(q^Ar^B)^{-1/2}$ as in the length-five calculation. Consequently $B<6+10^{15}\log(B+1316)$. At $B_0=10^{17}$ this right side is smaller than $6+41\cdot10^{15}<B_0$, using $\log(B_0+1316)<41$. The difference increases for $B\ge B_0$. This gives $B<10^{17}$, including $B=1$.

### Pure bases below one million

If $G_\ell(p)=r^j$, then $r^j\equiv1\pmod p$ while $q^A r^B\equiv3\pmod p$. Hence $p\mid q^{Aj}-3^j$. Theorem NL(i) excludes even $j$, and Lemma 3 of Bugeaud and Mihăilescu forces $p\ge10^6$ when $j>1$. None of the three exceptions has odd prime base $p\ge5$ at odd length. Thus each small pure base divides $q^A-3$. For $q=7$ the global congruence gives $r\equiv5$ or $11\pmod{24}$ and $B$ odd. This makes $G_\ell(p)\equiv2\pmod3$ and therefore $p\equiv1\pmod3$. The sieve uses that additional condition at seven. It gives the following exact upper bounds for the product of small pure factors.

| $q$ | Upper bound | Maximizing $A$ | Bases in the maximizing row |
| ---: | ---: | ---: | --- |
| 7 | $84933062773/78026167296<1.089$ | 296 | 13, 229, 3697, 7717 |
| 11 | $5328479/4620000<1.154$ | 256 | 13, 23, 71, 251 |

### Pure bases from one million to $10^{14}$

The odd order of $r$ modulo each pure base gives $(r/p)=1$, so the excess equation implies $(3q^A/p)=1$. At $q=7$, we also have $p\equiv1\pmod3$ as above. At $q=11$ with even $A$, we have $r\equiv5\pmod{24}$; this again forces $p\equiv1\pmod3$. For even $A$, the condition $(3/p)=1$ is therefore equivalent in both cases to $p\equiv1\pmod{12}$. For odd $A$ at 7, quadratic reciprocity gives $(21/p)=(p/3)(p/7)$, so the two necessary restrictions are $p\equiv1\pmod3$ and $(p/7)=1$. For odd $A$ at 11 we have $r\equiv7\pmod{24}$. The local sum is likewise $7\pmod{24}$, which forces $p\equiv1\pmod4$ as in the proof at 31. The character condition is $(33/p)=(p/3)(p/11)=1$. In each of these three cases the permitted classes make up one fourth of the reduced classes of the corresponding modulus $m=12,84,132$. The entire product uses one class set.

On $[10^6,10^7]$, an exact sieve bounds the sum of $1/(p-1)$ by 0.039 for each class set. This bounds the log-product on that interval since $\log(p/(p-1))\le1/(p-1)$.

For the remaining interval, let $\pi_S(t)$ count primes through $t$ in a set of reduced classes of density $\rho$ modulo $m$. The Montgomery–Vaughan Brun–Titchmarsh bound gives $\pi_S(t)\le2\rho t/\log(t/m)$ for $t>m$. Partial summation from $L$ to $Y$ discards the negative endpoint term at $L$ and gives

\[
 \sum_{L<p\le Y}\frac1p
 \le 2\rho\left(\frac1{\log(Y/m)}
                +\log\frac{\log(Y/m)}{\log(L/m)}\right).
\]

The sum is over the selected classes. At $L=10^7$, $Y=10^{14}$ and $m\le132$, the ratio of logarithms is below $272/111$ since $\log10>23/10$ and $\log m<5$. The main factor $\sqrt{272/111}$ is below $1.566$. The endpoint term plus the log-product correction $1/L$ is less than $0.019$, by $\log(Y/m)>27.2$. For the correction, use $\log(p/(p-1))\le1/p+1/(p(p-1))$ and telescope over all integers greater than $L$. The resulting bound for the full product on $[10^6,10^{14}]$ is $1.566/(1-0.058)$, using $e^z\le1/(1-z)$. [Montgomery–Vaughan sieve bound](https://doi.org/10.1112/S0025579300004708)

### Large pure bases and mixed bases

For $p>Y$ and each odd cost $j\le10^5$, the product of the distinct bases divides $q^{Aj}-3^j$. Thus there are at most $Aj\log q/\log Y$ of them. For $j>10^5$, the per-base cost and the total budget $B$ give at most $10^{12}$ bases. Using $A\le1315$, $\log q<5/2$, $\log Y>28$, and the sum $50000^2$ of the positive odd costs below $10^5$, the reciprocal mass in this group is smaller than $0.013$.

Mixed bases satisfy $p\equiv1\pmod{24q}$. At $q=7$ this is the [length-seven congruence](mixed_seven_local.md). At $q=11$, the four classes $p\equiv1,11,13,23\pmod{24}$ allowed at a mixed base give $G_{11}(p)\equiv11,13,23,1\pmod{24}$ respectively. Only 11 and 1 can be products of the two split primes. The global congruence requires $r\equiv5$ or $7\pmod{24}$ and odd $B$, and $11r^b$ is 11 or 1 only when $b$ is even, in which case its residue is 11. This forces the class $p\equiv1\pmod{24}$, and the mixed base is $1\pmod q$ already. The first mixed base is at least $24q+1$ and all later mixed bases have reciprocal mass at most $\sum_{b\ge1}(q r^b)^{-1}=1/[q(r-1)]$ by root spacing. Also $r\ge2q+1$ by the order condition, so the total mixed mass is below $0.017$ for both $q$.

Combining the two reciprocal masses gives an index bound of $1.154\cdot1.566/[(1-0.058)(1-0.013-0.017)]<1.978$. The strict inequality contradicts abundance.

## Exact numerical replay

```python
from fractions import Fraction as F
from math import isqrt, prod

sieve_limit = 10**7
limit = 10**6
flags = bytearray(b'\x01') * sieve_limit
flags[:2] = b'\x00\x00'
for p in range(2, isqrt(sieve_limit - 1) + 1):
    if flags[p]:
        flags[p*p::p] = bytes((sieve_limit - 1 - p*p) // p + 1)

primes = [p for p in range(5, 1001) if flags[p]]
split = [q for q in primes if q % 24 in (1, 5, 7, 11)]
assert [(q, p, ell) for q in split for ell in [3, *primes]
        if (q - 1) % ell == 0 for p in primes if p < q
        if (p**ell - 1) // (p - 1) == q] == [(31, 5, 3)]
assert [q for q in split if any((q - 1) % ell == 0 for ell in primes if ell >= 29)] == [
    59, 83, 107, 149, 173, 179, 223, 227, 269, 293, 317, 347, 367, 389, 439, 467,
    509, 557, 563, 587, 607, 653, 659, 683, 773, 797, 821, 823, 827, 941, 947, 971,
]
assert F(1385, 1000)**4 > F(11, 3)
assert F(1, 88) + F(1, 10**6) < F(12, 1000)
assert (F(7*50000**2, 2*28) + 10**12)/10**14 < F(11, 1000)
assert F(5, 4)*F(1385, 1000)/(1-F(12, 1000))/(1-F(11, 1000)) < F(9, 5)

for q, cap, expected in (
    (7, 860, (F(84933062773, 78026167296), 296, [13, 229, 3697, 7717])),
    (11, 1315, (F(5328479, 4620000), 256, [13, 23, 71, 251])),
):
    d = q - 1
    assert d**(cap + 1) - 1 > (d - 1) * (10*d*d)**(40*d) * q**(11*d)
    rows = [[] for _ in range(cap + 1)]
    for p in range(5, limit, 2):
        if not flags[p] or p == q or (q == 7 and p % 3 != 1):
            continue
        value = 1
        for a in range(1, cap + 1):
            value = value*q % p
            if value == 3:
                rows[a].append(p)
    assert max((prod(F(p, p-1) for p in row), a, row)
               for a, row in enumerate(rows)) == expected
    assert F(1, 24*q+1) + F(1, 2*q*q) < F(17, 1000)

scale = 10**12
totals = [0, 0, 0]
qr7 = {a*a % 7 for a in range(1, 7)}
qr11 = {a*a % 11 for a in range(1, 11)}
for p in range(limit + 1, sieve_limit, 2):
    if not flags[p]:
        continue
    upper = (scale + p - 2) // (p - 1)
    if p % 12 == 1:
        totals[0] += upper
    if p % 3 == 1 and p % 7 in qr7:
        totals[1] += upper
    if p % 4 == 1 and ((p % 3 == 1) == (p % 11 in qr11)):
        totals[2] += upper
assert totals == [38498259257, 38478908282, 38502145125]
assert F(max(totals), scale) < F(39, 1000)

# Initial terms of the log(2) and log(5) series give log(10) > 2.3.
assert 2*sum((F(1, 3)**j + F(2, 3)**j)/j for j in range(1, 12, 2)) > F(23, 10)
assert F(1566, 1000)**2 > F(272, 111)
assert F(5, 272) + F(1, 10**7) < F(19, 1000)
assert (F(1315*5*50000**2, 2*28) + 10**12)/10**14 < F(13, 1000)
assert F(1154, 1000)*F(1566, 1000)/(1-F(58, 1000))/(1-F(30, 1000)) < F(1978, 1000)
```
