# Audit of the reduction to 26 seven-prime equations

**Verdict.** One invalid width inference in [sevenbranch](../pilot/sevenbranch.md) has been repaired. The available records reconcile to exactly 26 rows. The reduction still relies on earlier computer searches and a published small-number result. Neither the entire reduction nor the final row has a Lean certificate. This audit does not assert that rank seven is closed.

## Dependency graph

Arrows below go from prerequisites to conclusions. Paths starting with a filename alone in the first table refer to the parent research directory. The graph describes sufficient inputs for this proof, including inputs shared by different routes. “Recorded” means a source or report was identified, without a fresh independent enumeration here. “Reconciled” means the input/output accounting was checked. “Replayed” means a separate calculation tested the stated claim. Only the explicitly named Lean declarations are kernel results.

| Node | Prerequisites → result | Evidence and residual dependency |
|---|---|---|
| A | Odd weird → at least six distinct primes | [Publication](../../../six-prime-publication/proof/README.md), recorded Lean theorem. This excludes **through five**, not six. |
| B | A + Fang through 10²¹ + six-prime box search + 315/1155 anchor checks → at least seven | [six_distinct](../six_distinct.md), [anchors](../anchors.py). Multiple recorded traversals, including fresh runs with changed pruning. They share underlying methods. The finite lower-bound input is material because the search omits small leaves. |
| C | B + 61-smooth search + symbolic one-exceptional-prime traversal → at least two primes above 43 | [symbolic_prime](../symbolic_prime.md), [smooth search](../smooth_odd.py), [cofactor gap](../cofactor_gap.md). The 37 run covers all smaller smooth supports, then 41 and 43 require the named prime. The exceptional prime above 61 may have any exponent. Local smooth61.log reports 2,449,188 boxes and no open entries. Recorded mask counts and archived sources do not independently verify all endpoints. |
| D | B + C → third largest above 17. Add the primitive 19-present search and second-prime-11 exclusion → above 19. Add 23-present search → above 23 | [17](../third_largest17.md), [19](../third_largest19.md), [23](../third_largest23.md), [second prime 11](../seven_distinct.md). The 19 result alone is conditional on 19 being present. Take a least counterexample to the cutoff 19, apply the 17 result to force 19, then use the primitive result. The original second-prime-11 traversal predates the ranked floors, so this is not circular. Recorded. |
| F | B + C + D through 19 + covered 105 three-tail result → fourth largest above 13 → above 17 | [13](../fourth_largest13.md), [17](../fourth_largest17.md), [targeted continuation](../fourth17_support4.md), [variable digits](../variable_digit_boxes.md), [105](../anchor105_three_gaps.md). The 13 checks include a recorded second traversal without the stride shortcut. The 17 proof requires the separate continuation on 3,7,13,17. Verify its initial stack provenance in any full replay. |
| G | B + C + anchor and valuation cases → five primes above 7 | [fifth_largest7](../fifth_largest7.md), [315](../seven_anchor_315.py), [105 layers](../anchor105_two_gaps.md), [three-tail audit](../anchor105_three_audit.md), [empty prefix](../balanced_four_small.py), [remaining cases](../fifth_largest7.py). In rank seven this removes simultaneous 3,5,7. Do not use the covered 105 lemma alone when the first tail prime exceeds 30. Recorded. |
| H | B,C,D,F,G + second-prime-11 input + [three once](../seven_three_once.md) → exactly seven, 9 divides N, second prime 5 or 7 | The 3-once no-7 search has five reported parts including the 11-special pair. Its primitive hypothesis follows by descent within the specified sector. See direct checks below. |
| I | H → 5-sector seed and deficiency tests → 16 rank-seven targets | [sector](../pilot/sector.md), [fiveodd](../pilot/fiveodd.md), [auditfive](../pilot/auditfive.md), [rankseven](../pilot/rankseven.md). Seeds replayed, larger searches reconciled. |
| J | H → 7-sector 49 seeds + signed deficiencies + paired lift → 15 pairs, 44 targets | [sevenbranch](../pilot/sevenbranch.md) with repair below. Seeds and deficiencies replayed. Positive-target searches reconciled. |
| K | I + J → every proper divisor deficient → refinements → 27 rows | [sevennew](../pilot/sevennew.md) removes 32 targets. [fivefresh22](../pilot/fivefresh22.log) removes (31,22). Reconciled. |
| L | K + local square tests + independent (11,7) exclusion → 26 rows | [seven](seven.md), [independent11](independent11.py). The separate [sevenfresh](../pilot/sevenfresh.md) restrictions are needed for the four later square runs, not to count 26. Replayed those restrictions here. |

The arrows do not use rank36, the near-balanced quotient notes, dominant powers, density estimates, or any bounded pilot search as an unrestricted exclusion.

## Descent and support checks

In a divisor-closed counterexample class, take its least weird member. A perfect or pseudoperfect proper divisor gives a representation by scaling. Any other nondeficient proper divisor would itself be a smaller weird member. For an exact support or fixed rank-seven sector, dropping a prime invokes B. Lowering an exponent while retaining the support keeps the second prime and preserves a requirement of exactly one factor of 3. Use this descent on the whole 3-once sector before splitting by the exponent of 5. No descent through a non-hereditary exponent floor is needed.

With ordered prime floors 19,29,47,53 at positions 4–7 from C,D,F, saturation on 5,7,11,19,29,47,53 is below 2, so 3 is forced. With 3 exactly once and 5 absent, replace the first factor by 4/3 and retain 7,11 and those floors, still below 2. With 3 present and second prime ≥13, saturation on 3,13,17,19,29,47,53 is below 2. These comparisons are checked in [rank7_audit.py](rank7_audit.py). They bypass the coprime-to-three and second-prime-≥13 traversals at H. The second-prime-11 search remains necessary. Its 315 and 1155 skips are harmless since 5 is absent.

For an arbitrary survivor at H, only **proper divisors losing a prime** are immediately known deficient. This suffices for full-power prefixes in I and J. Even before primitivity, a nondeficient corner in a small-target search cannot extend to the target if each possible first increase adds more than the target. Indeed multiplying Y by p changes excess e to pe + σ(Y/p^vₚ⁽ʸ⁾). At K, I and J already give E ≤ 26. A nondeficient proper divisor with the same seven primes would add more than 26 on the first increase alone. This proves primitivity without using the later refinements.

## Repaired paired insertion

Write T=σ(m)−m, W=T−2L+1. The former argument inferred m−q≤W from 3q>W and W≥0.74m. As an inequality this fails even for odd m=1001, W=741, q=251. These are numerical parameters, not a proposed divisor set. The required implication holds at W≥3m/4. Then m−q<m−W/3≤W and 3q≤m+W also gives q≤W.

The independent audit generated the 49 pairs by saturation with the smallest eligible later primes and verified both exponent floors. It formed divisors by trial division and merged integer intervals in descending weight order. The minimum W/m was **137236/169911** at p=29, r=31, m=169911, L=27. All 196 existing-prime lifts passed their original 0.74 and 0.26 inequalities. These only need to join the interval. The stronger ratio persists because W/m=σ(m)/m−1−(2L−1)/m is nondecreasing under divisibility for L≥1. Thus no old exponent or prime search changes.

[Rank7.lean](Rank7.lean) imports the unchanged Multi module. The new declarations are

* **pairedGap**. For a digit list starting with 1, choose an attained digit just below the requested quotient. If its two translated intervals leave a gap at the target, toggle 1. This gives the tight qG condition.
* **pairedPower**. For a seed of gap at most three, W≥3m/4, L≥1 and 3q≤m+W, every power of a fresh prime q≥3 preserves a seed with the same L and gap bound. The proof checks proper divisibility, distinctness and total as well as interval coverage.
* **pairedFringe**. Under the seed conditions, L≤m and positive m, a weird completion by an ordered fresh tail satisfying 7D≥24k at every full-power prefix has E<L. Here D=2m−σ(m) and k counts remaining primes. The proof derives the needed width from the tail index bound and propagates it through all powers. Missing sums below L are still a separate finite calculation.

The deficiency floors 11,7,4 at ranks 4,5,6 give 7D≥24k for k=3,2,1. [replayDef7.py](replayDef7.py) verified them in 133, 3,575 and 504,804 nodes with all exponents open from 2,1,1,1 and no parity skips. It uses the independently checked list of pairs from the rank-four log. For minimum n, upper index u/v, k missing primes starting at q and deficiency ≤d, telescoping gives 2−d/(nq) ≤ (u/v)(q−1+k)/(q−1), hence (2v−u)(q−1)n ≤ kun+dv. A deficient completion also requires nq deficient. Splits cover a fixed minimum and every larger exponent. For a fixed corner with no missing primes the deficiency is tested directly. No reliance on the earlier exceptional D=2,3 argument remains.

## Remaining accounting and risks

* **I.** The exact-5 audit independently recovered 22 seeds and replayed 4,489 exceptional-deficiency boxes. For higher powers of 5 the 30 seeds and 90 raises passed the separate audit. The 64 saved auditfive records agree with the log and contain no hits in 72,674,179 visits. The 195 baseline groups reconcile via five_extend, fivesquare, fivebound, fiveverify, five36, five11 and five11check. The manifest also retains (17,6,2), which is rank six and must be handled by B, not silently discarded as a seven-prime exclusion. The 5-odd excess-36 proof uses 9+27 or exactly two factors of 3, then v₅≡1 mod 4 and all remaining exponents even. Its alternate calculation shares some code. An independent replay of the large even-5 deficiency and positive-target traversals remains desirable.
* **J and K.** Reconstructing each seed's actual missing sums, subtracting completed signed rows and discarding 36 only for p=13 gives 44 triples. For 36 either 9+27 works or σ(9)=13 would divide 36. The 32 completed sevennew rows leave 12. The modulo-7 supplier check and 50 segmented prime comparisons passed. The p=31, E=22 line is complete at 7,703,284 visits. The later open p=29 line in that file is unrelated. Positive-target searches, especially the large E=14 branches, the E=26 exclusions, and fivefresh22 remain dependent on their original runs. Reconciliation cannot prove that the named source produced a historical log with assertions enabled.
* **L.** The existing standalone (11,7) run reports 342,261 nodes and 279,835,675 positions. The seven.sha256 files checked successfully. [replayFresh7.py](replayFresh7.py) independently excluded v₃=2 in the other four square rows using a stack, no exponent skips, a telescoping prime bound and direct endpoint inequalities. It checks each smaller even exponent below the specified floors using divisors of the geometric sums. The four stacks emptied in 120,313, 114,784, 212,897 and 444,650 nodes. For the two-prime test, with first base q and S=s(q²+q+1), D=2nq²−S, a possible final prime r needs r>S/D and S(1+r+r²)−2nq²r²≤E. This quadratic decreases there. Testing the largest allowed integer is necessary. The same reasoning handles the single remaining square. The proof uses odd E, an absent prime E, and hence coprimality of every local sum to N and E.
* **Evidence boundary.** A–H include large legacy computations. This pass did not independently reconstruct every anchor, symbolic cutoff, variable-digit certificate, or old checkpoint. A full independent proof package should pin Fang's exact external statement and boundary, replay B–H from fresh stacks with source and input digests, then independently replay the outstanding I–K positive and deficiency searches. The current hashes record observed files, not their time of generation. A result of last17 would still be conditional on this chain and on the downstream [square](squareclosure.md), [nine-row](nonsquare.md), [eight-row](fourrows.md), [three-case](threecases.md) and [sector](sector618.md) checks.

## Reproduction

From this directory, using the project python-flint interpreter and Lean 4.33.1 with the cached Mathlib dependencies, run serially with assertions enabled.

```sh
set -e
py="$HOME/.cache/lefttosolve470/python/bin/python"
nice -n 20 "$py" -B rank7_audit.py
nice -n 20 "$py" -B replayDef7.py
nice -n 20 "$py" -B replayFresh7.py
zsh checkRank7.sh
shasum -a 256 -c seven.sha256
shasum -a 256 -c rank7_audit.sha256
```

[Lean output](rank7lean.log) lists only propext, Classical.choice and Quot.sound across the three new theorems. The check rebuilds local imports in a temporary directory with one Lean thread. It relies on cached library objects. See the [accounting](rank7_audit.log), [deficiencies](replayDef7.log) and [square replay](replayFresh7.log) logs.
