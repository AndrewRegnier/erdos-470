# Evidence register for Erdős 470(i)

The [result index](RESULTS.md) records mathematical scope. This register records how the evidence was checked. A digest identifies files and does not certify the mathematics.

## Lean kernel checks

[Recorded axiom output](halfLean.log) from [serial driver](checkRank7.sh) lists only propext, Classical.choice and Quot.sound or subsets. Runs 200, 202, 203 and 205 did not add Lean checks.

* [Internal.lean](Internal.lean) covers two-window insertion, dynamic width and the fresh-prime theorem.
* [Multi.lean](Multi.lean) covers prefix divisibility, radius escape, prime powers and tail induction. For notWeirdHalf the hypotheses include Tail with lower bound ≥3, Seed with gap 3 and digit 1, h≥6 dividing 2m and σ(m), L≤h, 100h≤m, h(h+2L)≤2m, 50D≤m and 2k+2≤h.
* [Rank7.lean](Rank7.lean) covers pairedGap, pairedPower and pairedFringe. These lemmas do not certify all search rows.
* [Historical manifest](half.sha256) predates the updated upstream README. Preserve that distinction when checking the original hashes.

## Computer-assisted results

* Dual traversals of the [square cases](squareclosure.sha256), [nine rows](nonsquare.sha256), [eight rows](fourrows.sha256), [excess 2](threecases.sha256) and [excesses 6 and 18](sector618.sha256) depend on the [audit](rank7_audit.md). The [first square row](seven.sha256) has its own replay.
* [All 351 original upstream cases](upstream7/desktop195.sha256) are complete, including unreduced 197. [Offline record check](check200.py) verifies 161,048,259 reported nodes. The two upstream sets overlap.
* [Earlier upstream replay](upstream7/combined195.sha256) covers 350 standard records and one residue-assisted replay of case 197. [Offline check](upstream7/verify195.py) validates records, not a fresh traversal. No end-to-end Lean proof or complete final-row certificate is claimed.
* [Run 193](run193.sha256) and [Run 198](packing198.sha256) used direct reduced-grid controls. [Run 199](cutoff199.sha256) used rounded upper bounds and checked extremal prefixes. Cutoffs 5000 and 8000 lack an independent full replay.

* [Run 200](run200.sha256) has two C++ traversals with matching count bins and two exact Python checks of the small-prime branches using different truncations. The mathematical coverage arguments are in [the run summary](run200.md) and [cutoff classification](rank200.md).

* [Run 202](run202.sha256) uses two exact enumerations for odd D=4,5 cores, direct checks of the final equation and [independent first-crossing checks](check202.log) of finite examples. The residue search supplies one checked counterexample to a relaxed equation test. Its completeness is not used.

* [Run 203](run203.sha256) includes two searches through 55000 and two exact charge calculations on 529 cases. The latter share exponent clipping and the small-prime reduction. The D=2,3 sieve through 10¹² has one run and separate source review. [Offline checks](check203.py) verify records only.

* [Run 205](run205.sha256) includes 1,112 sampled products, 140,752 exact outside comparisons and 4,000 synthetic schedules. [Record checks](check205.py) include an independent enumeration of the 2025 sumset. No search establishes an actual first weak cutoff.

## Independently reviewed written arguments

[Run 205 packing](packing205.md) received separate reasoning checks of the 5/3 argument and 13/8 relaxed construction. The final proper-gap necessary condition is an additional written deduction. The [lift equivalence](extension205.md) and [linear theorem](linear205.md), including the polynomial expansion and inner jump, received separate reasoning checks. They rely on the stated hypotheses and earlier reductions.

[Quantitative packing](rigidity203.md) received separate reasoning checks of the terminal cases and equality transfer. The [three-prime argument](three203.md) received separate checks of the large-prime inequalities and fresh-power obstruction. The latter obstruction is elementary. The full three-prime classification also uses the finite searches and prior two-prime theorem. No universal exclusion of ties is claimed.

[Subquadratic first weak cutoff](barrier202.md) received separate reasoning checks of the equality classification, including the primitive case with R=N. [Paired controls](twins202.md) received independent review of the prime estimates and subset-sum argument. The [deficiency-five exclusions](run202.md) use ordinary parity and Jacobi-symbol arguments. No general exclusion of the earlier equality is claimed.

[Quadratic packing](packing200.md) received independent reasoning checks of the limiting cases, as did the [two-prime exclusion](rank200.md) for large p. The three-prime reduction remains a written argument with unresolved equations. The Cramér application is conditional.

[Moving moduli](moving470.sha256), [polynomial templates](schinzel194.sha256), [conditional construction](unbounded195.sha256), [packing](packing198.sha256) and [exponent six and parity](cutoff199.sha256) have written arguments with review or independent checks. The template review specifically checked the free-factor proof. Run 193's congruence argument has finite controls. None is an end-to-end Lean theorem.

## Working protocol

Start with a falsifiable statement and a counterexample test. Use desktop WSL for heavy searches. Record the exact stopping condition, rejected inferences, scope and remaining assumptions. Package major results with a proof, independent check where available and a SHA-256 manifest. Prioritize Lean for reusable lemmas.
