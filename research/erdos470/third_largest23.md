# A third distinct prime above 23

**Every odd weird number would have at least three distinct prime divisors greater than 23.** The proof uses the [third-prime cutoff at 19](third_largest19.md), the [two-prime cutoff at 43](symbolic_prime.md), and the [six-distinct-prime exclusion](six_distinct.md). These are computational or published inputs. The new search uses exact integer arithmetic on the remaining smooth supports and allows arbitrary positive exponents on the smooth factors and on both exceptional primes. [Checker](third_largest23.py)

Suppose an odd weird number has at most two distinct prime factors greater than 23, and take a least one in that class. Every proper divisor is deficient. A perfect or pseudoperfect proper divisor would supply a representation by scaling, and a weird proper divisor would be a smaller number in the same class.

By the cutoff at 43, two distinct primes $p<q$ exceed 43. These must be exactly the primes greater than 23. By the cutoff at 19, the third-largest prime must be 23, since it exceeds 19 but is at most 23. The remaining distinct primes lie in $\{3,5,7,11,13,17,19\}$, of which at least four must occur by the six-prime result. Thus the smooth support is a subset of $\{3,5,7,11,13,17,19,23\}$ containing 23 and having size at least five.

There are 64 such supports. For 21 of them, the squarefree smooth minimum is already nondeficient, so a least counterexample cannot have that support. Another 21 remain deficient at the simultaneous saturated indices of all smooth primes and of the two smallest available exceptional primes, 47 and 53. For these supports it suffices to compare
\[
\prod_{r\in \mathcal S\cup\{47,53\}}r
\quad\text{and}\quad
2\prod_{r\in \mathcal S\cup\{47,53\}}(r-1).
\]
The saturated factors decrease with the exceptional primes, and every finite local index is strictly smaller than saturation. This leaves 22 smooth supports.

For each remaining support the [existing exact exponent-box tree](six_distinct.py) starts with the five, six, or seven smooth exponents open at one, two unfilled prime slots, and lower prime bound 47. The [interval lifts and deficiency bounds](six_distinct.md) apply independently of the number of fixed smooth factors. The [conditional parity tests](seven_distinct.md) use divisibility of a geometric divisor sum at an odd exponent. Each prime slot admits all sufficiently large primes and every exponent until a certified bound or representation closes its box. The traversal disables shortcuts for the 315 and 1155 anchors, and makes no assumption on the total number of prime factors beyond the enumerated support.

Run the checker from the repository root.

```sh
python3 research/erdos470/third_largest23.py --checkpoint-dir /tmp/cutoff23
```

The program reports completed and paused supports separately. Resuming with the same checkpoint directory preserves the pending boxes. A completed proof requires an empty stack for all 22 supports.

## Completed replay

All 22 stacks finished empty after 5,514,271 boxes. Every one of the 972,617 individually tested large primitive endpoints had an exact proper-divisor excess representation. The checker also certified 435,952 final-prime ranges in bulk. The largest support was replayed by checkpointing and processing disjoint pending frames. Its count is the sum of the visited initial segment and each resumed frame.

| Index | Smooth support | Boxes |
| ---: | --- | ---: |
| 1 | $(3,5,11,13,23)$ | 2 |
| 2 | $(3,5,11,17,23)$ | 4 |
| 3 | $(3,5,11,19,23)$ | 10 |
| 4 | $(3,5,13,17,23)$ | 105,654 |
| 5 | $(3,5,13,19,23)$ | 75,750 |
| 6 | $(3,5,17,19,23)$ | 4,402 |
| 7 | $(3,7,11,13,23)$ | 342 |
| 8 | $(3,7,11,17,23)$ | 219,631 |
| 9 | $(3,7,11,19,23)$ | 11,533 |
| 10 | $(3,7,13,17,23)$ | 2,155 |
| 11 | $(3,7,13,19,23)$ | 6 |
| 12 | $(3,7,17,19,23)$ | 45,612 |
| 13 | $(3,11,13,17,23)$ | 81,012 |
| 14 | $(3,11,13,19,23)$ | 72,915 |
| 15 | $(3,11,17,19,23)$ | 733 |
| 16 | $(3,7,11,13,17,23)$ | 831,399 |
| 17 | $(3,7,11,13,19,23)$ | 361,794 |
| 18 | $(3,7,11,17,19,23)$ | 1,192,470 |
| 19 | $(3,7,13,17,19,23)$ | 34,418 |
| 20 | $(3,11,13,17,19,23)$ | 6 |
| 21 | $(5,7,11,13,17,23)$ | 1,137 |
| 22 | $(5,7,11,13,17,19,23)$ | 2,473,286 |

The support index can be passed to the checker to replay a single line of this table.
