# The four-prime 105 fringe between $2m$ and $3m$

Let $m=105u\ge1155$, with $u$ odd and coprime to 105, and suppose the core has the interval property in the two-prime argument. Assume $2m-\sigma(m)=6$. Let $n$ be a nondeficient extension by four distinct odd prime powers at fresh primes $p_1<\cdots<p_4$, with $p_1>T-35=m-41$, where $T=\sigma(m)-m=m-6$. This note classifies which targets in a range near $2m$ can be represented by proper divisors of $n$. The actual excess of a weird completion in this sector would have to satisfy the classification. [Two-prime interval property](anchor105_two_gaps.md) · [Three-prime audit](anchor105_three_audit.md)

## An exact finite test for each target

Let $L\subseteq\{2,14,17\}$ be the set of **actual** missing proper-divisor sums of $m$ below 18. Complementation shows that the whole proper-sum set is $P=[0,T]\setminus(L\cup(T-L))$. The set of full core digits is $A=P\cup(m+P)$. In particular $2\in L$ because the core is odd and has only one divisor 1. If $11\mid m$, then $L=\{2\}$, since $14=3+11$ and $17=1+5+11$.

We have $m\equiv3\pmod{12}$ because $2m-6=192\sigma(u)$ is divisible by 24. The actual excess is congruent to 6 modulo 12 since $\sigma(n)$ is divisible by 12 and $n$ is odd and divisible by 3. Every target $e\equiv6\pmod{12}$ with $0<e<2m$ belongs to $A$. Indeed its largest possible value is $2m-12<T+m$. The possible missing residues in the two digit intervals and in the intervening gap $[m-5,m-1]$ all differ from 6 modulo 12. Every full core divisor is proper in $n$.

Now let $e=2m+12j$ and $0\le j$, with $e\le3m-121$. Since $p_1\ge m-40$, all three of $3p_1$, $p_1^2$ and $p_1p_2$ exceed $e$. Every weight within range is either a core divisor or a single terminal prime times a core divisor. The only positive core digit below 3 is 1. Thus a representation of $e$ can use at most two terminal layers, in each using just the scaled divisor 1. Conversely such layers are disjoint and all their weights are proper. Since the maximum of $A$ is $2m-6$, the exact test is

\[
e\text{ is attained}\quad\Longleftrightarrow\quad
e-p_i\in A\text{ for some }i\quad\text{or}\quad e-p_i-p_k\in A\text{ for some }i<k.
\]

For an individual prime $t$, $e-t$ is odd and at most $2m-81$, below the top reflected holes. If it is missing from $A$, then either $t>e$, or $t=e-17$ with $17\in L$, or

\[
t=e-m-h,\qquad
h\in J(L):=\{-4,-2\}\cup\left(((-6-L)\cup L)\cap 2\mathbb Z\right).
\]

The last case comes from the gap between the two intervals and the holes immediately on either side. Thus $J(L)\subseteq\{-20,-8,-4,-2,2,14\}$, and $J(\{2\})=\{-8,-4,-2,2\}$. These possibilities are also sufficient for the one-layer test to fail. A prime in either of the first two cases is too large to contribute together with any other terminal prime. For two primes from the last case the pair test reduces to $h_i+h_k-12j\in A$. The sum of two distinct elements of $J(L)$ is at most 16. At $j=1$ the only successful pairs are $\{14,-2\}$ and $\{14,2\}$ if present, giving 0 and 4. At $j\ge2$ there is no successful pair. This yields a finite affine obstruction for the full proper-divisor sum test in this range, including arbitrary exponents on the tail primes.

If $n$ is nondeficient, the saturated index bound gives $\sum_i1/p_i>3/m$. Were all four one-layer tests to fail, each prime would be at least $e-m-14$. Consequently every target satisfying

\[
\frac73m+14\le e\le3m-121,\qquad e\equiv6\pmod{12},
\]

is attained by a core digit and a single terminal prime. If $11\mid m$ one can replace 14 by 2 in the lower endpoint. This gives a second guaranteed interval beyond the initial range $e<2m$.

## The first boundary value $e=2m$

At $j=0$, coprimality with 105 reduces the possible center offsets $p_i-m$ to $-2,2,4,8$. The pair of offsets $-2,2$ represents $e$ by the two primes alone. A failure at $e=2m$ in a nondeficient extension therefore requires exactly three of the center offsets, either $(-2,4,8)$ or $(2,4,8)$.

To see why at least three are needed, with at most two center primes and no successful pair, the four increasing primes are termwise at least

\[
m-2,\qquad m+4,\qquad 2m-17,\qquad 2m+1.
\]

Here at most one of the large primes can be $2m-17$, and the rest are odd and greater than $2m$. On the two-center list the second offset cannot be 2 if the first is $-2$. For the four displayed lower bounds, the saturated index is below 2. Clearing the denominators in that comparison gives the numerator difference

\[
-10m^3+474m^2-1060m-816<0\qquad(m\ge1155).
\]

Larger true primes decrease the saturated product term by term. Four center primes would include the successful pair, so only the two displayed triples remain. In particular $e=2m$ is represented for the known cores $m=1155$ and $m=815634435$ whenever the extension is nondeficient. The first has only two prime center offsets and the second has none. The exact excess equation independently excludes both triples at $e=2m$ with arbitrary exponents. [Exact rational-lattice proof](anchor105_four_excess.md)

## Three positive offsets in the actual excess

The actual excess of a weird extension in this sector cannot equal $2m+12$, $2m+24$ or $2m+36$ either. For $j=1,2,3$ the same saturated product rules out at most two center primes. The smallest two center offsets are bounded below by $-2$ and $10$. The large primes are at least $e-17$ with at most one below $e$, so the four termwise lower bounds used at $j=0$ still apply. Below $10^8$ the only possible core is 1155, where at most two center values are prime in each of these cases. [Small-prefix sieve](anchor105_three_audit.md) · [Exact check](anchor105_four_positive.py)

Four center primes are also impossible at these actual excess values. Each would be at most $m+56$. The finite prime-power index is at least the exponent-one index at each prime, and $n\ge m(m-40)^4$. The checker verifies for $m\ge1155$ that

\[
(m-40)^4\left((2m-6)\left(\frac{m+57}{m+56}\right)^4-2m\right)>2m+36.
\]

The bracket is positive by the same inequality, so multiplying the lower index and size bounds is valid. Every case with four centers would have a larger actual excess. The left-side comparison after clearing positive denominators is checked by nonnegative coefficients about $m=1155$, with positive constant term. [Four-center polynomial](anchor105_four_positive.py)

For the remaining three-center case with $m\ge10^8$, write $h$ for the product of these exact prime powers, $A=(m-3)\sigma(h)$, $B=mh$, and $D=B-A$. The fourth prime power $q^a$ must solve $A\sigma(q^a)-Bq^a=E$, where $E=m+6j$. The bounded-exponent and saturated endpoint ratios of the three near prime powers yield $L\le A/D\le U$, with $m^2/2000<L$, $U<m^2$ and $D>16m^2$. Each exact exponent is 1, 2, 3, 4 or lies in the ray of exponents at least 5. The same identity as at $j=0$ puts $q$ in $[L-E/D,U]$ when $a=1$. When $a\ge2$, $q>A/D$ follows because $A>E$. Then $q-1$ lies in

\[
\left[L-\frac{4{,}000{,}000}{m^2}-\frac{250}{m^3},\ U\right].
\]

This uses $(A+E(q-1))/(Dq^a)\le U/L^2+E/(DL)$ and $E\le2m$. Both intervals are contained in $[L-1/(4m),U]$. The checker verifies that this common interval sits strictly between consecutive points of the same $1/h_0$ lattice used at $j=0$. It covers 125, 500 and 500 exponent boxes, respectively. Thus the smallest still possible missing actual excess in this late sector is at least $2m+48$. The obstruction examples below have larger auxiliary targets and do not contradict that statement. [Lattice argument at zero offset](anchor105_four_excess.md) · [Positive-offset checker](anchor105_four_positive.py)

For the sole small core $m=1155$, the entire range $2m<e\le3m-121$ closes. Its actual low fringe has $L=\{2\}$, so every large prime left by the affine test must exceed $e$. At most two center primes are still excluded by the four saturated lower bounds. Across $1\le j\le86$ there are 23 candidate triples and two center quadruples. Each quadruple has either a saturated index below 2 or an exponent-one excess already larger than its target. For each triple the five-bucket exponent partition gives numerical rational bounds $L,U$ and $D_{\min}>0$ in place of $D$. The checker verifies that there is no prime $q>e$ with $q\in[L-E/D_{\min},U]$ or $q-1\in[L-U/L^2-E/(D_{\min}L),U]$, covering the two possible final exponent cases. [Small-core checker](anchor105_four_positive.py)

## Actual holes in primitive abundant examples

The two rows give unrepresented targets within the exact affine range, even though the extension is primitive abundant and pseudoperfect.

| Core $m$ | Four terminal primes | Unrepresented target | Actual excess |
| ---: | --- | ---: | ---: |
| 1,155 | 1,213, 1,217, 1,223, 2,371 | 2,370 | 2,805,090,710,394 |
| 815,634,435 | 815,634,877, 815,634,881, 815,634,887, 1,631,269,361 | 1,631,269,314 | 885,139,021,440,031,016,674,661,420,789,186,334 |

In both cases the first three one-prime remainders are $m+2,m-2,m-8$, which fail by the missing core digit 2, the central gap and the reflected missing digit 2 respectively. The fourth prime and the sum of the two smallest terminal primes both exceed the target. The second example has an unrepresented target already at $2m+444$, or $(2+444/815634435)m$. This prevents a uniform coverage interval through that numerical multiple of the core using these layers. The hole is separate from the actual excess, which has a proper-divisor representation in each row. Neither example supplies a weird witness.

The following independent check verifies primality, exact primitive abundance, the hole remainders and a proper-divisor representation of the actual excess in both rows. The greedy part uses only divisors at least 25, and the exact bitset verifies the residual using smaller, disjoint divisors.

```python
from itertools import product
from math import gcd, isqrt, prod


def prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n) + 1))


examples = [
    ((3, 5, 7, 11), (1213, 1217, 1223, 2371), 2370, 2805090710394),
    ((3, 5, 7, 11, 547, 1291), (815634877, 815634881, 815634887, 1631269361),
     1631269314, 885139021440031016674661420789186334),
]
for core, tail, target, excess in examples:
    support = core + tail
    assert tuple(sorted(set(support))) == support
    assert all(p % 2 and prime(p) for p in support)
    m = prod(core)
    core_sigma = prod(p + 1 for p in core)
    prefix, prefix_sigma = 105, 192
    assert core[3] <= 30
    for p in core[3:]:
        assert prefix == 105 or p <= prefix_sigma - prefix - 35
        prefix *= p
        prefix_sigma *= p + 1
    assert core_sigma == 2 * m - 6 and gcd(m, prod(tail)) == 1
    assert tail[0] > m - 41 and 2 * m <= target <= 3 * m - 121
    assert target % 12 == 6
    assert tuple(target - p for p in tail[:3]) == (m + 2, m - 2, m - 8)
    assert tail[-1] > target and tail[0] + tail[1] > target
    assert all(not prime(m + offset) for offset in (2, 4, 8)) or m == 1155
    if m == 1155:
        assert tuple(offset for offset in (-2, 2, 4, 8) if prime(m + offset)) == (-2, 8)
    else:
        assert not prime(m - 2)
    n = m * prod(tail)
    sigma = prod(p + 1 for p in support)
    assert sigma - 2 * n == excess > 0
    assert all(sigma // (p + 1) < 2 * (n // p) for p in support)

    remaining = excess
    small = 1
    divisors = sorted((prod(t) for t in product(*((1, p) for p in support))), reverse=True)
    for d in divisors[1:]:
        if d < 25:
            small |= small << d
        elif d <= remaining:
            remaining -= d
    assert small >> remaining & 1
print("Both primitive abundant examples and their actual excess certificates verified")
```
