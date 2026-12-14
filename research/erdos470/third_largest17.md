# A third distinct prime above 17

**Every odd weird number would have at least three distinct prime divisors greater than 17.** This is an exhaustive computation using the earlier [cutoff at 43](symbolic_prime.md), the [six-distinct-prime exclusion](six_distinct.md), and their stated published inputs. The computation uses exact integer arithmetic and handles arbitrary positive exponents for all supported primes. [Checker](third_largest17.py)

Suppose the statement fails and choose a least odd weird number among those with at most two distinct prime factors greater than 17. Every proper divisor is deficient. A perfect or pseudoperfect proper divisor would make the number pseudoperfect by scaling. An abundant proper divisor that is weird would be a smaller member of the same class. The cutoff at 43 guarantees two primes greater than 43, so these are exactly the two primes greater than 17. Write them as $p<q$, with $p\ge47$ and $q\ge53$. The remaining support is a subset of $\{3,5,7,11,13,17\}$ of size at least five, since the six-prime theorem requires at least seven distinct prime divisors.

There are seven such smooth supports. Four have a nondeficient squarefree product and hence already give a nondeficient proper divisor. The support $(5,7,11,13,17)$ remains deficient even at the simultaneous saturated indices of those five primes and of $47,53$. This follows from the exact difference
\[
 \prod_{r\in\{5,7,11,13,17,47,53\}}r
 -2\prod_{r\in\{5,7,11,13,17,47,53\}}(r-1)
 =-8\,499\,985.
\]
Increasing either exceptional prime only reduces the upper index. The only remaining smooth supports are $(3,5,11,13,17)$ and $(3,7,11,13,17)$.

For each support, the [existing exponent-box tree](six_distinct.py) starts with all five exponents open at one, two unfilled prime slots, and lower prime bound 47. Its upper index saturates all open powers and uses the least possible primes in the unfilled slots. Its deficiency and interval tests use the same proper-divisor and least-counterexample conditions as in the [six-prime proof](six_distinct.md). Prime and exponent splits are disjoint and exhaustive. The [parity rule](seven_distinct.md) may also use a known divisor of a geometric sum to exclude an odd exponent in an open coordinate. The checker leaves anchor shortcuts disabled and uses neither a cap on the final exponents nor a separate two-prime completion solver.

| Smooth support | Boxes visited | Large primitive candidates tested | Certified by the low-sum check |
| --- | ---: | ---: | ---: |
| $(3,5,11,13,17)$ | 2 | 0 | 0 |
| $(3,7,11,13,17)$ | 7,995 | 534 | 534 |

Both stacks finished empty. The first support uses a stride-six parity step, after which the smooth minimum is abundant. The second support closed the 534 individually tested large primitive candidates by actual proper-divisor excess representations, and certified an additional 50 final-prime ranges in bulk. A replay restricted to the original modulus-six parity refinement also finished, using 2 and 9,891 boxes respectively. A further replay with parity refinement disabled finished in 5 and 9,897 boxes. These replays use the same interval and prime-branching machinery.

Run the exact checker from the repository root with the Python standard library.

```sh
python3 research/erdos470/third_largest17.py
```
