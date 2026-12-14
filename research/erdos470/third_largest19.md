# Exactly two primes above 19 with 19 in the support

A primitive odd weird number divisible by 19 cannot have at most two prime divisors above 19. This uses the completed cutoff-43 and six-distinct exclusions, the completed seven-prime second-prime-11 sector, and eight targeted interval searches. Here primitive means every proper divisor is deficient. The reduction to a least odd weird number provides this condition. [Cutoff 43](symbolic_prime.md) · [Primitivity and six distinct factors](six_distinct.md) · [Targeted checker](third_largest19.py)

## Smooth support filter

The cutoff-43 theorem supplies two distinct primes above 43. Under the hypothesis here, these are the only primes above 19 and their ordered values are at least 47 and 53. The six-distinct result requires at least five smooth primes. Let $S$ be the support through 19, with $19\in S$. The possible sets $S$ have size five, six or seven.

If $\prod_{p\in S}(p+1)\ge2\prod_{p\in S}p$, the squarefree smooth core is a nondeficient proper divisor. Otherwise a necessary condition for abundance is
\[
 \prod_{p\in S\cup\{47,53\}}\frac{p}{p-1}>2.
\]
The two exact product comparisons leave the nine supports in the table.

| Smooth support $S$ | Total distinct primes | Search nodes | Large candidates |
| --- | ---: | ---: | ---: |
| $3,5,11,13,19$ | 7 | 2 | 0 |
| $3,5,11,17,19$ | 7 | 4 | 0 |
| $3,5,13,17,19$ | 7 | 7,250 | 505 |
| $3,7,11,13,19$ | 7 | 3,094 | 323 |
| $3,7,11,17,19$ | 7 | 3 | 0 |
| $3,7,13,17,19$ | 7 | 7 | 0 |
| $3,11,13,17,19$ | 7 | Covered by sector 11 | — |
| $3,7,11,13,17,19$ | 8 | 2 | 0 |
| $5,7,11,13,17,19$ | 8 | 7,281 | 770 |

The seventh row belongs to the completed seven-distinct sector with second prime exactly 11, whose recorded traversal took 942,008 nodes. The sector skips multiples of 315 and 1155. That skip is irrelevant to this row because 5 and 7 are absent from the support. None of the nine supports has either anchor. [Completed seven-prime sector](seven_distinct.md)

## Targeted replay

For each remaining support the checker opens all smooth exponents at one, gives the tree two unfilled prime slots and sets the minimum new prime to 47. The exponent-box splitting, saturated bounds, interval certificates and exact leaf tests depend on the number of unfilled slots and the supplied factors, so they apply to both support sizes in the table. The run uses the larger conditional parity moduli verified in the seven-distinct search. The tree enumerates the two slots directly and uses its ordinary single-prime interval and leaf logic. No invocation of the separate two-prime completion solver is needed.

All eight stacks finished empty after 17,643 nodes. The exact leaf routine certified all 1,598 candidates above Fang's bound with its interval and low-sum test. Replay from the repository root with `python research/erdos470/third_largest19.py`. This is an exact computation with the published small-number input used by the original tree. [Box and leaf proofs](six_distinct.md) · [General parity modulus](seven_distinct.md) · [Replay script](third_largest19.py)
