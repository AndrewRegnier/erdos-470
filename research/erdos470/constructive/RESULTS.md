# Erdős 470(i) research index

Status as of Run 229. The question is whether an odd abundant integer can fail to be a sum of distinct proper divisors. Rank means number of distinct prime factors. See [verification levels](lean-status.md) before using a claim. Earlier pilot notes are inputs only where explicitly cited.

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

## Unreviewed candidate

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
