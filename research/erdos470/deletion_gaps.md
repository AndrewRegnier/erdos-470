# Simultaneous deletion gaps and exact carries

For every exact prime power $p^a\mid n$, delete the power and write $m=n/p^a$, $T=\sigma(m)-m$, and $g=\gcd(m,\sigma(m))$. The gcd-stride obstruction asks for a multiple of $g$ in $[0,T]$ missing from the proper-divisor subset sums of $m$. A missing multiple of $g$ also serves for every positive common divisor of $m$ and $\sigma(m)$. The carry test retains the exact residue and size of each layer sum. [Carry criterion and stride theorem](carry_layers.md)

The odd integers $8925=3\cdot5^2\cdot7\cdot17$ and $78975=3^5\cdot5^2\cdot13$ are primitive abundant and pass the gap test on every exact prime-power deletion. The table gives one missing sum $h$ for each deletion and the number of accepting carries at exponent $a$. In every row the core attains $g$ itself, and $g<h<T-g$.

| $n$ | Deleted $p^a$ | $m$ | $T$ | $g$ | Missing $h$ | Accepting carries |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 8,925 | 3 | 2,975 | 1,489 | 1 | 2 | 1 |
| 8,925 | 25 | 357 | 219 | 3 | 6 | 1 |
| 8,925 | 7 | 1,275 | 957 | 3 | 12 | 1 |
| 8,925 | 17 | 525 | 467 | 1 | 2 | 1 |
| 78,975 | 243 | 325 | 109 | 1 | 2 | 1 |
| 78,975 | 25 | 3,159 | 1,937 | 13 | 897 | 2 |
| 78,975 | 13 | 6,075 | 5,209 | 1 | 2 | 2 |

The hole at 897 is near the midpoint of $[0,1937]$. In fact the missing positive multiples of 13 in the lower half are exactly $897,910,923,936,949,962$. The actual number $78975$ is pseudoperfect. For $m=3159$ and $p=5$ its carry path $0\to1014\to1222$ uses lower digits 5070 and 5096, followed by proper top digit 1937. The first digit omits the core divisors 1, 3, 9 and 13, of total 26, from its full divisor sum of 5096. The second digit uses all core divisors and the top digit uses all its proper divisors. This gives the identity

\[
5070+5\cdot5096+25\cdot1937=78975.
\]

The carry test for $m=325$, $p=3$ first accepts at exponent 5. The shorter paths fail even though the exact five-layer test gives a representation. Also $8925$ has excess $6=1+5$, and $78975$ has excess $26=1+25$. Both excess representations independently certify pseudoperfectness by complementation.

## Reproduce the certificates

The code below uses only Python's standard library. Proper-divisor sums come from bitset addition. The carry part enumerates every next carry from each reachable current carry. The inequalities for the maximal proper divisors $n/p$ certify primitivity, since the abundancy index is nondecreasing under divisibility.

```python
from math import gcd, isqrt, prod


def divisors(n):
    return sorted({x for d in range(1, isqrt(n) + 1) if n % d == 0
                   for x in (d, n // d)})


def subset_bits(weights):
    bits = 1
    for weight in weights:
        bits |= bits << weight
    return bits


def attained(bits, target):
    return target >= 0 and bool((bits >> target) & 1)


def accept_counts(m, p, a, proper_bits, sigma):
    digits = proper_bits | (proper_bits << m)
    cap = (sigma - 1) // (p - 1)
    reached = {0}
    counts = []
    for _ in range(a):
        reached = {c for h in reached
                   for c in range((h + p - 1) // p, min(cap, (sigma + h) // p) + 1)
                   if attained(digits, p * c - h)}
        counts.append(sum(attained(proper_bits, m - c) for c in reached))
    return counts


cases = [
    (8925, [(3, 1, 2, [1]), (5, 2, 6, [0, 1]),
            (7, 1, 12, [1]), (17, 1, 2, [1])], (1, 5)),
    (78975, [(3, 5, 2, [0, 0, 0, 0, 1]), (5, 2, 897, [0, 2]),
             (13, 1, 2, [2])], (1, 25)),
]
for n, deletions, excess_certificate in cases:
    assert n % 2 == 1 and n == prod(p**a for p, a, _, _ in deletions)
    assert len({p for p, _, _, _ in deletions}) == len(deletions)
    excess = sum(divisors(n)) - 2 * n
    assert excess > 0 and sum(excess_certificate) == excess
    assert len(set(excess_certificate)) == len(excess_certificate)
    assert set(excess_certificate) <= set(divisors(n)[:-1])
    for p, a, hole, counts in deletions:
        assert divisors(p) == [1, p]
        assert sum(divisors(n // p)) < 2 * (n // p)
        m = n // p**a
        ds = divisors(m)[:-1]
        total = sum(ds)
        sigma = total + m
        g = gcd(m, sigma)
        bits = subset_bits(ds)
        assert attained(bits, g)
        assert hole % g == 0 and g < hole < total - g
        assert not attained(bits, hole)
        assert accept_counts(m, p, a, bits, sigma) == counts
        if m == 3159:
            holes = [h for h in range(g, total // 2 + 1, g) if not attained(bits, h)]
            assert holes == [897, 910, 923, 936, 949, 962]
            full = bits | (bits << m)
            assert attained(full, 5 * 1014)
            assert attained(full, 5 * 1222 - 1014)
            assert attained(bits, m - 1222)
    print(n, "passes every deletion gap test and has an accepting carry")
```
