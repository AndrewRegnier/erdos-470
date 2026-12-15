# Evidence register for Erdős 470(i)

The [result index](RESULTS.md) records mathematical scope. This register records how the evidence was checked. A digest identifies files and does not certify the mathematics.

## Run 238 evidence

| Verification level | Scope |
|---|---|
| Lean kernel | [Pool238](Pool238.lean) verifies sublist trimming, the gap after deletion and scaled pooling. The [driver](check238.sh) ran serially with RUN238_REUSE=1 on desktop WSL. The [log](lean238.log) records 50 modules and 200 public statements with Lean 4.33.1, warnings fatal and standard axioms. [Sources](sources238.tar.gz) and [manifest](run238.sha256). |
| Independently reviewed writing | [Audit 238](audit238.md) passed [Run 237](run237.md) and [desert excess](desert237.md) with the odd-input and failed-payment scope clarifications. |
| Computer-assisted | The [probe](probe238.py) and [log](probe238.log) test the empty interval for even bases only, with one implementation. |
| Pending written review | [Run 238](run238.md) covers single primes, prime powers, the two-group insertion argument and the exact empty-interval test. These results are outside the Lean milestone. |

## Run 237 evidence

| Verification level | Scope |
|---|---|
| Lean kernel | [Route237](Route237.lean) proves persistence and exclusion under the stated fresh-prime payments, including all repeated copies. The [driver](check237.sh) used RUN237_REUSE=1 on desktop WSL. The [log](lean237.log) records 49 modules and 197 public statements, Lean 4.33.1, warnings fatal and standard axioms. [Local sources](sources237.tar.gz) and [manifest](run237.sha256). |
| Independently reviewed writing | The [audit](audit237.md) passed the Run 236 range, prefix, prime-band and desert arguments. |
| Computer-assisted | The [desert probe](desert237.py) and [output](desert237.log) cover only the 1,035 specified consecutive-tail crossings, with one implementation. |
| Pending written review | The [arbitrary-Q descent and recovery](run237.md) and [desert deductions](desert237.md) subsequently passed [review](audit238.md). The latter use the Run 221 edge bounds and, for the second family, Siegel–Walfisz. |

## Lean kernel checks

* [Run 236 driver](check236.sh) and [serial WSL log](lean236.log) passed 48 modules and 194 statements on Lean 4.33.1 with warnings fatal and standard axioms. The WSL run reused the Run 235 build directory and compiled [Persist236.insertCopy](Persist236.lean) from source. This proves the finite repeated-prime window step from stated width and window hypotheses. The [Run 235 audit](audit236.md) passed. The [extended range and prefix estimates](run236.md), [early-band tests](bands236.md) and [support examples](early236.md) passed [Run 237 review](audit237.md). [Local build inputs](sources236.tar.gz) and [manifest](run236.sha256).

* [Run 235 driver](check235.sh) and [serial WSL log](lean235.log) passed 47 modules and 193 statements on Lean 4.33.1 with prebuilt dependencies, warnings fatal and standard axioms. The WSL run retained its build directory. [Last235](Last235.lean) proves last-digit coverage from early payments and complementary mass, spacing from central coverage, and a finite width comparison. The [Run 234 gap audit](audit235.md) and [abundancy audit](eightaudit235.md) passed. The odd bound 7.2 uses the [dual odd certificate](replay233.md). The general bound 8 also uses the [independent even replay](replay235.py) with [14,975 nodes](replay235.log). Lean does not verify the numerical bounds or search. The [propagation](run235.md) and [excess estimate](excess235.md) passed [Run 236 review](audit236.md). [Local build inputs](sources235.tar.gz) and [manifest](run235.sha256).

* [Run 234 driver](check234.sh) and [serial WSL log](lean234.log) passed 46 modules and 190 statements on Lean 4.33.1, warnings fatal and standard axioms. [Chain234](Chain234.lean) proves the finite cost cutoff, nesting and exclusion inequalities from stated numerical inputs. The [coupling audit](audit234.md) and [chain audit](chainaudit234.md) passed Run 233. The [gap exclusion](run234.md) and [smaller block proof](eight234.md) passed independent review in Run 235. The 7.2 odd bound uses the earlier dual support certificate. The all-weird bound 8 additionally uses the [even search](even234.py) with [15,029 nodes](even234.log) and [second implementation](replay235.py). Neither numerical bound is Lean-certified. [Local build inputs](sources234.tar.gz) and [manifest](run234.sha256).

* [Run 233 driver](check233.sh) and [serial WSL log](lean233.log) passed 45 modules and 186 public statements on Lean 4.33.1 with prebuilt dependencies, warnings fatal and standard axioms. [Unique233](Unique233.lean) verifies the finite comparison from the sigma and floor hypotheses and the numerical Full221 inequality. The [independent audit](audit233.md) passed the written 19.91 odd bound and 440000 cutoff. The computational 10.901 odd and 21.802 general bounds now have [two implementations](replay233.md) with [separate output](replay233.log). Lean does not certify these numerical bounds or searches. The [small-prime reduction](couple233.md) and [ordered violation argument](run233.md) passed independent written review in Run 234. [Local build inputs](sources233.tar.gz) and [manifest](run233.sha256).

* [Run 232 driver](check232.sh) and [log](lean232.log) passed 44 modules and 183 public statements on Lean 4.33.1 with prebuilt dependencies, warnings fatal and standard axioms. [Cut232](Cut232.lean) verifies the finite complement step given the divisor, size and coverage hypotheses. The [Run 231 audit](audit232.md) passed. The [lower cutoff and 19.91 bound](bound232.md) and [deletion comparison](run232.md) are written proofs. The stronger odd bound 10.901 uses one [serial WSL implementation](small232.py) with [52,949 nodes](small232.log), confirmed in Run 233 by a second implementation. The all-weird consequence 21.802 inherits that status. [Local build inputs](sources232.tar.gz) and [manifest](run232.sha256).

* [Run 231 driver](check231.sh) and [log](lean231.log) passed 43 modules and 180 public statements on Lean 4.33.1 with prebuilt dependencies, warnings fatal and standard axioms. [Prime231](Prime231.lean) derives primitivity and floors for primes through R³ from the Run 230 cube and payment assumptions. [Run 230 audit](audit231.md) passed. The [unrestricted relative bound](run231.md) and its numerical margins received an agent check. The [threshold refinements](threshold231.md) are separate written estimates. The [WSL run](rank231.md) was deliberately time-limited. [Local build inputs](sources231.tar.gz) and [manifest](run231.sha256).

* [Run 230 driver](check230.sh) and [log](lean230.log) passed 42 modules and 175 public statements on Lean 4.33.1 with prebuilt dependencies, warnings fatal and standard axioms. [End230.exclude](End230.lean) verifies the full finite implication including the size bound and complementation. [The explicit block supply](threshold230.md), [excess and primitivity](run230.md) and [finite cluster comparison](cluster230.md) are written proofs. The block estimates received an agent check, the removal of primitivity and separation argument subsequently passed [Run 231 review](audit231.md). [Run 229 Euler audit](audit230.md) passed. [Two rank-ten exclusions](rank230.md) use one serial WSL implementation. [Local build inputs](sources230.tar.gz) and [manifest](run230.sha256).

* [Run 229 driver](check229.sh) and [log](lean229.log) passed 41 modules and 172 public statements on Lean 4.33.1 with prebuilt dependencies, warnings fatal and standard axioms. [Window229](Window229.lean) proves the finite prime-only window unconditionally from its numerical size and prime hypotheses. [Run 228 audit](audit229.md) passed. The [new rank assembly and general spread](run229.md) are written proofs. The [frontier](finish229.md) and bounded searches have one implementation. [Source audit](clean229.md) identified untracked dependencies. [Complete local source bundle](sources229.tar.gz) and [manifest](run229.sha256).

* [Run 228 driver](check228.sh) and [log](lean228.log) passed 40 modules and 165 public statements under Lean 4.33.1 with prebuilt dependencies, warnings fatal and standard axioms. [Pair228](Pair228.lean) proves the short difference, modular sumset and integer lift for supplied pairs. Disjoint pair selection and conversion into divisor sums remain written mathematics. [Both Run 227 sieve arguments](audit228.md) passed review. The [spread and valuation proofs](run228.md) and [elementary construction](elementary228.md) await independent review. The [partial search](frontier228.md) has one serial WSL implementation. [Manifest](run228.sha256).

* [Run 227 driver](check227.sh) and [log](lean227.log) passed 39 modules and 162 public statements under Lean 4.33.1 with prebuilt dependencies, warnings fatal and standard axioms. [Dyadic227](Dyadic227.lean) checks the finite rational band budget and rank charge. [Thin-block audit](audit227.md) passed. The paired construction in [Run 227](run227.md) and the progression calculation for [cubefree inputs](sieve227.md) received agent checks. The wider applications, valuation and [smooth-divisor extension](smooth227.md) are written arguments. [Independent serial replay](replay227.md) confirms both arbitrary-exponent exclusions, leaving P=11 cubefree single-implementation. [Manifest](run227.sha256).

* [Run 226 driver](check226.sh) and [log](lean226.log) passed 38 modules and 160 public statements under Lean 4.33.1 with prebuilt dependencies, warnings fatal and standard axioms. [Sieve226](Sieve226.lean) verifies odd-exponent avoidance and the finite rational truncation inequality. [Sieve and valuation proofs](run226.md) received agent checks. [Mixed-class audit](audit226.md) passed. [Thin blocks](dense226.md) and the individual valuation bound await separate review. [Inverse searches](search226.md) have one serial WSL implementation per range. [Manifest](run226.sha256).

* [Run 225 driver](check225.sh) and [log](lean225.log) passed 37 modules and 158 public statements on Lean 4.33.1 with prebuilt dependencies, warnings fatal and standard axioms. [Block225](Block225.lean) proves the composite budget under the restricted prime range, the product size bound and the final relative inequality. The [squarefree transfer](run225.md) received an agent check. [Gap audit](audit225.md) passed. [Iteration](window225.md), [label refinements](cap225.md) and the mixed product separation are written deductions. Run 224’s report and digest were corrected. [Manifest](run225.sha256).

* [Run 224 driver](check224.sh) and [log](lean224.log) passed 36 modules and 155 public statements on Lean 4.33.1 with prebuilt dependencies, warnings fatal and standard axioms. [Cancel224](Cancel224.lean) verifies the common-factor cancellation and failed-product implication. [Higher powers and mixed construction](audit224.md) passed independent written review. The original check of [Run 224](run224.md) missed a large-factor error. Run 225 corrects the proof and withdraws the stronger jump threshold. The gap application passed review. [Control cases](test224.md) have one serial WSL implementation. [Manifest](run224.sha256).

* [Run 223 driver](check223.sh) and [log](lean223.log) passed 35 modules and 153 public statements with Lean 4.33.1, prebuilt dependencies, warnings fatal and standard axioms. [Cyclo223](Cyclo223.lean) proves geometric block divisibility and the signed norm congruence. [Tail audit](audit223.md) passed and derives a squarefree alternative. [Bounded-list and two-class arguments](run223.md) received agent checks. The residue-class count, [higher-power estimates](higher223.md) and [mixed construction](mixed223.md) are written deductions awaiting separate review. One serial WSL implementation tested the signs. [Manifest](run223.sha256).

* [Run 222 driver](check222.sh) and [log](lean222.log) passed 34 modules and 151 public statements on Lean 4.33.1 with cached dependencies, warnings fatal and standard axioms. [Norm222](Norm222.lean) proves the cyclotomic divisor and signed congruence. [Restart](audit222.md) and [restricted square proof](review222.md) passed independent written review after correcting the Burgess range. [Tail counts](run222.md) and the [last two-modulus extension](tiny222.md) await separate review. The [finite joint tests](phi222.md) have one serial WSL implementation. [Manifest](run222.sha256).

* [Run 221 driver](check221.sh) and [log](lean221.log) passed 33 modules and 149 public statements under Lean 4.33.1 with prebuilt dependencies, warnings fatal and standard axioms. [Full221.deletion](Full221.lean) closes the equality and h=3 cases under the stated minimality and roughness assumptions. [Run 220 rank audit](audit221.md) passed, with a written explicit exponent and [rational checks](audit221.py). [Rank eight](rank221.md) now has two implementations sharing a reduction. [Restart and squarefree construction](run221.md) and [cyclotomic construction](cyclo221.md) await independent written review. [Manifest](run221.sha256).

* [Run 220 driver](check220.sh) and [log](lean220.log) passed 32 modules and 148 public statements on Lean 4.33.1 with prebuilt dependencies, warnings fatal and standard axioms. [Weighted220](Weighted220.lean) verifies the scaled charge, cutoff and floor theorem for h≥4 away from b=C. [The boundary, short-tail and rank deductions](run220.md) are written mathematics. [Run 219 audit](audit220.md) passed. [Floor replay](replay220.md) was independent through seven, followed by a [second rank-eight implementation](rank221.md). [Fixed-P searches](search220.md) use one implementation. [Manifest](run220.sha256).

* [Run 219 driver](check219.sh) and [log](lean219.log) passed 31 modules and 145 public statements on Lean 4.33.1 using prebuilt dependencies, warnings fatal, standard axioms. [Cluster219](Cluster219.lean) verifies deleting the unit, pooled initial insertion and deferring tops under explicit width conditions. [Rank and group arguments](run219.md) are written proofs, with independent agent checks of the ambient-rank and group estimates. The [cutoff analysis](mass219.md) uses the shifted-prime estimate. [Floor enumeration](tree219.md) and [short controls](small219.md) each use one implementation. [Manifest](run219.sha256).

* [Run 218 driver](check218.sh) and [log](lean218.log) passed 30 modules and 141 public statements under Lean 4.33.1 with cached dependencies, warnings fatal and standard axioms. [Pocket218](Pocket218.lean) verifies the one-subset bridge and local translate bounds. The [two-prime proof and size extension](run218.md) passed independent written review. The [rank exclusion](def218.md) has [independent replay](rank218.log), the size sweeps have one implementation, and the [repair certificates](repair218.md) reuse the prior enumeration. [Manifest](run218.sha256).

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
