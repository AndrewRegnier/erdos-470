# Coprime-to-three support 11 and 12

The two `Fang5Support{11,12}LargeProbe.jsonl` files in `~/.cache/lefttosolve470/subproblem-build` replay the roots `7;10;5,1,0` and `7;11;5,1,0`. A Python preorder scan matched every child to its parent and exhausted both trees. All counts below are arithmetic or trace observations.

| Support | States | Maximum depth | Trace SHA-256 |
| ---: | ---: | ---: | --- |
| 11 | 807,274 | 636 | `48530b38bfa6baa6d45dde81cabdb799ed62c2318d821680b610c160385f3543` |
| 12 | 670,998 | 405 | `5e7f76fcb9f9e19a297b4c7968aaa206ccf1cbe2ec390998dcf25b42b80713f7` |

## Exact predicates and starter sectors

Throughout, take odd, abundant inputs below $B=10^{21}$ with all proper divisors deficient, coprime to 3, and with the stated support. Write $a=v_5(n)$. Ranked saturation already requires 5. The products of $p/(p-1)$ for the first 11 and 12 odd primes starting at 7 are respectively $5663533044013/3009871872000$ and $11573306655157/6019743744000$, both less than 2.

For **no 7**, the ordered remainder after 5 starts at 9, so the exact root is `9;s-1;5,1,0` with `s` replaced by the support. If 11 were absent as well, the ranked saturation product for the remaining primes starting at 13 would be $11573306655157/6180270243840$ for support 11 and $47183480978717/24721080975360$ for support 12. Both are below 2. With 11 present and 13 absent, the same check at `15;s-2;5,1,0:11,1,0` gives $890254358089/468202291200$ and $47183480978717/24346519142400$, again below 2. Thus every no-7 case has 11 and 13, and the root with prefix `5,11,13` and cutoff 15 is sufficient after the two arithmetic checks. The broader no-7 root is cheap enough to generate directly.

| Predicate | Support 11 root | Support 12 root | Original states 11 / 12 |
| --- | --- | --- | ---: |
| $7\nmid n$ | `9;10;5,1,0` | `9;11;5,1,0` | 84 / 861 |
| $7\nmid n$, take 11 and 13 | `15;8;5,1,0:11,1,0:13,1,0` | `15;9;5,1,0:11,1,0:13,1,0` | 79 / 856 |
| $7\mid n$, $11\nmid n$, $13\nmid n$ | `15;9;5,1,0:7,1,0` | `15;10;5,1,0:7,1,0` | 24 / 422 |
| $7\mid n$, $11\nmid n$, $13\mid n$ | `15;8;5,1,0:7,1,0:13,1,0` | `15;9;5,1,0:7,1,0:13,1,0` | 18,795 / 25,974 |
| $7\mid n$, $11\mid n$, $13\nmid n$ | `15;8;5,1,0:7,1,0:11,1,0` | `15;9;5,1,0:7,1,0:11,1,0` | 129,539 / 129,642 |
| All of 7, 11 and 13 divide | `15;7;5,1,0:7,1,0:11,1,0:13,1,0` | `15;8;5,1,0:7,1,0:11,1,0:13,1,0` | 658,827 / 514,094 |

The no-11, no-13 sector has third prime 17. The ranked saturation products for third prime at least 19 are $2775498881101/1434705592320$ and $5646704620171/2869411184640$, respectively. The direct roots at cutoff 15 include the skip over 15 and this arithmetic tail. For deeper explicit prefix leaves, `fangFiveSupportPrefix_of_divisibility` and `pseudoperfect_of_fangSupportPrefix` supply the existing adapter through cutoff 33. [FangFiveSupportPrefix.lean](FangFiveSupportPrefix.lean)

### Raised valuation at 5

Use the roots with `5,a,0` to express $5^a\mid n$. The minimum products with all exponents initially one are 50,708,377,254,535 and 2,180,460,221,945,005. Multiplication by $5^{a-1}$ shows $a\le11$ and $a\le9$ respectively. On the no-7 side the tighter bounds are $a\le10$ and $a\le7$.

| Support | Predicate | Exact root | Complete states with joint and terminal rules |
| ---: | --- | --- | ---: |
| 11 | $5^9\mid n$ | `7;10;5,9,0` | 149 |
| 11 | $5^8\mid n$ | `7;10;5,8,0` | 891 |
| 11 | $5^7\mid n$ | `7;10;5,7,0` | 4,192 |
| 12 | $5^7\mid n$ | `7;11;5,7,0` | 269 |
| 12 | $5^6\mid n$ | `7;11;5,6,0` | 1,664 |
| 12 | $5^5\mid n$ | `7;11;5,5,0` | 3,343 |
| 12 | $7\mid n$, $11\nmid n$, $5^3\mid n$ | `13;10;5,3,0:7,1,0` | 4,828 |

The root `7;11;5,4,0` still had eight pending boxes at 8,501 states. For disjoint reductions take no-7 first, then use $a\ge7$ (support 11) or $a\ge5$ (support 12), then the no-11 cases at the remaining valuations. The raised roots cover the slightly broader predicates in the table. The principal residual has 7 and 11 with low $a$ and should next split on 13 and deeper prime prefixes. The 11/13-present sectors dominate both historical trees.

### Joint exponent comparison

Complete `--structure-only` comparison with `--fast --parity --prefix-bulk --last-prime`, adding `--joint-exponent` only in the second run. The two roots here allow either value of the 13 divisibility test.

| Support | Exact no-11 root with 7 present | Terminal only | Add joint exponent | Joint leaves | Python seconds before / after |
| ---: | --- | ---: | ---: | ---: | ---: |
| 11 | `13;9;5,1,0:7,1,0` | 18,789 | 14,618 | 707 | 15.32 / 12.59 |
| 12 | `13;10;5,1,0:7,1,0` | 26,301 | 19,173 | 907 | 15.58 / 12.87 |

The no-7 roots shrink to 62 and 424 states in joint mode. All Python probes above used the existing generator. The joint rule saves 22.2% and 27.1% on the matching no-11 samples, while the exponent-9 support-11 and exponent-7 support-12 roots have the same node count with or without it.

## Shared budget and primitive deletion screen

The strongest measured opportunity was an integer search sharing the **entire** exponent budget, with a primitive-divisor lower bound checked inside each branch. This is stronger than taking one pivot and bounding the rest independently.

- Form the slots from the old minima and ranked fresh primes at exponent one. Let $A$ be their minimum product and $R=\lfloor(B-1)/A\rfloor$. Every completion with extra exponents $h_i$ satisfies $\prod_i f_i^{h_i}\le R$, and its index is bounded above by the index at the floors $f_i$ with those same exponents. Enumerate increments at a pivot, charge $f_i^{h_i}$, and repeat. The independent-cap product can close a subnode early. The prototype retained boxes when it ran out of its 256-expansion budget. `exponentCapSlots`, `numericalFit_of_matches`, and the joint-cap `exponentCost`/`cost_pos_and_bound` arguments already give the alignment and shared inequality. A verifier needs recursive coverage of all pivot increments and the same integer cross-products. [RankedTail.lean](../RankedTail.lean) · [FangExponentCap.lean](../FangExponentCap.lean) · [FangJointExponentCap.lean](FangJointExponentCap.lean)
- For a known core $m$ and $r>0$ fresh primes, take an integer $z$ with $z^r\ge\lfloor(B-1)/m\rfloor$. The geometric mean of the first $k\le r$ fresh primes is at most $z$. Multiplicative AM–GM gives $\prod_{i\le k}(1+1/q_i)\ge(1+1/z)^k$. Deleting one fresh prime leaves a proper divisor with index at least $(\sigma(m)/m)(1+1/z)^{r-1}$ when $r>1$. Deleting one power of an old prime $p$ instead gives $(\sigma(m/p)/(m/p))(1+1/z)^r$. A lower bound at least 2 violates primitive deficiency. Within exact exponent enumeration, assigned fresh increments can also be charged against the product allowance before computing $z$. `Box.ClosedBelow` already provides the necessary proper-divisor deficiency premise, and `minimum_dvd` and `decrement_dvd` supply the old-core containment. The new ingredient is the multiplicative AM–GM lemma for the selected fresh primes. The resulting test uses integer cross-products. [BoundedSearch.lean](../BoundedSearch.lean) · [SearchRules.lean](../SearchRules.lean)

The projection scans each historical tree and replaces a closed ancestor by one terminal, skipping its listed descendants. It is a measure of removable work in the existing tree.

| Prospective prune | Support 11 descendants removed | Support 12 descendants removed |
| --- | ---: | ---: |
| Single-pivot joint cap | 93,466 | 87,026 |
| Exact shared budget alone | 176,266 | 154,888 |
| Whole-box primitive lower bound alone | 40,993 | 33,421 |
| Shared budget with primitive checks inside assignments | 220,247 | 189,033 |

The combined screen removes 409,280 states, leaving 587,027 and 481,965. It is the best measured route here toward fewer than 100 files. At the C4 size of 8,501 states per file, the combined remainder still needs at least 126 files by state count alone, down from 174. Reaching 100 at that size needs another 218,892 states removed or a checked improvement in per-file capacity. An attempted accounting-only fusion of composite skips and immediately arithmetic-closed prime takes saved no further states on these projected trees. The search should prioritize the shared-budget screen and measure stronger primitive constraints before committing to a full standalone partition.

## Resource bounds for replay files

The Mac C4 check used 346 seconds and 7,108,870,144 bytes peak RSS for 8,501 states and 81 blocks. It had 37,220 palette-prefix divisor entries, 3,576 parity-prefix entries, and no sweep actions or explicit point witnesses. The largest individual palette and parity prefix each had 64 entries. Support 11 reaches 480 and 864 per state, with a sweep witness of 250 weights. Support 12 reaches 432 and 384, with a sweep witness of 98 weights. C4 therefore serves as a stress reference, with a 4,000–6,000-state starting quota and blocks around 120–128 for the new files.

| Support | First subtrees fitting 6,000, before packing | Connector states | Largest at that quota | Palette / parity entries / sweep actions in that largest subtree |
| ---: | ---: | ---: | ---: | ---: |
| 11 | 415 | 687 | 5,981 | 79,870 / 9,750 / 603 |
| 12 | 272 | 441 | 6,000 | 40,798 / 20,764 / 511 |

The largest exact stress roots at quota 6,000 are `61;4;5,1,1:7,2,0:11,1,0:13,1,0:17,1,0:19,1,0:23,1,0` and `47;5;5,2,0:7,1,0:11,1,0:13,1,0:19,1,0:31,1,0:41,1,0`. The cheaper baseline starts above make better first files. At the C4 rate, linear state scaling gives roughly 16.7 hours of serial checking before pruning and 12.1 hours after the projected pruning. Work varies substantially by certificate type. Keep parity and `afterFreeze` transitions in connector blocks and estimate packed files using prefix-entry and sweep-action counts as well as states. [FangParityCertificate.lean](../FangParityCertificate.lean)
