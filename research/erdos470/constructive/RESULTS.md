# Erdős 470(i) research index

Status as of Run 274. The question is whether an odd abundant integer can fail to be a sum of distinct proper divisors. Rank means number of distinct prime factors. See [verification levels](lean-status.md) before using a claim. Earlier pilot notes are inputs only where explicitly cited.

## Direct witness search

[Run 274](run274.md) found no low-excess hit in 35,181,119 final exponent tests across four rank-eight prefixes and 45 rank-ten rows. Both closest neighboring samples are paid. These bounded searches close no rows. The note limits single-prime replacements and gives counterexamples to symmetry-only reductions.

[Run 273](run273.md) found no nontrivial odd almost-perfect z² through z≤10²⁶ with 3 or z≤10⁴⁸ without 3. The respective rank lower bounds are 7 and 10. If every exact exponent e has 3 dividing e+1, the rank is at least 244,258,344,856. [Seal readiness](sealcheck273.md) does not certify last17.

[Run 272](run272.md) excludes H=1 through p≤10⁶ for +2 in the p≡1 mod 8, a≡3 mod 16 branch and for E=16,36,64,100 below P. The +4, H≤25, a≥5 range closes through p≤50,000. No mixed-parity +2 witness with 3|N, N≡15 mod 16 and at least four odd exponents through N≤10²² or with core through 10¹².

[Run 271](run271.md) excludes H≡5,13 mod 24 for +4. The Pell-orbit search excludes +2 with H=1 in the p≡1 mod 8, a≡3 mod 16 branch through p≤50,000. For +4 with H≤25, a≥5 and p≤50,000 only ten H=21 rows survive. All 102,153 abundant candidates among 300,000 backward trials had payments. No witness.

[Run 270](run270.md) excludes H=1 for +4 at every exponent by an elementary descent. Only E=4 allows this square constant for 2≤E<p. No witness for E≡2 mod 4, 6≤E<P, through s≤10³⁰ at P=7, 10⁵³ at P=11 and 10⁸⁰ at P≥13 with at most 5, 4 and 5 odd-exponent primes respectively. Larger odd-exponent counts remain open.

[Run 269](run269.md) rules out +4 at a=5, H=1 by coprime factorization. For +4 with H=1, a≥53 and a≡5 mod 48. For E=8u² every prime of (a+1)/2 is 1 mod 4. All multiples of four in 4≤E<P are excluded through s≤10¹⁹, with s≤10⁵³ for multiples of eight. All 89,112 primitive beam candidates had explicit divisor-sum coverage. No witness.

[Run 268](run268.md) excludes E≡4 mod 8 with 4≤E<P through s≤10¹⁹ in N=p^a s², and through s≤10⁸⁰ for E≥12. Excess four requires rank ≥19 in the cubefree case. At rank ten the Euler prime must exceed 1000. The unrestricted rank-ten case remains open. No witness.

[Run 267](run267.md) bounds squarefree excess two below by rank 58 when 3 divides N and 23 otherwise. Both thresholds are sharp for abundance, the conflict graph and exact dyadic matching alone. No completion on 255,904 selected squarefree cores for even E<P. No excess two in the 15 mod 16 search through N≤10²¹ or with the core after deleting the two largest prime groups ≤10¹¹.

[Run 266](run266.md) forces a deficient prime jump for odd weird multiples of 165 with odd 5-adic valuation, and for further specified families. General interleaving has a conditional second-jump bound and an explicit spacing obstruction. The searches found no missing excess 2–63 in either skipped-prime sector within the recorded size and determinant ranges. No unrestricted exclusion.

[Run 265](run265.md) forces a prime jump on every odd weird multiple of 105 with odd 5-adic valuation. On 1155 a moderate first jump forces a restricted excess or a second jump above 1.9w²/D. The first target 2310 requires T>10²² with at least six distinct primes. On the higher-5 branch no E=2 or 14 through N=3·10¹⁹. For N=3z² and E=14 the search reaches z≤10²⁶. No witness.

[Run 264](run264.md) reduces odd weird multiples of 105 to small excess on a covered divisor or a prime jump. For multiples of 1155 all four core exponents are one and E≥2310. The first remaining target has an exact tail equation and prime restrictions. No absolute deficiency bound follows from fixed-radius maximality and primitive abundance alone. Seven deficient multiples above 1155 through 10^21 have D≤100. No witness.

[Run 263](run263.md) found no witness. At least prime 5 and rank ten, 161/206 rows are excluded. On the [45 remaining rows](join263.log) a divisibility-minimal witness needs missing excess below 58. At least prime 7 and rank 16, 327/447 rows are excluded. The [independent rank-15 review](audit263.md) passed. The new exclusions await review.

[Run 262](run262.md) excludes least prime ≥7 through rank 15. At rank ten a weird integer coprime to 3 must start with 5,7,11, with [76 prefixes open](join262.log). At least prime 7 and rank 16, 56 of 447 starting rows were excluded. No witness. The [Run 261 review](audit262.md) passed. The new results await independent review.

[Run 261](run261.md) extends the computer-assisted exclusion away from 3 through rank nine, without size, exponent or excess caps. [Written review](audit261.md) covers rank eight. The new rank-nine passes share code. At arbitrary rank the stated prime insertion condition forces excess below 58 on 98 specified radicals. No witness in the least-prime-3 samples. That sector remains open.

[Run 260](run260.md) excludes every odd weird number of rank at most eight coprime to 3 by a computer-assisted argument with two implementations of the finite checks. The least-prime-3 sector remains open. The separate selected rank-eight and rank-nine search found no excess from 2 through 199 and paid all 178,107 sampled larger excesses.

[Run 259](run259.md) found no witness in the tested gaps σ(g)<E<P(M) for g=3,15,315. With P(M)≥101 the weighted prime-support calculation requires M>10⁴⁶⁷ for g=3 and M>10⁹⁵ for g=15. For cubefree 2σ(z²)=3(z²+1), the [explicit infinite bound](tail259.md) is 1.170833 including the earlier finite estimate, above log(3/2). The cubefree case remains open.

[Run 258](run258.md) found no witness with excess 2g in the tested g=3,5,7,15 families. For 2σ(M)=3(M+1), least prime ≥7, the size exclusions reach M≤10²⁰ and square M≤10⁴⁸. If M is a square with every exponent plus one a power of a common prime, that prime must be 3 and over 1.56·10¹⁵ distinct prime factors are required. This includes cubefree squares. The general square and nonsquare cases remain open.

[Run 257](run257.md) found no missing odd E from 5 through 31 for 3|z and z≤10²³, or missing +5 through z≤10³¹. At +5 with 3|z and 5∤z the unrestricted rank floor is 8, increasing to 13 if every exponent plus one has a factor 3 or 5. No common prime-power index family survives at any rank. Unrestricted mixed exponents remain open.

[Run 256](run256.md) found no odd 3≤E<P for N=z² through z=10⁴⁴. For E=3 the [rank search](rank10-256.log) excludes ω(z)≤10 without size or exponent caps. The written argument excludes cubefree +3 at all ranks. When every exponent plus one has a factor 3 or 5, the [support calculation](labels256.log) requires at least 640 primes. Arbitrary mixed indices remain open.

[Run 255](run255.md) found exactly eight odd m in (10⁶,10¹⁸] with deficiency 1–50. All admit a divisor-sum proof excluding every fresh mp and mpq as weird. For +2 the new three-power calculation combined with Run 254 excludes N≡7 mod 16 through s=100000. For −2 only m=3 survives through s=10⁸ with at most two odd-exponent primes, or s=100000 with at most three. No unrestricted rank claim at fixed s.

[Run 254](run254.md) found zero odd low-interval candidates over 428,209,970 distinct selected (m,p) pairs. The smallest E below p was 30, paid both by 25+5 and by 7+23. [Two](mixed-254.log) [implementations](mixedreplay-254.log) exclude E=2 for N≡3 mod 8 through s=10⁸ and for N≡7 mod 8 through the same bound with at most two odd-exponent primes. Here s² contains all full even-exponent powers.

[Run 253](run253.md) found no witness among 402,480 two-prime closings above 10²¹. All 60 excesses in the central base gap were paid using p-scaled divisors. A [second implementation](replay253.log) confirmed that no fresh prime q>p yields weird mpq for the 130,144 selected (m,p) pairs. The search is finite in m,p.

[Run 252](run252.md) found no witness in two overlapping curve searches or 117,298 two-closer rows. For E=2 and a=3 every H>1 gives positive rational rank by an explicit section, so the rank-zero argument cannot extend. Integrality and the actual divisor sum remain unresolved.

[Run 251](run251.md) found no automatic witness in 4,430,158 deficient rows for ranks 8–12 or in paired swap searches at ranks 10–30. All reported extrema have [explicit divisor payments](pay251.log). The written Form 1 exclusion covers a=3 and H=1 only. Both repeated odd powers survive the scalar Form 2 tests with a synthetic divisor sum.

[Run 250](run250.md) found no odd N≡1 mod 4 satisfying σ(N)=2N+2 with s≤10⁸, where s² is the product of all full even-exponent prime powers. [Primary](wide-250.log) and [replay](replay-250.log) use the same mathematical reduction with no external cap on the odd-exponent primes or exponents. This finite result does not cover N≡3 mod 4. The separate small-deficiency search found no missing closing target.

[Run 249](run249.md) found no witness. The wide-gap search tested 388,656 bases and found no integer closing prime candidate. In the separate control all 8,546 probable-prime endings were representable. The simultaneous CRT search made 12,971,697 evaluations for targets 2, 4 and 6. Six abundant coprime reverse matches all failed at 11². A written construction explains why matching finitely many specified blocks in these examples can give false positives arbitrarily close to abundance.

[Run 248](run248.md) found no witness. The special-block search evaluated 103,713,138 candidates for σ(N)=2N+2. Two abundant coprime inputs passed the reverse test at the special primes and both failed at 5². The closest absolute excess in the separate crossing search was 6=1+5. [Explicit representations](verify248.log) rule out the listed near-misses. These finite searches do not decide the general equation.

## Audited abundancy bounds

**Every odd weird number satisfies σ(N)/N < 7.2. Every weird number satisfies σ(N)/N < 8.**

The [written proof](eight234.md) passed [independent review](eightaudit235.md). Both support computations have two implementations. See the [odd replay](replay233.md) and [even replay](replay235.log). These bounds use finite computation outside Lean.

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
| [Run 207](run207.md) | [Lean repair](Repair207.lean) proves pseudoperfection for every fresh linear abundant extension of an odd gap-free base C when the proper sums cover [L,C−d−L], E≥L and either C≥192L² or d≥13L. The exact short-excess interval can contain multiple primes. Two searches cover all 6,726 short-excess pairs through C≤10⁸. |
| [Proper gap](half207.md) | A divisibility-minimal odd deficient violation of the half-deficiency bound must satisfy the floor equation at every prime. Every offending complementary cutoff exceeds all full prime powers and has at least three distinct primes. |
| [Run 208](run208.md) | [Lean propagation](Propagate208.lean) excludes all fresh linear abundant completions of deficient prime-power chains satisfying the seed, width, finite fringe and final size conditions. No rank cap. |
| Inner gaps | The four-factor 13/8 configuration needs D(L)≥32 eventually. A minimal half-gap violation with three-prime cutoff requires a separated core of deficiency 4 or 5. The floor search excludes violations through 7·10^13. See [scope and dependencies](run208.md). |
| [Run 209](run209.md) | [Lean allExponents](Power209.lean) extends the Run 208 exclusion to arbitrary primitive abundant prime-power completions. For deficient pn crossing later, no final square margin is needed. |
| Large jumps | [Prime-scale certificate](run209.md) covers arbitrary exponents under the stated spacing and width conditions. It leaves a finite fringe on each fixed support. All 64 bounded tests repair every fresh linear completion. |
| Separated half-gap equations | [Reviewed spread bound](run209.md) forces r−p>√(6V/D(V))/10 in all four cases, conditional on the Run 208 reduction and core sieves. None of the four equations is fully excluded. |
| [Run 210](run210.md) | [Full bridge](Assembly210.lean) and [sparse restart](Sparse210.lean) give reusable windows at unrestricted exponents. [Boundary](Boundary210.lean) bounds absolute deficiency at a failed insertion. Primitive abundance and a sparse tail do not force deletion floors. |
| Minimal half-gap violation | [Lean deletion](Delete210.lean) derives the floor, positive remainder and saturation bound from minimality and one violating divisor step. No StepBounds hypothesis remains. |
| Deficiency five | [Rational slopes](run210.md) exclude simultaneous o(√x) deviations about any three fixed rational slopes for the separated (5,5) equation, x=2V/5. The general case is open. |
| Seeds coprime to 3 | [Enumeration](seeds210.py) gives 159 candidates through 10¹¹ meeting the propagation tests. Smallest 1301375075, smallest squarefree 39896441585. |
| [Run 211](run211.md) | [Weighted bridge](Weighted211.lean) replaces k/Q by the full reciprocal sum. Abundance pays the composite layers if DR≥2mG. [Harmonic bound](Harmonic211.lean) requires the actual rank inequalities. An infinite family defeats the inference from failed starts. |
| Actual fringe | [Parity theorem](Fringe211.lean) excludes 0<E≤σ(m) when D=h, 4h divides σ(m) and the seed radius is at most h/2. Larger fringe values remain open. |
| Separated (5,5) | [Integer saturation](saturation211.md) leaves only sorted exponent triples (2,2,2), (2,2,4), (2,4,6), subject to the Run 208 inputs. |
| Seed coverage | [Seedless examples](seedless211.md) escape the common-divisor criterion even with arbitrarily large least prime. The two examples through 10¹¹ coprime to 6 are pseudoperfect. |
| [Run 212](run212.md) | [Multiple pairs](Pairs212.lean) remove the first-scale cap under explicit finishing tests. The m³ family requires E below (3+ε)m³ up to rounding for weirdness. The [exchange lemma](cap212.md) separately removes Q<P² for the original merge with P>S, G≥2. |
| Seven fresh primes | [Serial exhaustive search](fringe212.py) plus bridge excludes all abundant 315T with seven distinct prime factors of T above 624 and no others, and the indicated 1155 subfamily, at arbitrary positive exponents. [Independent replay](replay213.md) confirms 315. The 1155 subfamily still has one implementation. |
| Dynamic windows | [Greedy seedless construction](dynamic212.md) gives an asymptotic window and an infinite primitive abundant pseudoperfect variant with unbounded least prime. |
| Separated D(V)=4 | [Successive saturation](saturation212.md) bounds sorted exponents by (3,5,9). Primes remain unbounded. No additional (5,5) tuple excluded. |
| [Run 213](run213.md) | [Lean bridge](Master213.lean) combines multi-pair starts and automatic payments with [injective exchange](Exchange213.lean) using a tail prime Q/P≤b≤P². [Unbounded adversarial product](avoid213.md) refutes forced starts even for composite pairs. Both explicit progression examples repair for every positive exponent choice. |
| Seedless windows | [Dense prime theorem](dense213.md) forces E<Q^γ for fixed γ∈(1/2,1) when Q≤exp(P) and the least prime P is sufficiently large. [Initial seed criterion](seed213.md) gives spacing Y−1 on specified dense supports. Both are written asymptotic proofs. [Independent audit](audit214.md) confirms the dense theorem and sharpness for contiguous windows. |
| Small excess | [Lean floor lemma](Rigid213.lean) determines the prime for each cofactor C when (p+2)E<2C, given linear or higher multiplicity. Oddness distinguishes the two cases. This applies simultaneously throughout the dense theorem’s remaining fringe. |
| [Run 214](run214.md) | Any large missing e forces ∑1/p over prime factors in [log e,e] to be O(1/log log e). Primitive weird N forces either a prefix below log Q of index 2−O(1/log log Q) with log Q≫P² for large P, or E<Q and all prime-power floor tests. [Lean stopping rule](Target214.lean) checks the finite insertion step. |
| Earliest dense primes | [First-block argument](lit214.md) gives radius O(X² log X), sharp for uniform windows. Extra prime mass gives O(X log² X). The actual-target version in [Run 214](run214.md) requires no earlier index bound for primitive N. |
| Simultaneous floor tests | [Prime cubes](cubes214.md) pass every test with superpolynomially small relative excess but E>Q. [Finite searches](test214.md) exclude E≤Q or E≤P² for P=5 through 10¹⁷ and P=7 through 10³¹. [Independent replay](replay215.md) confirmed both. |
| [Run 215](run215.md) | [Recursive descent](descent215.md) gives a proper prefix V with 2−I(V)≪√(log P/P) and window radius V^o(1) for primitive abundant N as P grows. After a failed jump with E≥B, a single remaining prime forces deficiency one and exponent one. |
| Absolute excess | [Shifted primes](cubes215.md) force Q>P^(2+c) for squarefree weird numbers at large P, and a positive reciprocal mass of even exponents for weird numbers below that bound. [Small examples](short215.log) pass all floor tests with E<Q at P=3 and are pseudoperfect. |
| [Run 216](run216.md) | [Lean equivalence](One216.lean) for deficiency one and prime p=m+s with 0<s<m−1. Weirdness is equivalent to missing s in proper m-sums. No qualifying odd almost-perfect m is known. |
| Moving threshold | For large P, E≤exp(P^(1+η)) and X=max(P,E), weirdness forces Q>X^(2+c) or positive reciprocal mass of even exponents above X. [Audit and construction](audit216.md) show why coprimality and relative accuracy alone cannot force superpolynomial Q. |
| Bounded tail | [Central insertion](Central216.lean) and [written residue argument](residue216.md) reduce failed jumps with k≥2 bounded to E/N≪_k B²/m² or p>R−2B with D=1 or D<k/2. For k=2,3,4 only D=1 survives outside that relative fringe. |
| [Finite minima](small216.md) | P=3 through 10¹³ gives exactly three E<P² examples, each E=6 and repaired. No E<2P in any reported range. New P=3 and P=11 runs are single-implementation. |
| [Run 217](run217.md) | At a failed descent step with arbitrary k≥2, E/N≪BD/m² or p>H with D=1 or 2≤D<k/2, D≪1+log k and Q≫km. Squarefree prefixes have D≡2 mod 4. The small relative fringe remains open. |
| [Squarefree floors](test217.md) | For 0<E<Q every prime below Q passes. Q passes iff E<D(N/Q). Failure costs log Q≥(1/2−o(1))P². All 313 short squarefree cases at P=3 through 10¹³ were repaired in one search. |
| [Almost-perfect link](gap217.md) | Either prime window suffices individually. Prime gaps o(x^((3−√5)/2)) and absence of odd weird numbers imply finiteness of odd almost-perfect numbers. |
| [Run 218](run218.md) | For primitive odd squarefree weird N as P grows with E≥B and two primes after a failed descent step, G*(m)>D/2. For D≥6 also E<(p+1)B. No global exclusion of these gaps is known. |
| [Size bound](audit218.md) | At squarefree failed steps with k≥2, log p≫P^(2+c) log P outside the relative fringe, and [also inside](run218.md) for log k=o(P^1.045 log P). |
| [Deficiency two](def218.md) | Odd squarefree m>3 with D=2 requires rank ≥25 (dual replay) and m>10^50 (one implementation). [Six seed families](repair218.md) explain all 24 earlier all-pass repairs under the stated tail restrictions. |
| [Run 219](run219.md) | Odd squarefree deficient half-gap violations require rank >P^(2+η) for large least prime P. At each minimal violation, [the cutoff](mass219.md) either exceeds that rank or starts beyond a near-perfect prefix of superquadratic rank. [General exponents](general219.md) give cutoff rank ≥P. |
| Group insertion | [Three or four remaining primes](run219.md) force a strict half-gap violation on some prefix or a smaller explicit gap with E<(p+1)B at a covered prefix. This leaves an interval below D/2. [Floor search](tree219.md) excludes squarefree violations through rank seven in one implementation. |
| Short repairs | [Missing progressions](small219.md) give a finite three-block coverage test, four residual offsets at two seeds and exact radii on two twin-prime examples. |
| [Run 220](run220.md) | Every odd squarefree weird number with sufficiently large least prime P requires ω(N)≫P^(2+c). No hypothesis on excess, rank or greatest prime. At arbitrary exponents a primitive input also has the positive even-exponent mass alternative. |
| Least-prime gap | [Generalized deletion](Weighted220.lean) and [written boundary proof](run220.md) force every prime of a minimal hG*>D violation to be a floor prime for 2≤h≤P−1. [Rank consequences](audit220.md) require squarefree cutoff rank >((P−1)²+2)/2 at h=P−1. The proposed bound through rank eight is [verified](replay220.md). |
| Short tails and small excess | [Run 220](run220.md) shows k<P and E≥B force a prefix violating (P−1)G*≤D. The small-excess case either restarts at a lower radius or requires ω(N)≫max(P,E)^(2+c) on primitive squarefree inputs. The universal gap bound is open. |
| [Run 221](run221.md) | [Independent audit](audit221.md) confirms the unrestricted squarefree rank theorem and derives the admissible exponent 161/80. The numerical check certifies constants only. [Full deletion](Full221.lean) covers all 2≤h<P. [Rank eight](rank221.md) passed independent replay without a size cap. |
| [Run 222](run222.md) | [Reviewed square theorem](review222.md) gives ω(N)≫P^(2+c) for all odd weird N with every positive exponent 2 modulo 6, for an unspecified absolute c>0. [Small excess](tiny222.md) also covers cubefree N=L s² with L squarefree, L≤P^2.06 and 2≤E<P. The mixed case in general is open. |
| Restart | [Independent audit](audit222.md) confirms B≤log E and the failed-jump deductions whenever the log index below log E is bounded away from zero. [Finite mixed certificates](phi222.md) apply at the listed least primes with gcd(N,σ(N))=1. |
| [Run 223 squarefree alternative](audit223.md) | On the original odd squarefree weird number, either n≫max(P,E)^(161/80), or both log E and log Q are ≥(1−o(1))P^1.00001. When log n≤P^1.00001/2 the second branch improves to ≫P^(161/80) log P. The old-fringe tail counts passed review. |
| [Bounded signed-error lists](run223.md) | At fixed exponent cap and sufficiently small c, rank ≤P^(2+c) forces a prefix whose signed error has O(1) possible square classes per fixed P,L. Cubefree actual excesses 2≤E<P have at most two classes per P,L. [Cyclo223](Cyclo223.lean) checks the general norm identity. |
| [Run 224](run224.md) | For mixtures of exponents 2 and 4, or uniform 6, the low-rank minimal full-power counterexample would require E/N≤m^(−Ω(P^0.04)) at the failed prefix m. The [Run 225 correction](run225.md) retains the relative estimate and withdraws the earlier jump threshold with denominator 2B. [Higher powers and mixed inputs](audit224.md) passed independent review. |
| [Run 225](run225.md) | At a failed covered prefix with D=o(m) and D/B→∞, E/N≤m^(−Ω(D/B)) if log k=o(D) or log log m=o(D), including squarefree primitive inputs. [Restricted exchange](Block225.lean) verified. [Gap audit](audit225.md) passes and handles all offending b>1. |
| [Run 226](run226.md) | When all exponents are odd and 2≤E<P, put δ=∏_{odd r prime dividing E}(1−1/(r−1)), Y=P^(2^(1/δ)). Then n≥(1−o(1))δY/log Y and Q≥(1−o(1))Y. At polynomial rank every odd squarefree weird N forces an odd √P-smooth divisor of 2N+E of log size ≫P^(161/80) log P. |
| [Inverse search](search226.md) | No tiny excess through rank 9 at P=5, rank 15 at P=7 or cubefree rank 33 at P=11. No size bound. [Mixed audit](audit226.md) confirms separation on the squarefree part of the product. |
| [Run 227](run227.md) | Under Run 225’s failed-prefix and full-power minimality assumptions, E/N≤m^(−Ω(D/B)) with neither logarithmic restriction. For D/B→∞ and p≤Y≤m^(2−ε), either k>DY/(4m), E≪Y² or Q≫mW/Y², where W retains full tail powers through Y. [Thin blocks passed review](audit227.md). |
| [Prime powers](sieve227.md) | Every cubefree odd weird N with 3 dividing E has rank ≫P^2.001. At unrestricted exponents and low rank this forces positive mass of higher even powers instead. [Smooth divisors](smooth227.md) give log W≫_C P² for the odd √P-smooth part W of σ(N) if log N≤CP². [Independent replay](replay227.md) confirms the P=5,7 exclusions. |
| [Run 228](run228.md) | On the low-rank minimal uniform-fourth-power input the tail through m^(2+δ) already spans ≥m^(1/2−o(1)). If Q−p≤H then E≤m^(3/2+o(1)). For cubefree odd weird inputs and any b<2 close to 2, sufficiently low rank forces v₃(σ(N))≫P^b and simultaneous valuations outside a small reciprocal exceptional set of split primes. [Run 227 sieve and smooth audit](audit228.md) passed. |
| [Elementary windows](elementary228.md) | A written prime-only start gives radius O(X(X/n+log X)) at n≥K X^(2/3), with weaker descent error O(P^(−1/3)). [Rank-ten frontier](frontier228.md) forces 5005 dividing N at P=5 and 2≤E<5, with that branch unfinished. |
| [Run 229](run229.md) | The squarefree rank bound ω(N)≫P^(161/80) survives with a fully elementary subset-sum start. [Window229.cube](Window229.lean) proves coverage from 20R² primes in (R,R³] with radius (8R²+R)R³. [Run 228 audit](audit229.md) passed. A shifted-prime comparison gives the spread bound for arbitrary exponents when D/B→∞ and k=m^o(1) under Run 227’s hypotheses. |
| [Rank-ten frontier](finish229.md) | At P=5 and 2≤E<5 only 32 seven-prime prefixes remain. [Bounded checks](run229.md) force N>10^22, 10^45, 10^28 respectively for E=2,3,4. The full rank-ten case remains open. |
| [Run 230](run230.md) | If P≥exp(400) and Q≤exp(P), every weird N is primitive and E<Q^(4/5). The excess bound also holds at E≤exp(P) without the Q cap. [Prime supply](threshold230.md) alone starts at P≥10⁹. [End230.exclude](End230.lean) verifies non-weirdness from the cube count, E≥L and earlier payment. |
| [Finite cluster test](cluster230.md) | For deficient m and j≥3 full powers at distinct odd primes in [p,p+w], p≥1000 and p>6jD(w+1)² force deficiency ratio >1/(4Dp²) or excess >m. [Run 229 shift audit](audit230.md) passed. [Rank ten](rank230.md) excludes two further prefixes at P=5 with unrestricted powers, leaving 30. |
| [Run 231](run231.md) | For every weird N with P≥10¹⁰, E/N<exp(−P²/500000), without a Q, exponent or rank cap. For every abundant divisor M and prime r dividing N/M, r^(v_r(M)+1)>exp(P²/500000). If log Q≤P²/100000, N is primitive with E<Q³ and simultaneous floor constraints. |
| [Explicit thresholds](threshold231.md) | Both Run 230 excess estimates now hold from P≥exp(110). The original block count holds from P≥3·10⁸, and a smaller sufficient count from P≥4·10⁷. [Run 230 review](audit231.md) passed. [Rank-ten test](rank231.md) finished two eighth-prime choices, leaving 30 seven-prime prefixes open. |
| [Run 232](run232.md) | Every odd weird number has σ(N)/N<19.91 by a [written argument](bound232.md). A [finite support search](small232.py) with [independent replay](replay233.md) gives <10.901 for odd weird numbers and hence <21.802 for all weird numbers. At P≥440000 the unrestricted Run 231 bound and its primitivity and floor consequences hold. In the simultaneous floor regime only deletion at the largest full prime power can produce a minimal weighted gap violation for 2≤h<P. |
| [Run 231 audit](audit232.md) | The descent and numerical margins passed review. [Cut232.exclude](Cut232.lean) verifies the finite complement step. [Small-rank tables](tables232.md) are unchanged. |
| [Run 233](run233.md) | The [written audit](audit233.md) passed the 440000 cutoff and odd bound 19.91. A [second implementation](replay233.py) certified the 5.45 support bound in [52,900 nodes](replay233.log), confirming the computational 10.901 odd and 21.802 general bounds. |
| [Small-prime reduction](couple233.md) | For a weird number of either parity, index <3 follows if the part below 440000 is deficient, and <4 if that part has index ≤5/2. The universal targets remain open. |
| [Ordered violations](run233.md) | At P≥440000 and log Q≤P²/100000 minimal weighted gap violations are nested across weights 2≤h<P. For squarefree N they require consecutive support primes T,q with T>P²/2 and q>T². [Unique233](Unique233.lean) verifies the finite Run 232 deletion comparison. |
| [Run 234](run234.md) | At P≥440000 and log Q≤P²/100000, every proper divisor W of a weird N obeys (P−1)G*(W)≤D(W), for arbitrary exponents. For I(W)>2−2/P² the ratio G*/D is below exp(−.089P²). The [chain audit](chainaudit234.md) and [gap audit](audit235.md) passed. [Chain234](Chain234.lean) verifies the finite comparisons. |
| [Abundancy](eight234.md) | Written refinement plus the previous odd certificate gives I(N)<7.2 odd. A [new even search](even234.py) gives I(N)<8 for all weird numbers with the refinement. The [Run 235 audit](eightaudit235.md) passed, with [independent even replay](replay235.log). The [Run 233 coupling audit](audit234.md) passed. With the previous constants and no new search, [weaker deductions](bound234.md) give <8 odd and <12 overall. |
| [Run 235](run235.md) | For weird N with P≥440000 and log Q≤P²/100000, every divisor m with I(m)≥2−2/log P has a window with radius B<Q³. Every such window propagates through arbitrary prime insertions to N, forcing E<B. The [Run 236 audit](audit236.md) passed. |
| [Excess estimate](excess235.md) | Under the same assumptions, for a=log P, E<max(exp(100a log a),Q^(1−1/(2a))). For P≥exp(110) the power bound holds throughout this range. The [Run 236 audit](audit236.md) passed. |
| [Run 236](run236.md) | For P≥440000 the new written argument extends primitivity and persistence to log Q≤P²/2000, giving E<q₀³ at the first full-power prefix reaching 2−2/log P. If log q₀≤P²/100000 the Run 235 maximum bound uses q₀ in place of Q. A qualifying prefix at the old cutoff guarantees continuation through exp(.027P²). The [Run 237 audit](audit237.md) passed. |
| [Early prime bands](bands236.md) | Explicit supply and size conditions give E<P³ or E<P². [Primitive abundant examples](early236.md) show why support and primitivity alone cannot force a polynomial starting radius. The [Run 237 audit](audit237.md) passed. |
| [Run 237 finite propagation](Route237.lean) | Lean verifies constant-radius propagation through arbitrary groups of fresh odd primes and their full powers given a starting window, index ≥3/2 and a payment at each group. [Build log](lean237.log). |
| [Desert computation](desert237.log) | One [serial WSL implementation](desert237.py) checked all 1,035 consecutive-tail first crossings with odd primes P<s≤211. None had E<s or E<Q. No exclusion for irregular supports follows. |
| [Run 237](run237.md) | The [independent audit](audit238.md) passed the unrestricted covered-prefix dichotomy for P≥440000. Either w=N with E<B or the next prime exceeds w/(2B) and −B<D(w)<60w^.668. This uses a terminal prefix, which may follow earlier failures. The 4kB estimate assumes a failed insertion. |
| [Desert excess](desert237.md) | [Reviewed](audit238.md) for odd N. Both specified Run 236 families are eventually semiperfect. No effective threshold follows. |
| [Run 238 pooling](Pool238.lean) | Lean verifies deletion and recovery with used mass K+rJ and payment rB+2L≤K+1. The [milestone build](lean238.log) verifies 200 public statements in 50 modules. |
| [Layer stress test](probe238.log) | One [WSL implementation](probe238.py) found 76 even primitive examples with σ(w)<E<q. No odd example follows. |
| [Run 238](run238.md) | [Independent review](audit239.md) passed the single-prime tests, qG>σ(w)−2B+1, D<kG for k≥2, and the exact two-prime empty-interval escape at the longest qualifying prefix. |
| [Run 239 single prime](Tail239.lean) | Lean verifies the exponent-one restriction and E<B for D≥2, including the odd nonsquare corollary, under explicit size, primitivity and window hypotheses. [Build log](lean239.log). |
| [Synthetic test](probe239.log) | [One implementation](probe239.py) gives three prescribed-index models near D=2G. They are not actual divisor-sum examples. |
| [Run 239](run239.md) | [Audit 240](audit240.md) passed after correcting the earlier divisor used for pure powers and clarifying the gap quantifier. The several-group bound, two-prime cutoff and bounded-exponent rank result survive. |
| [Run 240 arithmetic](Receiver240.lean) | Lean proves the ±1 mod 8 restriction on all divisors of 2z²−1, the exclusion of 3, geometric block divisibility and exclusion, and p≡5 or 23 mod 24 for p>3 occurring exactly twice in an odd almost-perfect number. [Build log](lean240.log). |
| [Run 240](run240.md) | [Audit 241](audit241.md) passed all three rank-free square estimates with a one-sided wording clarification. At fixed exponent cap A, large-P odd squares have absolute signed excess >P^c(A). For fixed signed excess, powers with a factor of e+1 through (log P)^(1/2−ε) contribute o(1) log-index. |
| [Run 241 arithmetic](Core241.lean) | Lean verifies the square identity, nonzero residue under nondivisibility, and geometric-block exclusion for signed F and N=Lz². [Build log](lean241.log). |
| [Character test](probe241.log) | One [WSL search](probe241.py) found abundant examples in square classes −3 and −7. They demonstrate the local sieve exception only. |
| [Run 241](run241.md) | [Audit 242](audit242.md) passed the arbitrary-F tail estimate, q₀ cutoff with character exceptions and P<exp(exp(120)) for cubefree odd almost-perfect squares. The Run 236 primitivity and excess application assumes weirdness. |
| [Run 242 parity](Parity242.lean) | Lean excludes odd square classes for 2LF when L is odd and F=4^b u with u odd. It proves odd σ for odd squares and the linear factor exclusion. [Build log](lean242.log). |
| [Deficiency-two probe](probe242.log) | One [WSL script](probe242.py) found three formal layer examples above the proposed excess cutoff. The prescribed divisor sum differs from the actual one. |
| [Run 242](run242.md) | [Audit 243](audit243.md) passed the parity-based q₀ consequences at fixed exponent cap, the nonsquare D≥4 cutoff and seven D=2 pairs. |
| [Run 243 formal core](Square243.lean) | Lean excludes a single prime group under the terminal size and window assumptions when N is a square or the exponent is even. It also verifies odd deficiency for odd squares. [Build log](lean243.log). |
| [Two-prime stress test](probe243.log) | [One WSL implementation](probe243.py) realizes all seven D=2 pairs with prescribed σ(w) and strict deletion tests. No actual odd witness follows. |
| [Run 243](run243.md) | [Audit 244](audit244.md) passed the two-group square restrictions and the D=2 exponent-three spread bound. At D≥5 both terminal exponents equal two. |
| [Run 244 finite theorem](Abundant244.lean) | Lean proves abundance of wq⁴r³ and the exponent-two alternative from saturation and explicit size and freshness hypotheses. [Build log](lean244.log). |
| [Squared-tail test](probe244.log) | [One WSL search](probe244.cpp) found six formal examples in the gap below Pq². They use prescribed base sums and violate the terminal radius bound. |
| [Run 244](run244.md) | [Audit 245](audit245.md) passed the averaged sieve estimate, the CRT density obstruction for odd prime labels and the squared-tail gap constraints D<P and r/q<√P. The model obstruction concerns the method only. |
| [Unequal powers](Unequal245.lean) | Lean proves growth and exclusion for q-exponent ≥4 with explicit coverage, gap, width, mass and digit hypotheses. [Build log](lean245.log). |
| [Run 245](run245.md) | [Audit 246](audit246.md) passed the [maximal covered divisor](squarefree245.md) and [square stability](squares245.md) arguments. With no rank or Q cap, log(N/E) ≫ P^(161/80) log P for odd exponents and ≫ P^(2+c) log P for exponents 2 mod 6. |
| Arbitrary exponents and squares | The same audit passed log(N/E) ≥ (1−o(1))P² in general, and ≥ (2+η)P² for odd weird squares, which also have log E ≥ (2+η)P² when nonprimitive. The constants c,η are positive and absolute. |
| [Full-power survival](Survive246.lean) | Lean proves that E p^j < N for p^j exactly dividing N forces p^j to divide every nondeficient divisor. [Build log](lean246.log). |
| [Run 246](run246.md) | [Audit 247](audit247.md) passed primitivity, simultaneous floors and E<Q³ for log Q≤κT with sufficiently small κ, T=P^(161/80) log P for odd exponents or P^(2+c) log P for exponents 2 mod 6. In the first row violating the first-crossing power bound forces log ω(N)>P^1.000001. |
| [Selected divisor](run246.md) | With no Q cap, for primitive N the second maximizer w, when proper, has D(w)<10000G and E/N<10000G/w for its actual gap G. This is asymptotic and specific to that choice. |
| [Saturation](Saturate247.lean) | Lean proves the integer margin, cofactor test, deletion and floors under explicit inequalities. [Build log](lean247.log). |

## Unreviewed candidate

* [Run 247](run247.md) shows that in the odd-exponent Run 246 range a violation of E<q₀^(1−1/(2 log P)) requires log E≥(exp(−3)−o(1))P². The primitive squarefree construction with dense tail primes misses a test target. Its actual excess is untested.
* The same note bounds crowding of omitted primes near σ(w)/G. Either D(w)<33G and E/N<33G/w, or the omitted primes below w^1.5 contribute at most 3003 copies, counted with multiplicity.

* The [individual valuation estimate](run226.md) is a written corollary.

* [Normalized iteration](window225.md) and [label refinements](cap225.md) leave small absolute excess open.

* [Run 223](run223.md) bounds the fraction of admissible residue classes of L. Full mixed cubefree and bounded-square rank bounds remain open.

* [Two-modulus extension](tiny222.md) requires a small nonexceptional conductor.

* [Run 221](run221.md) constructs squarefree primitive abundant examples of polynomial rank with no prime collisions and superpolynomial relative precision. [Growing exponents](cyclo221.md) attain rank P^(2+o(1)) with those properties. Both constructions are pseudoperfect with large absolute excess. The arbitrary-exponent weird rank theorem remains open.

* The [affine triple](run208.md) would work at deficiency two with three simultaneous primes. No qualifying core is known.

* [Quadratic three-prime construction](run207.md#a-conditional-three-prime-construction) needs an odd deficiency-two core on the same progression as three primes. Only the prime condition was realized.
* [Local feasibility](feasibility.md) contains additional analytic and finite arguments. Use the separately reviewed results above for claims of record.
* The final rank-seven row is unresolved here. Only completed units checked by [the validator](validate17.py) count.
* Run 200 tests whether any odd deficient m has a divisor k with T_m(k)+1/k>2. Its nonexistence is a conjecture.

## Prior resolution

No prior resolution of the full problem is asserted. The [earlier Lean result](../../../six-prime-publication/proof/README.md) excludes rank through five. [Rank through six](../six_distinct.md) also uses published finite-range work and computation. Dickson's bounded-rank finiteness theorem is [prior work](https://doi.org/10.2307/2370405).
