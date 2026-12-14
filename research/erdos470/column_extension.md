# Exponent-one primes in bounded \(2\)-adic rows

Suppose \(n\) is odd, \(\sigma(n)=2(n+1)\), and \(n+1=2^Bq^h\), where \(q>10^{442}\) is prime. For such \(q\), the higher-power part \(C\) ranges over an effectively computable finite set. If every non-Mersenne prime occurring to exponent one has \(p+1=2^a q^b\) with \(a\le92\), there is an effective finite search in either of the following cases.

- The sum \(M\) of the exponents of the exponent-one Mersenne successors has a fixed upper bound.
- For a fixed nonnegative constant \(M_0\), one has \(M\le M_0+19b\), where \(b\) is the largest noncollinear column defined below. This permits unbounded Mersenne exponents in the input family.

With the effective upper bound on \(q\), the same finiteness holds jointly over the allowed shared primes. [Lower bound on the shared prime](cost_stratified.md) · [Upper bound and finite higher-power core](length_leaders.md)

## Rotation in the largest occupied column

Write \(\sigma(C)=2^Dq^c\), and use \((a_i,b_i)\) for the exponent-one non-Mersenne successors. Both coordinates are positive, and each pair is primitive. A common divisor \(d>1\) would make \(2^{a_i}q^{b_i}-1\) a proper difference of \(d\)-th powers. The valuation identities are
\[
B=D-1+M+\sum_i a_i,\qquad h=c+\sum_i b_i.
\]

Call a pair collinear if \((B,h)=d(a_i,b_i)\) for some positive integer \(d\). There is at most one since the pairs are primitive and distinct. The case \(d=1\) would give \(n=(2^{a_i}q^{b_i}-1)\), which cannot satisfy the divisor-sum identity.

For any noncollinear pair \((a,b)\), put \(d=\lfloor h/b\rfloor\), \(s=h-db\), and \(E=B-ad\). Since \(p=2^a q^b-1\) divides \(n\), the residue \(2^E q^s\) is one modulo \(p\), with a negative exponent understood as a modular inverse.

- If \(E<0\), then \(p\mid 2^{-E}-q^s\), a nonzero difference. As \(q^s<p\), it follows that \(2^{-E}>p\).
- If \(0\le E<a\), then \(0\le2^E q^s-1<p\). Divisibility forces \(E=s=0\), which would make the pair collinear.
- If \(E\ge a\), rotate once further. Then \(p\mid 2^{E-a}-q^{b-s}\), a nonzero difference with \(q^{b-s}<p\). Hence \(2^{E-a}>p\).

In particular,
\[
 b\log_2 q<\max(B,ad).
\]

Take \(b\) largest among the noncollinear pairs and let \(N\ge1\) be their number. If the collinear pair \((a_*,b_*)\) exists, removing it leaves \(B_0=D-1+M+\sum_{\rm noncol}a_i\) and \(h_0=c+\sum_{\rm noncol}b_i\). If its scale is \(d_*\ge2\), then \(B_0=(d_*-1)a_*\) and \(h_0=(d_*-1)b_*\). For \(N\ge2\) use \(B_0\ge N-1\), and for \(N=1\) use \(B_0\ge1\). Both give
\[
 b_*=\frac{a_* h_0}{B_0}\le A(c+2b),\qquad A=\max_i a_i.
\]
If there are no noncollinear pairs, then \(h\le2c\). Each selected Mersenne prime is less than \(q^h\), since \(q^h\bmod(2^m-1)\) must be a power of two and its least representative cannot equal the odd integer \(q^h>1\). This handles that case even when \(M\) is unrestricted. [Mersenne size bound](mersenne_prefix_bits.md)

## Counting eligible columns

Fix an upper bound \(A\) on the non-Mersenne rows. For each \(1\le a\le A\) and each unit \(q\bmod105\), set \(T_a=\operatorname{lcm}(a,12)\) and let \(f_a\) count the residues \(1\le x\le T_a\) with
\[
\gcd(a,x)=1,\qquad 2^a q^x\not\equiv1\pmod \ell\quad(\ell=3,5,7).
\]
These are necessary conditions for a non-Mersenne successor, because \(p>7\) and each of the three group orders divides \(12\). Put \(\delta_a=f_a/T_a\), \(S_0=\sum_a\delta_a\), \(S_1=\sum_a a\delta_a\), \(F_0=\sum_a f_a\), and \(F_1=\sum_a a f_a\). Up through column \(b\), a row contains at most \(\delta_a b+f_a\) candidates. Their column sum is at most \(\delta_a b^2/2+3 f_a b/2\), by summing the right endpoints of the full periods and bounding the last partial period by \(f_a b\).

Consequently
\[
\begin{aligned}
B&\le D+M+S_1b+F_1+A,\\
h&\le \tfrac12 S_0b^2+(\tfrac32F_0+2A)b+(A+1)c,\\
ad&\le \tfrac A2 S_0 b+\tfrac{3A}2F_0+2A^2+A(A+1)c.
\end{aligned}
\]
At \(A=90\), the maximum of \(S_1\) and \(A S_0/2\) across the units modulo \(105\) is \(4352/3\). The following exact check verifies the constant and its margin.

```python
from fractions import Fraction
from math import gcd, lcm

A = 90
maximum = Fraction(0)
for q in range(1, 105):
    if gcd(q, 105) != 1:
        continue
    s0 = s1 = Fraction(0)
    for a in range(1, A + 1):
        period = lcm(a, 12)
        count = sum(
            gcd(a, x) == 1
            and all((pow(2, a, ell) * pow(q, x, ell) - 1) % ell for ell in (3, 5, 7))
            for x in range(1, period + 1)
        )
        density = Fraction(count, period)
        s0 += density
        s1 += a * density
    maximum = max(maximum, s1, A * s0 / 2)
assert maximum == Fraction(4352, 3)
assert maximum + 17 < 1468 and 2**1468 < 10**442
```

If \(M\le M_0+17b\), both upper bounds for \(\max(B,ad)\) have linear coefficient at most \(4352/3+17<\log_2 q\). The rotation inequality therefore bounds \(b\) effectively. The bounds on \(b_*\), \(M\), and \(h\) then bound every factor. More generally, for this row cutoff, an unbounded sequence of largest columns would require
\[
M> (\log_2 q-S_1)b-D-F_1-A
\]
for all sufficiently large \(b\). This follows because the \(ad\) upper bound falls below \(b\log_2 q\).

## Bounded odd valuation and unrestricted rows

If \(h\) is bounded, the finiteness argument can instead allow every \(2\)-adic row. All exponent-one Mersenne primes are below \(q^h\), so fold them into the finite list of cores \(P\). At most \(h\) other exponent-one primes remain. If \(P\) is deficient and there is a remaining prime, its smallest possible value \(p\) satisfies \(I(P)(p/(p-1))^h>2\), giving an effective bound on \(p\). Recurse after adjoining each eligible \(p\). If \(P\) is abundant, \(2+2/n=I(n)\ge I(P)\) directly bounds \(n\). A perfect \(P>1\) cannot be an exact cofactor with a coprime complement \(t\), since \(P\sigma(t)=Pt+1\). This recursion has depth at most \(h\) and checks the empty complement at every step.

## A larger row cutoff

Using \(\ell=3,7,23,31\) in the residue filter gives \(A=92\) and allows the larger Mersenne coefficient \(19\). Replace \(12\) by \(T=\operatorname{lcm}(2,6,22,30)\) in the row periods. For each class \(x\bmod T\) with \(\gcd(x,\gcd(a,T))=1\), the number of lifts coprime to \(a\) modulo \(\operatorname{lcm}(a,T)\) is the same. For primes dividing both \(a\) and \(T\), coprimality is already decided by \(x\). For the remaining prime divisors of \(a\), every residue occurs equally often among the lifts. Thus one can count the lifts for \(x=1\) and use a mask on the \(T\) classes for all the other conditions.

```python
from fractions import Fraction
from itertools import product
from math import gcd, lcm

A = 92
moduli = (3, 7, 23, 31)
T = lcm(*(ell - 1 for ell in moduli))
periods = [lcm(a, T) for a in range(1, A + 1)]
denominator = lcm(*periods)
classes = list(product(*(range(1, ell) for ell in moduli)))
totals = [[0, 0] for _ in classes]

def residue_mask(values):
    return sum(1 << x for x in values)

tables = {
    ell: [
        [
            residue_mask(
                x for x in range(T) if (pow(2, a, ell) * pow(q, x, ell) - 1) % ell
            )
            for q in range(1, ell)
        ]
        for a in range(ell - 1)
    ]
    for ell in moduli
}
for a, period in enumerate(periods, 1):
    divisor = gcd(a, T)
    unit_mask = residue_mask(x for x in range(T) if gcd(x, divisor) == 1)
    lifts = sum(gcd(a, 1 + k * T) == 1 for k in range(period // T))
    weight = lifts * (denominator // period)
    rows = [tables[ell][a % (ell - 1)] for ell in moduli]
    for q_classes, total in zip(classes, totals):
        mask = unit_mask
        for row, q_class in zip(rows, q_classes):
            mask &= row[q_class - 1]
        row_weight = weight * bin(mask).count("1")
        total[0] += row_weight
        total[1] += a * row_weight

maximum = Fraction(max(max(A * s0, 2 * s1) for s0, s1 in totals), 2 * denominator)
assert maximum == Fraction(8693, 6)
assert maximum + 19 < 1468 and 2**1468 < 10**442
```
