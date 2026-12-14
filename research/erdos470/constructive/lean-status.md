# Evidence register for Erdős 470(i)

The [result index](RESULTS.md) records mathematical scope. This register records how the evidence was checked. A digest identifies files and does not certify the mathematics.

## Lean kernel checks

* [Run 217 build](check217.sh) and [log](lean217.log) verify 138 public declarations across 29 modules under Lean 4.33.1 with standard axioms and prebuilt dependencies. [Residue217](Residue217.lean) checks the finite bad-choice argument, exact floor test and implication given the cofactor bound. The [pooled proof](run217.md), including the growing-k extension, received an independent agent check. The [squarefree sweep](test217.md) has one implementation. The [prime windows](gap217.md) are written deductions. The [checkout inventory](sync217.md) found 25 Run 216 Lean modules and two helpers absent from the inspected commit. [Manifest](run217.sha256).

* [Run 216 isolated Lake build](check216.sh) and [log](lean216.log) verify [deficiency one and bottom fringe](One216.lean) and [central insertion](Central216.lean) with all prior milestone modules. Lean 4.33.1, 28 modules and 135 public declarations, warnings treated as errors, standard axioms only. [Sync inventory through Run 215](sync216.md) covers the original 19 targets and seven dependencies. The extended build adds two more local sources. Both rely on prebuilt caches.

* [Run 215 build](check215.sh) and [log](lean215.log) verify [primitive deletion and four-divisor stopping](Primitive215.lean) and [last-prime repair](Last215.lean) under explicit hypotheses, with standard axioms only. The recursive construction of the window is a written argument.

* [Run 214 serial driver](check214.sh) and [log](lean214.log) verify [Target214.trade and Target214.target](Target214.lean) using only standard axioms. These cover the endpoint trade and finite earlier-mass stopping rule. The prime distribution, interval input and dyadic estimates remain written proofs.

* [Run 213 serial build](check213.sh) and [log](lean213.log) verify [exchange](Exchange213.lean), [combined bridge](Master213.lean) and [small-excess floor lemma](Rigid213.lean) with standard axioms only. The bridge retains the explicit anchor, width, reserve and size hypotheses.

* [Run 212 serial driver](check212.sh) and [log](lean212.log) verify [pair merge, window and exclusion](Pairs212.lean) with standard axioms only. The final exclusion assumes the explicit finishing tests including Q<P² and E≥B.

[Recorded axiom output](halfLean.log) from [serial driver](checkRank7.sh) lists only propext, Classical.choice and Quot.sound or subsets. Runs 200, 202, 203 and 205 did not add Lean checks.

* [Run 211 build](check211.sh) and [axiom log](lean211.log) verify [reciprocal budget](Reciprocal211.lean), [ranked harmonic comparison](Harmonic211.lean), [weighted assembly](Weighted211.lean) and [fringe parity](Fringe211.lean) under their explicit hypotheses. Standard axioms only.
* [Run 210 build](check210.sh) and [axiom output](lean210.log) cover [merge](Merge210.lean), [bridge assembly](Assembly210.lean), [sparse continuation](Sparse210.lean), [absolute deficiency](Boundary210.lean), and the [minimal-step deletion theorem](Delete210.lean) via [both sides](Sides210.lean) and [equality](Equal210.lean). Only standard axioms appear. The strict b<C refinement is separate.
* [Power209.lean](Power209.lean) combines the two completion branches in allExponents. [Bridge209.lean](Bridge209.lean) verifies the composite injection, exchange and overlay lemmas. [Floor209.lean](Floor209.lean) proves the arithmetic deletion theorem conditional on StepBounds. [Build](check209.sh) and [axiom log](lean209.log) use standard axioms. Both missing derivations were completed in Run 210.
* [Propagate208.lean](Propagate208.lean) proves propagate, chainDvd, notWeirdChain and notWeirdFringe. [Single-threaded build](check208.sh) and [axioms](propagate208.log) show only propext, Classical.choice and Quot.sound. The divisor spacing, seed certificates, step widths and final margin remain hypotheses.
* [Repair207.lean](Repair207.lean) proves gapIffSteps, shortExcess, repairMargin and three non-weirdness results including notWeirdOfSquareMargin. [Serial Lean 4.33.1 driver](check207.sh) and [axiom report](repair207.log) use only propext, Classical.choice and Quot.sound. The result allows a selected list and odd multiplier not dividing the base. For an actual prime extension use all proper divisors. Coverage and gap hypotheses remain required.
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

* [Runs 206–207](run207.sha256) include two independent short-excess enumerations through C≤10⁸, one all-excess interval sweep through C≤10⁷ with a separate count check, and two exact clipped-power checks for [half-gap cutoffs](half207.md). The half-gap proof received separate reasoning review and has no Lean verification. [Offline checks](check207.py) validate records, examples and polynomial identities. They do not repeat the searches.

## Independently reviewed written arguments

[Run 205 packing](packing205.md) received separate reasoning checks of the 5/3 argument and 13/8 relaxed construction. The final proper-gap necessary condition is an additional written deduction. The [lift equivalence](extension205.md) and [linear theorem](linear205.md), including the polynomial expansion and inner jump, received separate reasoning checks. They rely on the stated hypotheses and earlier reductions.

[Quantitative packing](rigidity203.md) received separate reasoning checks of the terminal cases and equality transfer. The [three-prime argument](three203.md) received separate checks of the large-prime inequalities and fresh-power obstruction. The latter obstruction is elementary. The full three-prime classification also uses the finite searches and prior two-prime theorem. No universal exclusion of ties is claimed.

[Subquadratic first weak cutoff](barrier202.md) received separate reasoning checks of the equality classification, including the primitive case with R=N. [Paired controls](twins202.md) received independent review of the prime estimates and subset-sum argument. The [deficiency-five exclusions](run202.md) use ordinary parity and Jacobi-symbol arguments. No general exclusion of the earlier equality is claimed.

[Quadratic packing](packing200.md) received independent reasoning checks of the limiting cases, as did the [two-prime exclusion](rank200.md) for large p. The three-prime reduction remains a written argument with unresolved equations. The Cramér application is conditional.

[Moving moduli](moving470.sha256), [polynomial templates](schinzel194.sha256), [conditional construction](unbounded195.sha256), [packing](packing198.sha256) and [exponent six and parity](cutoff199.sha256) have written arguments with review or independent checks. The template review specifically checked the free-factor proof. Run 193's congruence argument has finite controls. None is an end-to-end Lean theorem.

## Run 208 written and computational evidence

[Proof and scope](run208.md) and [manifest](run208.sha256). An independent Run 209 reading checked the seven-term inner-gap and three-prime reductions, including clipping and case totals, accepting prior core sieves as inputs. The two small-cutoff charge traversals share 13 initial triples and independently enumerate 529 cases each. The 10^13 deletion-core search has a direct audit only through 100000. The [offline checker](check208.py) verifies the logged case sets, three seeds and 16 explicit witnesses. The broader odd-multiplier diagnostic is a single run. None of these searches is Lean-certified.

## Run 209 written and computational evidence

[Report](run209.md) and [manifest](run209.sha256). An independent reading checked the large-jump certificate and the four-case spread argument. The serial [desktop run](jump209.log) tested all fresh linear completions on 64 squarefree tails. [Offline checks](check209.py) verify the prime-scale hypotheses for the same 64 supports without enumerating composite layers. The finite prime-extension census has no second full replay. The cached open-math-agents target is parts.i, and no complete proof or submission is claimed.

## Run 210 written and computational evidence

[Report](run210.md) and [manifest](run210.sha256). The sparse converse, infinite primitive construction and rational-slope proof passed independent written review. [Offline verifier](check210.py) checks all four controls and both record seeds. [Serial enumeration](seeds210.log) has no second full replay. The original fringe counterexamples concern missing multiples, not missing actual excess.

## Run 211 written and computational evidence

[Report](run211.md) and [manifest](run211.sha256). The failed-start construction received an independent reading. The [seedless sieve](seedless211.md) uses classical estimates. The [three-exponent reduction](saturation211.md) is a written proof. [Offline checks](check211.py) corrected the preliminary mod 7 and mod 9 cases and verify the two seedless witnesses. The full seed census and fringe sweeps are single serial desktop runs.

## Run 212 written and computational evidence

* [Report](run212.md) and [saturation proof](saturation212.md) are written arguments. The m³ application and exponent bounds are outside Lean. [Prime exchange](cap212.md) and [dynamic construction](dynamic212.md) received separate scout review. The latter uses analytic prime-distribution inputs.
* [Fringe search](fringe212.py) and [log](fringe212.log) are single-implementation serial WSL evidence, without independent replay. [Dynamic tests](dynamic212.py) and [output](dynamic212.log) check finite initial blocks only. [Constant checks](check212.py) and [output](check212.log) check bridge arithmetic and the cap example. [Manifest](run212.sha256) covers source and evidence.

## Run 213 written and computational evidence

* [Independent 315 replay](replay213.md) with [code](replay213.py) and [output](replay213.log) passed both positive controls and agreed on all 822770 candidate supports. The 1155 subfamily remains single-run.
* [Adversarial tests](avoid213.py) and [output](avoid213.log), [exact initial blocks](ap213.py) and [output](ap213.log) ran serially on desktop WSL. [Report](run213.md) explains the arbitrary-exponent extension. These examples have one implementation.
* [Dense windows](dense213.md) and [robust seeds](seed213.md) are written arguments reviewed here, outside Lean. The Bringmann–Wellnitz structural theorem was checked against the source, including Definitions 3.1–3.2 and Theorem 4.2. The application of the Lean floor lemma to all prime powers uses the dense-block size estimate on paper. [Manifest](run213.sha256).

## Run 214 written and computational evidence

* [Independent audit](audit214.md) passes both [Run 213 dense statements](dense213.md), including the Bringmann–Wellnitz input. It proves sharpness for uniform windows, not for the actual excess.
* [Missing integers and prefix bounds](run214.md), [literature and first-block estimates](lit214.md) and [cube construction](cubes214.md) are written proofs. The missing-value bound, primitive stopping argument and estimates (1)–(4) received independent scout review. The final alternative is a written corollary. The first-block argument adapts Hisamoto’s scaled-digit idea and does not rely on his numerical threshold.
* [Single-implementation WSL sweep](test214.py), [scope and proof](test214.md), [output](test214.log) and [search hashes](test214.sha256) cover the indicated least-prime and size ranges. [Run manifest](run214.sha256).

## Run 215 written and computational evidence

* [Independent C++ replay](replay215.cpp), [log](replay215.log), [proof](replay215.md) and [hashes](replay215.sha256) confirm the two finite ranges in Run 214. The [P=3 search](short215.py) and [output](short215.log) give positive examples, with no exhaustion claim.
* The [descent](descent215.md) and [shifted-prime obstruction](cubes215.md) received independent scout checks of the analytic arguments. The [additional failed-jump estimate and applications](run215.md) are written corollaries. [Run manifest](run215.sha256).

## Run 216 written and computational evidence

* [Report](run216.md) separates the Lean statements from the analytic arguments. [Independent review](audit216.md) confirms the shifted-prime obstruction, and the moving-threshold corollary received a separate check. The [bounded-tail residue proof](residue216.md) is a written extension of the Lean bridge, without a separate end-to-end replay.
* [WSL search](small216.py), [output](small216.log), [coverage](small216.md) and [hashes](small216.sha256) establish finite minima. The new P=3,11 and ≥13 ranges have one implementation. [Readiness audit](sync216.md) performed no Git writes. [Run manifest](run216.sha256).

## Working protocol

Start with a falsifiable statement and a counterexample test. Use desktop WSL for heavy searches. Record the exact stopping condition, rejected inferences, scope and remaining assumptions. Package major results with a proof, independent check where available and a SHA-256 manifest. Prioritize Lean for reusable lemmas.
