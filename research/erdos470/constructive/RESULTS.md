# Erdős 470(i) research index

Status as of Run 205. The question is whether an odd abundant integer can fail to be a sum of distinct proper divisors. Rank means number of distinct prime factors. See [verification levels](lean-status.md) before using a claim. Earlier pilot notes are inputs only where explicitly cited.

## Complete resolution

None. No odd weird witness or proof of nonexistence is known here.

## Precise partial theorem

| Scope | Result and limits |
|---|---|
| Divisor coverage | [Two windows and multiple layers](internal.md) exclude specified tails. The gap-three Lean theorem needs the full seed and size hypotheses and 2k+2≤h. |
| Rank seven | [Dependency audit](rank7_audit.md) and [351 upstream cases](upstream7/README.md) support the reduction. [First square row](seven.md) and [square closure](squareclosure.md) exclude rank at most seven for odd weird squares subject to cited inputs. |
| Remaining nonsquare equations | [Nine exclusions](nonsquare.md), [four rows](fourrows.md), [three cases](threecases.md) and [sector closure](sector618.md) leave the rank-seven row starting 3,5,17 with excess 2. These calculations inherit the upstream assumptions. |
| Congruence limits | [Moving moduli](moving470.md) can coexist with primitive abundance and minimal divisor gcds. [Partial recovery](run193.md) determines the exact excess using specified congruences. The finite grids exclude only their tested targets. |
| Construction limits | [Polynomial templates](schinzel194.md) classify universal success on prime inputs under Schinzel H. They do not exclude exceptional inputs. |
| Deficient bases | [Two-prime construction](unbounded195.md) and [internal jumps](packing198.md) give a conditional route under Cramér for sufficiently large qualifying bases. One finite base alone is insufficient. |
| First reciprocal cutoff | [Packing and odd obstruction](cutoff199.md) gives exponent 6+o(1), excludes prime-power cutoffs for minimal odd strict-gap bases, and gives finiteness for two-prime cutoffs. The cutoff search through 8000 found no violation. |
| [Run 200](run200.md) | [Quadratic packing](packing200.md) improves six to two, with a strict power saving on deficiency. Under Cramér, unbounded first strict cutoffs suffice for infinitely many odd weird numbers. |
| [Two and three primes](rank200.md) | Two-prime cutoffs cannot even attain equality for odd deficient m free of proper strict-gap divisors. An infinite three-prime sequence of minimal bases needs cores of deficiency 4 or 5. Two searches exclude minimal bases of rank ≤7 with first cutoff in (8000,100000]. |
| [Run 202](run202.md) | [First weak cutoff](barrier202.md) gives R≤k^(2−c) for some c>0 on odd deficient inputs. Approaching exponent two at a first strict cutoff forces an earlier equality with at least three distinct primes. The analogous primitive weird result requires R=N. |
| Three-prime cores | [Two enumerations](run202.md) found only 5 and 9 at deficiencies 4 and 5 through 10^16. Neither extends. At deficiency five, square and squarefree k are impossible at every size under the separated-core hypotheses. |
| [Paired controls](twins202.md) | Odd primitive abundant pseudoperfect examples attain the quadratic scale with M=2 below their index. The accompanying deficient examples approach the crossing from below. |
| [Run 203](run203.md) | [First weak cutoff](rigidity203.md) has exponent 7/4+o(1). Larger first strict or primitive R=N cases force an earlier tie. Two traversals exclude three-or-more-prime ties through 55000. |
| [Three-prime ties](three203.md) | With no strict gaps, squarefree three-prime ties are impossible. A first nontrivial tie on three prime bases requires a square cutoff and lcm above 10⁸⁴. For any odd deficient base without strict gaps and deficiency ≤6, adding a fresh prime power cannot yield a deficient strict gap or a primitive abundant completion with exponent ≥2. |
| [Run 205](run205.md) | [Packing](packing205.md) gives 5/3+o(1) for first weak cutoffs. An infinite family passes the relaxed outside comparisons at 13/8 but fails the crossing. The exponent-one conjecture remains open. |
| Three-prime extensions | [Larger bases](extension205.md) reduce one lift to an exact prime-pair test conditional on a first tie. [Linear completions](linear205.md) exclude every fresh linear abundant completion as a weird witness in the deficiency-three case with the stated spacing and window hypotheses. |

## Unreviewed candidate

* [Local feasibility](feasibility.md) contains additional analytic and finite arguments. Use the separately reviewed results above for claims of record.
* The final rank-seven row is unresolved here. Only completed units checked by [the validator](validate17.py) count.
* Run 200 tests whether any odd deficient m has a divisor k with T_m(k)+1/k>2. Its nonexistence is a conjecture.

## Prior resolution

No prior resolution of the full problem is asserted. The [earlier Lean result](../../../six-prime-publication/proof/README.md) excludes rank through five. [Rank through six](../six_distinct.md) also uses published finite-range work and computation. Dickson's bounded-rank finiteness theorem is [prior work](https://doi.org/10.2307/2370405).
