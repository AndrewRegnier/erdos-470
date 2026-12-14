# A finite certificate for the 22-prime minimum

An odd squarefree integer $n$ satisfying $\gcd(n,\sigma(n))=1$ and $\sigma(n)\ge2n$ has at least 22 prime factors. The lower bound follows from twelve explicit prefix cases. Each case uses a finite product of consecutive allowed prime ratios and one monotonicity argument for all larger primes. [Original search](coprime_squarefree.py)

Write the primes in increasing order. Coprimality is equivalent to $p\nmid q+1$ for every two primes $p<q$ of $n$. Indeed, $\sigma(n)=\prod_{q\mid n}(q+1)$. A prime cannot divide its own successor, and a larger odd prime cannot divide the successor of a smaller odd prime. For an increasing prime prefix $P$, let $b=21-|P|$ and $D=\prod_{p\in P}p$. For a cutoff $C$, take $r_1<\cdots<r_b$ to be the first $b$ odd primes at least $C$ satisfying $\gcd(D,r_i+1)=1$. If the actual remaining primes $q_1<\cdots<q_j$ all lie at or above $C$, they satisfy $q_i\ge r_i$ and $j\le b$. Since $(r+1)/r>1$ is decreasing for $r>0$,

\[
\frac{\sigma(n)}n\le
\prod_{p\in P}\frac{p+1}{p}\prod_{i=1}^b\frac{r_i+1}{r_i}.
\]

The right side relaxes all conflicts among the remaining primes. It also bounds the prefix on its own when there is no remaining prime.

For each row the upper product is strictly less than the last column divided by 1000. When the next prime falls below $C$, the column of smaller admissible primes lists every possibility, and appending any of them leads to another row. Starting from the empty prefix therefore covers every support of at most 21 primes. The two rows with cutoff 47 have different admissible tails because the longer prefix additionally excludes primes congruent to $-1$ modulo 37.

| Prefix $P$ | Cutoff $C$ | Smaller admissible next primes | Last tail prime $r_b$ | $1000$ times upper bound, rounded up |
| --- | ---: | --- | ---: | ---: |
| Empty | 11 | 3, 5, 7 | 97 | 1846 |
| 3 | 13 | 7 | 199 | 1879 |
| 3, 7 | 19 | None | 241 | 1975 |
| 5 | 13 | 7, 11 | 127 | 1874 |
| 5, 7 | 17 | 11 | 151 | 1940 |
| 5, 11 | 13 | None | 127 | 1998 |
| 5, 7, 11 | 23 | 17 | 163 | 1963 |
| 5, 7, 11, 17 | 31 | 23 | 191 | 1964 |
| 5, 7, 11, 17, 23 | 37 | 31 | 193 | 1982 |
| 5, 7, 11, 17, 23, 31 | 47 | 37 | 211 | 1969 |
| 5, 7, 11, 17, 23, 31, 37 | 47 | None | 211 | 1995 |
| 7 | 11 | None | 107 | 1925 |

For example, for prefix $(5,11)$ the tail used in the bound is

\[
13,17,23,31,37,41,47,53,61,67,71,73,83,97,101,103,107,113,127.
\]

With the two prefix primes included, this is the row giving the largest of the twelve upper products. The verification below uses integer multiplication and trial division only. In particular, the lower-bound certificate needs primality decisions only up to 241 and no recursive support search. This separates the finite arithmetic from the termwise comparison, which applies to primes of arbitrary size.

The search's first stopping condition bounds all remaining ratios by $(q+1)/q$ at the current trial value $q$. Its second condition uses the sharper ordered bound above. Both bounds decrease as the minimum trial value rises, so either strict failure closes the remaining tail. The fixed table uses only the second bound. [Original search](coprime_squarefree.py)

For sharpness, take the increasing support

\[
5,7,11,17,23,31,37,47,53,71,103,107,113,127,151,157,163,173,191,193,227,233.
\]

Its 22 primes give $n=6295335927605060249637258605490056946155$ and $\sigma(n)=12604529784811971852524997849312984563712$. They are coprime and $\sigma(n)-2n=13857929601851353250480638332870671402>0$.

```python
from math import gcd, isqrt, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


rows = [
    ((), 11, (3, 5, 7), 97, 1846),
    ((3,), 13, (7,), 199, 1879),
    ((3, 7), 19, (), 241, 1975),
    ((5,), 13, (7, 11), 127, 1874),
    ((5, 7), 17, (11,), 151, 1940),
    ((5, 11), 13, (), 127, 1998),
    ((5, 7, 11), 23, (17,), 163, 1963),
    ((5, 7, 11, 17), 31, (23,), 191, 1964),
    ((5, 7, 11, 17, 23), 37, (31,), 193, 1982),
    ((5, 7, 11, 17, 23, 31), 47, (37,), 211, 1969),
    ((5, 7, 11, 17, 23, 31, 37), 47, (), 211, 1995),
    ((7,), 11, (), 107, 1925),
]
prefixes = {row[0] for row in rows}
assert () in prefixes
for prefix, cutoff, children, tail_last, upper in rows:
    assert tuple(sorted(set(prefix))) == prefix
    n = prod(prefix)
    s = prod(p + 1 for p in prefix)
    assert gcd(n, s) == 1
    primes = [p for p in range(max(prefix, default=1) + 2, tail_last + 1, 2)
              if prime(p) and gcd(n, p + 1) == 1]
    assert tuple(p for p in primes if p < cutoff) == children
    assert all(prefix + (p,) in prefixes for p in children)
    tail = [p for p in primes if cutoff <= p]
    assert len(tail) == 21 - len(prefix) and tail[-1] == tail_last
    numerator = s * prod(p + 1 for p in tail)
    denominator = n * prod(tail)
    assert (upper - 1) * denominator < 1000 * numerator < upper * denominator
    assert upper < 2000

sharp = (5, 7, 11, 17, 23, 31, 37, 47, 53, 71, 103, 107, 113, 127, 151,
         157, 163, 173, 191, 193, 227, 233)
assert tuple(sorted(set(sharp))) == sharp and len(sharp) == 22
assert all(p % 2 and prime(p) for p in sharp)
n = prod(sharp)
sigma = prod(p + 1 for p in sharp)
assert gcd(n, sigma) == 1
assert sigma - 2 * n == 13857929601851353250480638332870671402
print("12 prefix cases verified, and an abundant coprime support of length 22 exists")
```
