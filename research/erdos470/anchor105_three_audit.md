# Independent audit of the three-final-prime exclusion

The audited family is $n=105u p^a q^b r^c$, with $u$ odd and coprime to 105, $p<q<r$ fresh odd primes after the covered prefix, and $a,b,c\ge1$. The first prime of $u$, if present, is at most 30. Each later prime of $u$ is at most $W(v)=T(105v)-35$ for its preceding exact prefix $v$, where $T(m)=\sigma(m)-m$. Every nondeficient member of this family is pseudoperfect. The audit found no missing support or exponent case under these hypotheses. [Seed and interval proof](anchor105_two_gaps.md) · [Uniform three-prime checker](anchor105_three_powers.py)

## Reduction to the finite offset window

The seed property and the two interval joins already proved for two last primes apply to any deficient $m=105v>105$ that has the interval property. In particular $m\ge1155$ and $T\ge(29/35)m$, so $W=T-35\ge2m/3$. For a fresh prime $s\le W$, either $2s\le W$ and the ordinary interval lift works, or $s>W/2$ and $m-s\le W$. In the latter case $s\le W<m$ because the base is deficient, and the shifted-interval argument works. These proofs use exact lower and upper divisor layers for every exponent. At any nondeficient covered prefix, stop and scale its representation of the target, which is attained by stride-three coverage. This stop is needed before using $W<m$. The argument handles every prime of the relaxed covered prefix after its first seed. [Two interval lifts](anchor105_two_gaps.md)

If $u=1$ and $p\ge31$, the three smallest possible terminal primes are at least $31,37,41$. Even the limiting abundancy is bounded by

\[
\frac{64}{35}\frac{31}{30}\frac{37}{36}\frac{41}{40}
=\frac{47027}{23625}<2.
\]

If $p\le29$, it is a seed and every exponent lifts the interval. If $u>1$ and $p\le W$, the preceding paragraph gives the same conclusion. The two-terminal-prime proof then applies from $mp^a$ because it only requires the interval property of its input core $105v$. A nondeficient input core is already pseudoperfect. [Two-prime closure](anchor105_two_gaps.md)

It remains to take $m=105u\ge1155$ deficient and $p>W$. Write $D=2m-\sigma(m)$. The three saturated prime-power indices and nondeficiency of $n$ give

\[
\frac{D}{2m}<1-(1-1/p)(1-1/q)(1-1/r)
\le \frac1p+\frac1q+\frac1r<\frac3p.
\]

The first inequality is strict even when $n$ is perfect, since all finite prime powers have index strictly below saturation. Also $D=210u-192\sigma(u)\equiv6\pmod{12}$. If $D\ge18$, then $pD>18W\ge18((29/35)m-35)>6m$ for $m\ge1155$, contradicting the bound above. Hence $D=6$ and $W=m-41$, which gives $p\ge m-40$. Inserting $1/p,1/q\le1/(m-40)$ into the reciprocal inequality yields

\[
r<\frac{m(m-40)}{m-120}=m+80+\frac{9600}{m-120}<m+90.
\]

The offsets of $p,q,r$ from $m$ are therefore among the even integers in $[-40,90)$ coprime to 105. They are distinct and increasing. The large-prefix checker's support set is a relaxation that includes every such prime triple. The arithmetic test for the small prefix uses a possibly wider set of primes within the same finite range, which also gives a valid relaxation.

## Exponent boxes and polynomial certificates

Each box records an exponent vector $e$ and a set of free coordinates, which may take any exponent at least their current value. At a fixed coordinate for prime $s=m+k$, the multiplicative factors in the numerator and denominator of the index are $1+s+\cdots+s^{e}$ and $s^{e}$. At a free coordinate, saturation replaces them by $s$ and $s-1$. This is precisely the polynomial difference computed by `diff` after comparing the index with 2. All denominators are positive throughout $m\ge10^8$. Translating the difference polynomial by $10^8$ and checking a strictly signed constant term with weakly signed higher coefficients certifies its sign for the entire half-line. Zero polynomial is handled separately. A box with saturated index at most 2 has no abundant member. If the lower corner is nondeficient and has a certificate, its divisor representation scales to every higher point of the box. If neither applies, fixing one free exponent at its current value or raising its lower bound by one gives an exhaustive disjoint split. Both searches completed and their finite trees certify every branch they split. [Polynomial and numerical checks](anchor105_three_powers.py)

For the polynomial digit test, $T=m-6$ because this branch has $D=6$. Constant digits $d\ge0$ with $d\notin\{2,14,17\}$ and $d\le10^8-24$ lie in the guaranteed low fringe or central interval. Their complements in $m-6$ are proper digits as well. Adding the full core divisor $m$ produces exactly the additional family used by `full`. These conditions concern integers known to be attained and permit all core divisors in the selected layers. Horner reconstruction verifies the sum polynomial exactly. Its successive layer weights start at 1 and multiply by one selected terminal prime at a time. Their valuations stay within the fixed exponent vector, and the final weight uses strictly fewer factors than the full terminal product. Therefore each selected divisor is proper in the completed number, including if its core digit uses $m$. The weights are distinct and the cofactor primes are coprime to the core, so the layer divisor sets are disjoint. The exact excess representation certifies pseudoperfectness by complementation. In the exponent-one checker there are two multiplications and three available terminal factors, so the same properness argument applies. Its separate negative-polynomial shortcut is sound because the integer inequality on the leading and linear coefficients gives $c_2m+|c_1|\le-1$ and $|c_0|<m$. [Exponent-one checker](anchor105_three_offsets.py) · [Exponent-box checker](anchor105_three_powers.py)

The small branch sieves all $u\le\lfloor(10^8-1)/105\rfloor$ and checks $35u-32\sigma(u)=1$. Its sole root is $u=11$, giving $m=1155$. The same exponent-box partition is used with exact rational saturated indices. The numerical digit reconstruction verifies the excess at the covered endpoints, including the strict properness bound on the top layer. A saturated equality at a wholly fixed corner means a perfect integer, which is pseudoperfect directly. In output, `deficient rays` also allows a nonabundant equality and should be read in that sense. [Small-prefix checker](anchor105_three_powers.py)

## Reproduction and a concrete large prefix

The exponent-one script completed 4,060 offset triples, with 3,661 deficient by its sign shortcut and 399 represented. The full script completed 4,320 boxes, with 3,713 nonabundant saturated bounds, 477 certified endpoints and no open boxes. It also completed 680 small-prefix supports with 71 represented endpoints and none open. Run with assertions enabled. [Exponent-one script](anchor105_three_offsets.py) · [Full script](anchor105_three_powers.py)

The following independent check recomputes the small-root sieve using smallest-prime factorization and verifies a concrete large-prefix certificate without importing either search. Here $m=105\cdot11\cdot547\cdot1291=815634435$ is the known larger deficiency-six core. The seed 11 and later primes 547 and 1291 satisfy the relaxed prefix fit bound. At offsets $(-32,-26,-4)$, the excess is

\[
11774+815634403\,(2844+815634409\cdot112).
\]

The three unscaled digits lie strictly inside the guaranteed core interval. Trial division verifies the three terminal primes. This is a concrete nonvacuous point in the large-prefix branch. [Deficiency-six cores](anchor105_equation.md)

```python
from array import array
from math import gcd, isqrt, prod

limit = (10**8 - 1) // 105
spf = array("I", range(limit + 1))
for p in range(2, isqrt(limit) + 1):
    if spf[p] == p:
        for v in range(p * p, limit + 1, p):
            if spf[v] == v:
                spf[v] = p
sigma = array("I", [0, 1]) + array("I", [0]) * (limit - 1)
pp = array("I", [0, 1]) + array("I", [0]) * (limit - 1)
roots = []
for u in range(2, limit + 1):
    p = spf[u]
    v = u // p
    pp[u] = p * pp[v] if spf[v] == p else p
    sigma[u] = ((p * pp[u] - 1) // (p - 1)) * sigma[u // pp[u]]
    if u % 2 and gcd(u, 105) == 1 and 35 * u - 32 * sigma[u] == 1:
        roots.append(u)
assert roots == [11]

core_support = (3, 5, 7, 11, 547, 1291)
m = prod(core_support)
core_sigma = prod(s + 1 for s in core_support)
assert (m, core_sigma) == (815634435, 2 * 815634435 - 6)
assert 11 <= 30 and 547 <= 2304 - 1155 - 35
assert 1291 <= 2304 * 548 - 1155 * 547 - 35
p, q, r = (m + offset for offset in (-32, -26, -4))
assert all(all(s % d for d in range(2, isqrt(s) + 1)) for s in (*core_support, p, q, r))
assert gcd(m, p * q * r) == 1 and m - 40 <= p < q < r < m + 90
assert all(18 <= d <= core_sigma - m - 18 for d in (11774, 2844, 112))
assert 11774 + p * (2844 + q * 112) == core_sigma * (p + 1) * (q + 1) * (r + 1) - 2 * m * p * q * r > 0
print("Small roots and concrete large-prefix certificate verified")
```
