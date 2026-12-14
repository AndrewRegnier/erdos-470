# The factor nine in rank seven

Every odd weird number with at most seven distinct prime factors is divisible by 9. The new computation excludes exactly seven distinct primes with $v_3=1$, $5\mid n$, and $7\nmid n$. It uses the earlier six-prime exclusion, the three ranked prime bounds, and the existing exact divisor-coverage tests and their published small-number input. [Replay](seven_three_once.py) · [Six-prime input](six_distinct.md) · [Fourth prime above 17](fourth_largest17.md) · [Third prime above 23](third_largest23.md) · [Second prime above 43](symbolic_prime.md)

## The no-seven sector with 3 and 5

Take a least odd weird number in this sector. Every proper divisor is deficient. A pseudoperfect or perfect proper divisor scales to a representation of the number. A weird proper divisor either has at most six distinct primes, which the six-prime result excludes, or has the same support and remains in the sector. The sector includes exponent one at 5, so lowering that exponent does not leave the search domain.

Write the support as $3,5,c,a,b,p,q$ in increasing order. The ranked lower bounds give $(a,b,p,q)\ge(19,29,47,53)$ componentwise. No third prime $c\ge19$ is possible. It would force $a\ge23$, and the largest corresponding saturated upper index is
\[
\frac43\frac54\frac{19}{18}\frac{23}{22}\frac{29}{28}\frac{47}{46}\frac{53}{52}<2.
\]
Thus $c\in\{11,13,17\}$. If the exponent of 5 is one, replace $5/4$ by $6/5$. The minimum saturated prime choices for $c=13,17$ already fall short of two. At $c=11$ the saturated prefix through $p$ bounds $q\le58$. Exactly one support remains, with $(a,b,p,q)=(19,29,47,53)$. Its entire exponent box closes in one palette node.

For exponent at least two at 5, the following exact upper indices bound the prime allocations. Write $U/V$ for the saturated index before the final one or more primes, keeping the exponent of 3 fixed at one.

- For $c=17$, the maximal saturated prefix through $p$ is $2201245/1112832$. The strict inequality $Uq>2V(q-1)$ gives $q\le91$. This leaves 24 supports after the ranked floors and saturated comparisons, all with $a=19$.
- For $c=13$, the maximal saturated prefix through $b$ is $35815/18144<2$. Since $q>p$, the bound $Up^2>2V(p-1)^2$ gives $p\le\lfloor(2V+\lfloor\sqrt{2VU}\rfloor)/(2V-U)\rfloor\le152$. Enumerating the three ordered tail primes through $p$ leaves 101 prefixes from 15 choices for $(a,b)$. For each, the tree handles the final prime and all open exponents.
- For $c=11$, the saturated prefix through $a$ is bounded by $209/108$. The three remaining primes are all at least $b$, so $U/V>2(1-1/b)^3\ge2(1-3/b)$ and $b\le92$. There are 37 ordered pairs $(a,b)$ that can pass the saturated bound at the least possible $p,q$. Only $(19,29)$ has a saturated index at least two before those last two primes. When such a prefix still has a deficient minimum, split at the least next power of an open coordinate. This discards nondeficient proper minima and eventually makes the saturated index less than two on the viable boxes. A nonempty set of open coordinates cannot give saturated index exactly two, since the largest open prime divides the numerator but neither twice the denominator nor the fixed prime powers in it.

The 17 sector uses fixed-support exponent boxes. The 13 sector uses single-last-prime boxes. For 11 the checker first tries the exact [paired digit test](variable_digit_pair.py) and the [paired interval and low-excess certificate](fourth17_support4.md) where their inequalities hold. A failed certificate leaves the box in the ordinary exponent and prime tree. The single-prime stage also uses the [variable digit interval test](fourth_largest13.py). All traversals finished with empty stacks.

| Sector | Starting supports or prefixes | Visited boxes | Large leaves certified |
| --- | ---: | ---: | ---: |
| $v_5=1$ | 1 | 1 | 0 |
| $v_5\ge2$, $c=17$ | 24 | 642 | 11 |
| $v_5\ge2$, $c=13$ | 101 | 32,759 | 2,139 |
| $v_5\ge2$, $c=11$, $(a,b)=(19,29)$ | 1 | 836 | 32 |
| $v_5\ge2$, $c=11$, other $(a,b)$ | 36 | 22,705 | 425 |

Run `python seven_three_once.py` in the python-flint environment. The optional sector arguments are `17`, `13`, `11-special`, `11-other`, and `5-once`. [Exact checker](seven_three_once.py)

## Rank-seven corollary

At most seven primes and odd weirdness force exactly seven by the six-prime theorem. The [coprime-to-three replay](seven_without_three.py) excludes $v_3=0$, with 229 minimal candidates certified. Suppose $v_3=1$. If 5 is absent, the other six primes have ordered lower bounds $7,11,19,29,47,53$, giving the exact saturated upper bound
\[
\frac43\frac76\frac{11}{10}\frac{19}{18}\frac{29}{28}\frac{47}{46}\frac{53}{52}
=\frac{422742628}{217002240}<2.
\]
The positive cross-multiplied difference from two is $11261852$. If 5 and 7 are both present, only four prime factors exceed 7, contrary to the [fifth-prime bound](fifth_largest7.md). If 5 is present and 7 absent, the calculation above excludes the candidate. This leaves $v_3\ge2$.
