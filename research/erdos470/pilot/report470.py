from pathlib import Path
import json
def publish(name,title,status,summary,next_step,**counts):
    assert Path(name+'.md').is_file()
    tmp=Path(name+'.json.tmp')
    tmp.write_text(json.dumps(dict(title=title,status=status,summary=summary,next=next_step,counts=counts),ensure_ascii=False,indent=2)+'\n')
    tmp.replace(name+'.json')
publish('rankseven','Seven prime factors · 6 possible excesses','conditional computational result',
    'Under the earlier exclusions, any odd weird number with at most seven distinct prime factors is primitive and has excess in {2, 6, 7, 11, 18, 22}.',
    'Eliminate the remaining exact equations with unbounded exponents.',excess_values=6,extra_deficiency_boxes=565696)
publish('fiveodd','Second prime 5 · odd exponent','computer-assisted exclusion',
    'No odd weird number with 9 present, 7 absent, an odd exponent of 5 and at most seven distinct prime factors.',
    'The even exponent case still admits small excesses.',higher_power_seeds=15,excess_36_boxes=5544)
publish('sevennew','Second prime 7 · support pairs','partial exclusion',
    'Under the stated prime bounds, 6 of 49 pairs remain. Excesses 14 and 26 are excluded.',
    'Test the remaining exact equations.',initial_pairs=49,remaining_pairs=6,remaining_targets=12)
publish('openroute','Excess two · dominant powers','conditional size bound',
    'If an exact prime power of exponent at least two exceeds the complementary factor, its prime exceeds a billion and the number exceeds 10^240. The cube case uses published integral points.',
    'The bound leaves balanced factorizations open.',prime_bases_tested=25422922)
publish('oneprime','Excess two · dominant prime','conditional size bound',
    'For n = mp of excess 2 with prime p > m > 1, any exact power Q in m satisfying 3Q² ≥ 2m forces n > 10^1727.',
    'Investigate cofactors with every exact prime power below that threshold.',surviving_bases=1501,minimum_positive_index_for_survivors=221760)

publish('dominant7','Seven primes · dominant prime powers','conditional size bound',
    'If an exact prime power exceeds its complement in a seven-prime odd weird number, its base exceeds a billion, its exponent is at least 121 and N exceeds 5 × 10^2177.',
    'The first unresolved exponent is 121 at excess 2 with prefix 3, 5, 17. Balanced factorizations remain open.',exponents_through=120,completed_rows=166,boxes=314561)
publish('quotient','Small excess · square complementary factor','computer-assisted proof',
    'For an odd number of excess 1 through 26 and exact power Q = p^a with p ≤ 10⁷, a square complement m forces 2m + Ep ≥ 103σ(Q). No support or exponent cutoff.',
    'Address even quotients and larger prime bases.',parameter_triples=881228608,surviving_triples_checked=23378)
publish('rougherror','Large least prime · relative excess','asymptotic argument',
    'For every sufficiently B-rough weird N the relative excess is at most exp(−B² + B² exp(−c √log B)) for some c > 0.',
    'The bound still permits absolute excess two. The threshold is asymptotic.',illustrative_scales=4095)

publish('critical','Consecutive primes · exact transition','ordinary proof',
    'At the critical exponent, infinitely many integer starting points give pseudoperfect extensions and infinitely many give nonpseudoperfect ones.',
    'This leaves the behavior along powers of two open.',outcomes=2)
publish('manyprimitive','Counting primitive pseudoperfect extensions','ordinary asymptotic proof',
    'Every fixed nonpseudoperfect base has X^(1−o(1)) primitive pseudoperfect multiples through X, even with a squarefree multiplier whose smallest prime tends to infinity.',
    'A fixed power saving for odd primitive pseudoperfect numbers above every fixed abundancy threshold greater than two would exclude odd weird numbers.',free_prime_intervals=2)
publish('abundantpatterns','Primitive families · simultaneous divisor choices','ordinary asymptotic proof',
    'Every fixed nonpseudoperfect base has X^(1−o(1)) primitive pseudoperfect multiples through X with at most (log n)^(3/2) constrained divisors. All choices on the others extend simultaneously.',
    'For odd weird bases this is conditional. The upper bound needed to rule them out remains open.',finite_controls=6,patterns_at_153153=2097152)
publish('sevencont','Seven primes · remaining excess 18','conditional lower bound',
    'Given the prior search logs, excess 18 requires the fifth prime to be at least 1693 and N ≥ 5,964,188,484,441,712,675,896.',
    'The remaining subtrees are unresolved. The continuation assumes deterministic replay of the logged path.',frontier_roots=15046)
publish('rank36','Seven prime factors · size exclusion','conditional computational result',
    'Under the earlier support and excess reductions, every odd weird number with at most seven distinct prime factors exceeds 10³⁶. If square it exceeds 10⁶⁰.',
    'The six excesses remain possible above the cutoffs. No exclusion for higher ranks follows.',even_prefix_visits=9392821,square_prefix_visits=13021304)
publish('sevenkernel','Odd exponents · excess 2 and 18','ordinary proof',
    'For an odd integer of excess 2 or 18 with only one odd prime exponent, the corresponding prime is ±1 modulo 8 and differs from 7.',
    'With the earlier excess-18 prefix bounds, at least one prime beyond 19 has odd exponent. Multiple odd exponents remain open.',excesses=2)
publish('kernelmass','Excess two · composite squarefree parts','ordinary analytic argument',
    'Across all odd solutions of excess two, the distinct composite squarefree parts K have convergent sum of (log K)^θ/K for every 0 ≤ θ < 1/2. No prime-count or exponent cutoff.',
    'Prime squarefree parts pass this test automatically. Convergence leaves possible individual solutions open.',finite_composite_controls=79274,passing_full_residue_test=9776)
publish('primewindow','Excess two · prime squarefree parts','ordinary analytic argument',
    'For odd N = p^h m² of excess two with p prime and h odd exact, the distinct p with 2m²−σ(m²) ≤ p^(7/5−ε) have convergent reciprocal sum for each fixed ε>0.',
    'Larger deficiencies and exclusion of individual solutions remain open.',partition_controls=314)
publish('almosttight','Odd almost-perfect numbers coprime to 3','computer-assisted exclusion',
    'An odd n>1 coprime to 3 with σ(n)=2n−1 requires at least ten distinct primes. A dominant linear prime construction of excess two would therefore need at least eleven.',
    'The rank-ten search did not finish. No size or exponent cutoff in the completed ranks.',completed_ranks=9,boxes=38386)
publish('roughglobal','Large least prime · stronger relative excess bound','ordinary asymptotic argument',
    'For every weird N supported on primes ≥ B, relative excess is at most exp(−(1.4634687…−o(1)) B²). With all exponents odd the exponent improves to (1−o(1)) B^(2+10⁻⁷).',
    'No size or rank ceiling is imposed. Absolute excess two remains possible under the inequality.',illustrative_scales=4095)
publish('roughcost','Shifted primes · minimum size','ordinary asymptotic argument',
    'For large B a weird N with primes ≥ B requires log N ≥ (1.4634687…−o(1)) B². Squarefree N requires log N > B^(2+10⁻⁷).',
    'Determine what additional restrictions come from even exponents.',sample_sources=23715,sample_receivers=10520)
publish('linearrough','Prime intervals · absolute excess','ordinary asymptotic argument',
    'For large B a primitive weird N supported on primes ≥ B with log N ≤ (3−ε) B² has absolute excess O(B).',
    'Small absolute excess is unresolved. The size restriction matters.',finite_bands=5,synthetic_blocks=59916)
publish('residualkernel','Excess two · remaining squarefree parts','ordinary asymptotic argument',
    'Outside a set with convergent reciprocal sum, the squarefree part must be a prime p ≡ 15 mod 16. Its exponent h is 1 mod 4 and (h+1)/2 has no prime factor ≤ (log p)^(1/2−ε).',
    'The h=1 branch survives. Exceptional squarefree parts can still support solutions.',modulus=16)
publish('window10','Excess two · larger deficiency range','ordinary asymptotic argument',
    'For N=p^h m² with h odd and p∤m, prime squarefree parts with 2m²−σ(m²) ≤ p^(10/7−ε) have convergent reciprocal sum.',
    'Superseded by the 5/3 estimate. The finite controls cover arithmetic steps only.',pairs=9900,triples=13464,resultant_tests=49750)
publish('weightedshift','Rough weird numbers · weighted shifted primes','ordinary asymptotic argument',
    'Every weird N supported on primes ≥ B has σ(N)/N−2 ≤ exp(−(1.468535356−o(1)) B²). The prime source fraction is at least 0.554378 asymptotically.',
    'The bound still allows tiny absolute excess. Rational arithmetic verifies the numerical constants.',bins=110)
publish('evenlength','Square tails · variable exponent sieve','ordinary asymptotic argument',
    'For fixed odd deficient w and N=w m² of excess two, primes of m ≥ B force log N/B^(2w/σ(w)) to diverge. No exponent ceiling is needed.',
    'The bound permits very large tails. The threshold is ineffective.',cosets=127,exceptions=3,roots=4492)
publish('productwindow','Excess two · exact product congruence','ordinary asymptotic argument',
    'For N=p^h m² with h odd and p∤m, prime squarefree parts with 2m²−σ(m²) ≤ p^(5/3−ε) have convergent reciprocal sum.',
    'Individual solutions and larger deficiencies remain open.',local_checks=42811,nontrivial_moduli=7048,modular_survivors=48)
publish('linearcount','Excess two · linear prime times a square','ordinary mathematical argument',
    'If N=p m² has excess two and p∤m, each exact prime power of m is below m^(8/11). At most X^(4/5+o(1)) such odd N have m≤X.',
    'No deficiency cutoff. The count still allows individual solutions.',power_numerator=8,power_denominator=11)
publish('squaresdet','Two exact prime squares · size and spacing','ordinary mathematical argument',
    'For any odd solution of excess two with q² and r² exact, q<r, the smaller square is below (8N)^(3/8). A related bound works for excess up to 2r.',
    'Siegel’s theorem rules out (2,8) at the two-fifths scale asymptotically. The even pairs (2,4) and (2,6) remain.',base_pairs=18825)
publish('powerparity','Linear prime · parity of two integer expressions','ordinary mathematical argument',
    'For N=p m² odd with excess two and p∤m prime, every exact prime power of m is below 3 m^(16/23).',
    'This improves the earlier 8/11 exponent for sufficiently large m. It does not exclude balanced factorizations.',critical_exponents=2)
publish('mixedresultant','Mixed prime powers · divisor bound','ordinary mathematical argument',
    'At the two-fifths scale with bounded ratio, excess-two cases (4,2) and (6,2) number at most X^(1/10+o(1)) and X^(1/15+o(1)) through X.',
    'These sparse families might still contain solutions.',exponent_pairs=2)
publish('residuefeed','Unit fractions with prescribed divisors','ordinary mathematical argument',
    'A residue lift adapted from Li’s unit-fraction method recovers the missing excess 1890 for 25935 using four divisors.',
    'Residue costs can exceed the target for tiny excesses.',example=25935,interval_size=23)
publish('radicalmesh','Small excess · arbitrary prime support','ordinary mathematical argument',
    'At most Y X^(1/2+o(1)) weird numbers through X have excess ≤ Y. The bound treats all positive errors jointly.',
    'The fixed-excess square-root exponent was already known. The estimate does not imply finiteness.',primitive_controls=323,ceiling=65536)
publish('rationalmesh','Rational divisor-sum ratios · growing thresholds','proof for review',
    'The aggregate bound extends the fixed rational target range in Kwan and Miller (2024) to c < 1/2, after separating exact and regular families.',
    'The endpoint remains open in this argument. Publication priority has not been established.',windows=28,ceiling=16384)
publish('splitlift','Primitive weird numbers · a forced gap','ordinary asymptotic argument',
    'Outside a bounded exceptional set at each scale, the small-prime part of any primitive odd weird number must miss an interior divisor sum. A local interval on a suitable divisor rules out the configuration.',
    'The exceptional count may still include all actual witnesses. No effective cutoff is known.',parameter_checks=155)
publish('densitylift','Primitive weird numbers · missing sums at positive density','asymptotic argument for review',
    'Outside the same exceptional bound, some prefix of the small-prime part must miss at least a third of its divisor sums up to a vanishing error.',
    'All actual examples could still be exceptional. The finite tests check the construction only.',parameter_checks=166)
publish('starfourier','Primitive weird numbers · proposed global count','draft proof for review',
    'Two families of divisor sums give a proposed upper bound X exp(−1.001 √(log X log log X)) for primitive odd weird numbers through X.',
    'A rarity bound allows isolated examples. The analytic proof needs further review.',control_integer=124029244935,distinct_terms=52)
publish('clusterlift','Translating the interval using prime clusters','ordinary argument for review',
    'A cluster of small primes can supply the missing divisors needed to move the constructed interval to the target.',
    'This is one step of the global counting argument.')
publish('virtualgrid','Distinct sums from grouped divisors','ordinary argument for review',
    'Grouping divisors gives a positive power of the largest prime in distinct small sums under the split hypotheses.',
    'Many distinct sums can still have gaps.')
publish('squaremesh','Fixed offsets · counting by square roots','draft proof for review',
    'At most X^(3/14+o(1)) odd solutions through X for each fixed odd offset. Also applies to excess two for any one prescribed squarefree part.',
    'Excess two with ≤2 odd exponents costs X^(19/48+o(1)), and ≤3 costs X^(3/7+o(1)). Four balanced primes remain open.',square_controls=2499,odd_controls=24999)
publish('excessfresh','Excess two · dominant-prime cofactor','computer-assisted exclusion',
    'For N=pm with p prime larger than m, every exact power Q in m with base ≤10⁹ must satisfy 3Q² < 2m.',
    'Larger bases and balanced powers remain possible.',classes_eliminated=1741)
publish('sevenfresh','Seven primes · odd squares','conditional computational result',
    'Under the earlier rank reduction, excess 11 now forces 3¹⁶ to divide any odd weird square with at most seven distinct primes.',
    'The large-exponent cases remain open.',boxes=227211,excluded_rows=4)
publish('shiftpair','Large least prime · shifted prime pairs','draft proof for review',
    'For weird n with all prime factors ≥B, the proposed lower bound on log n increases to (1.47192−o(1))B².',
    'Small absolute excess is not excluded.',integration_cells=10000)
publish('detstar','Deterministic translation by divisor products','ordinary argument for review',
    'A deterministic lemma translates an interval into a representation of the excess. It removes the reciprocal-prime Fourier step in the global count.',
    'The initial interval still needs to be produced.',replacement_checks=8296)
publish('paritycount','Excess two · unrestricted count','draft proof for review',
    'The proposed bound is O(√X / (log X)^0.04) for all odd solutions through X. It uses the powers of two contributed by omitted primes.',
    'Even one solution would settle existence. This estimate does not exclude isolated solutions.',modulus_checks=1136)
publish('crossmesh','Excess two · four odd exponents','draft proof for review',
    'At most X^(12/25+o(1)) solutions through X have at most four primes of odd exponent. Every fixed number of odd exponents admits a power saving.',
    'The power saving decreases as more odd exponents are allowed.',primitive_controls=117)
publish('ranknext','Seven-prime odd weird squares exceed 10⁹⁰','conditional computational result',
    'The five remaining square cases under the earlier reductions are excluded through 10⁹⁰ by a congruence sieve and prime-pair checks.',
    'Higher squares and nonsquare candidates remain open.',root_tests=185699,root_rejections=181891)
publish('oddnew','Dominant prime · cyclotomic restrictions','ordinary proof and finite checks',
    'For the specified near-dominant power with nonsquare (q+1)/2, the exponent parameter k is at least 19,224.',
    'The square branch and larger parameters remain open.',polynomial_checks=530)
publish('normfactor','Dominant prime · norm obstruction','ordinary proof and finite checks',
    'If (q+1)/2 is a prime square in the specified dominant-prime branch, k is at least 120.',
    'Composite square roots and higher exponents remain possible.',divisors_checked=40,reduction_controls=12876)
publish('sfwindow','Squarefree excess two · exclusion through 10⁷⁶','two completed computations',
    'Both traversals exclude odd squarefree n through 10⁷⁶ with σ(n) = 2n + 2, without an earlier support cutoff.',
    'Repeated prime factors and other excesses remain open.',primary_nodes=4701721,replay_nodes=5464067)
publish('pade','Near-dominant powers · finite square branch','ordinary proof and integer certificates',
    'For the specified near-dominant powers, k ≥ 360. When (q+1)/2 is square, q ≤ 2^512 uniformly in k and only finitely many candidates exist.',
    'The finite set has not been enumerated. Nonsquare and balanced cases remain open.',exponents_checked=6,polynomial_pairs=18)
publish('normalized','Normalized excess two · prime-power extensions','ordinary proof and integer certificates',
    'For the specified square reduced cofactor, any weird extension requires 100000 < p ≤ 2^320 and odd exponent ≥129. The exceptional square at 3⁵ gives a divisor representation.',
    'Only the reduced denominators are proved finite. Arbitrary cofactors and other normalized excesses remain open.',primes=9591,classes=12319,short_exponents=63)
publish('denomgrowth','All excesses · reduced denominator bound','ordinary proof with arithmetic controls',
    'For every primitive odd weird n, its reduced abundancy denominator K satisfies log n = O(K^(1/8) log K). A stronger conditional result forces matching mass in exact squares and fourth powers.',
    'Control the mutual divisibility between the two prime families. Arbitrary weird multiples remain outside the bound.',controls=53124,primitive_abundant=89)
publish('exchange','All excesses · quadratic bound in log K','ordinary proof with integer controls',
    'For every primitive odd weird n with reduced denominator K, log₂ n ≤ 1000 ceil(log₂ K)². Signed divisor sums create consecutive integers, and repeated prime powers extend the interval.',
    'Small absolute excess remains open. The proof uses primitivity and has no Lean verification.',signed_terms=4095,pair_tests=243)
publish('twinweb','Excess two · twin Pell index needs 200 primes','computer-assisted exclusion',
    'At parameter k=1 the twin-prime construction requires at least 200 distinct prime factors of its Pell index, up from 27. The index exceeds 7 × 10^533.',
    'Larger indices, other parameters and other constructions remain open.',forced_implications=1592,rank_vectors=3995)
publish('oddmesh','Excess two · counting by the odd part of n+1','ordinary proof and generator controls',
    'For oddpart(n+1) ≤ T the number of odd excess-two solutions is at most √T times a fixed power of log(2T), with no separate size limit on n.',
    'The candidate generator permits false positives. The bound leaves existence open.',transitions=216,weighted_tables=10)
publish('interpolation','All excesses · simultaneous rotation bound','ordinary proof with matrix controls',
    'For odd weird n let L = ceil(log₂(2 × excess × oddpart(σ(n)))). Then log₂ n = O(L²/log(2L)). With at most s distinct odd primes in σ(n), the exponent drops to 2 − 1/(100(s+1)).',
    'Asymptotic only. The constants do not yet give a practical numerical cutoff or settle existence.',matrices=36,changing_quotients=24,difference_controls=24080)
publish('prefixrank','All excesses · exponential denominator growth in the prime count','ordinary proof and exact controls',
    'For primitive odd weird n with d distinct primes, d < 4096 ceil(log₂ K), where K is the reduced denominator of σ(n)/n. Scaling independent divisor identities over an initial prefix gives the linear bound.',
    'This is weak for excess two where K=n. The proof has not been checked in Lean.',distinct_weights=504,interval_width=9072,rank_controls=9846,translation_vectors=243)
publish('minuspower','Deficiency two · dominant higher powers','computer-assisted exclusion and ordinary sieve',
    'If odd m has σ(m)=2m−2 and an exact power p^a above √m with a≥2, then p>10¹⁰ and 16 divides a+1. A prime-neighbor witness in that case exceeds 10⁵⁹⁹.',
    'The dominant linear case and integers without a dominant power remain open. The kernel-prime count also applies without dominance.',bases_tested=416666666,first_pass_primes=3,surviving_classes=0)
publish('almostbox','Odd almost-perfect numbers · seven primes, eleven without 3','computer-assisted exclusion',
    'Every odd M>1 with σ(M)=2M−1 needs at least seven distinct primes, and eleven if 3 is absent. A dominant linear prime in an excess-two witness forces at least twelve distinct primes overall.',
    'The pair filters agree and share the prefix search. Rank seven including 3 and rank eleven excluding 3 are open.',rank_cases=16,pair_filters=2)
publish('almosttree','Excess two · dominant-prime construction exceeds 10³⁶⁰','computer-assisted exclusion',
    'Odd almost-perfect M>1 exceeds 10⁸⁰ with 3 and 10¹⁸⁰ without 3. Excess-two numbers with a dominant linear prime exceed 10³⁶⁰. Prime-neighbor witnesses with a dominant power in their deficient core exceed 10³²⁰.',
    'These bounds apply to the stated constructions. Arbitrary larger candidates and other constructions remain open.',with_three_nodes=939424,without_three_nodes=59082138,resume_controls=6,crt_controls=1509,tail_controls=5489)
publish('oddprimegap','Odd weird squares · excess at least 33 through 10⁶⁰','computer-assisted exclusion',
    'Every odd weird square up to 10⁶⁰ must have excess at least 33. For excess three alone any odd weird number exceeds 10¹⁶⁰, with no restriction on its prime count.',
    'Odd excesses above 31, larger squares and nonsquares remain open. The search has no Lean verification.',odd_excess_runs=16,crt_controls=1752,mixed_controls=4500)
publish('squareanchors','All excesses · odd square multiples of 15 or 21','computer-assisted exclusion',
    'No odd weird square through 10⁶⁰ is divisible by 15 or 21. The argument uses divisor intervals for large excesses and tests the remaining holes exactly.',
    'This uses the earlier small-excess exclusion. Other supports, larger squares and nonsquares remain open.',seeds=171,deficiency_nodes=50684,hole_rows=130,excess_nodes=118001)
publish('squareall','All odd squares · excluded through 10⁶⁰','computer-assisted exclusion and conditional unbounded result',
    'No odd weird square lies at or below 10⁶⁰. Separately, 377 starting prime sets exclude arbitrary sizes when their exponents are 2 mod 6 and each fresh prime is at most 1/40 of the preceding product.',
    'Nonsquares and larger squares outside the stated conditions remain open. The interval checks share support generation.',seeds=379,unbounded_families=377,tail_nodes=4089)
publish('fringe','Beyond squares · unrestricted tail exponents','conditional prime count bound',
    'For 169 starting sets, divisibility and divisor intervals give bounds without a size limit. One family forces at least 1,131,929 additional distinct primes, including for nonsquares.',
    'The starting powers must satisfy the listed conditions. Larger tails remain open.',seeds=169,forms=2823,max_minimum=1131929)
publish('forest','Shifted prime factors · unrestricted multiples','ordinary proof and finite example',
    'For any ε > 0 there are arbitrarily large deficient odd b such that every odd weird multiple needs more than b^(1−ε) additional primes. A 256-digit example requires over 1.45 × 10¹⁶⁶.',
    'These are constructed divisors. No argument forces an arbitrary candidate to contain one. No Lean verification.',example_digits=256,example_primes=48,chains=8)
publish('cyclicunit','Prime count · cyclic divisor identities','conditional asymptotic bound',
    'For a least odd weird n let K be the reduced denominator of σ(n)/n and L = ceil(log₂ K). If every exponent is at most L^(1−δ) for fixed 0 < δ < 1, then ω(n) = Oδ(L/log L). This includes squarefree candidates.',
    'Larger prime counts force concentration on high exponents. Small excess remains open. The proof has no Lean verification.',joint_terms=12959,cyclic_transitions=88)
publish('reuse','Size bound · all exponents','asymptotic proof for review',
    'For any least odd weird n, let L be the rounded-up base-two logarithm of the reduced denominator of σ(n)/n. Then log n = O(L² / log log L), with no exponent cap.',
    'This improves the earlier quadratic bound. At excess two the denominator equals n, so the estimate leaves that case open. No Lean verification.',order_checks=1954,overlap_terms=60,single_terms=72)
publish('densityrefine','Odd weird density · below 0.01251% of odds','computer-assisted upper bound',
    'At most 0.01250817870742% of odd numbers can be weird in the asymptotic upper-density sense, using the earlier 61-smooth exclusion. An interval replay checked 33,056 prime exclusions.',
    'Any witness forces positive lower density. A fixed positive upper bound leaves existence open and does not measure proof completion.',cores=1589,prime_exclusions=33056,layers=666)
publish('cutoffrate','Density · error at a growing prime cutoff','asymptotic proof for review',
    'Keeping the full powers of primes through P gives a density estimate. Its underestimate is at most P^(−1/2+o(1)), and its overestimate is O(1/log P).',
    'The errors vanish. The limiting density itself remains unknown. Finite controls only, no Lean verification.',prefix_checks=12760,interval_checks=6565,weighted_paths=2048)
publish('firstmass','Density · below 3.394 per million odd integers','computer-assisted upper bound',
    'A recursive prime partition bounds the asymptotic share of odd weird numbers among odd integers by 0.0003394%, using Fang’s exclusion through 10²¹.',
    'The fixed bound permits zero or a positive density. Increasing the divisor cutoff requires further exclusions. No Lean verification.',steps=2000000,table_primes=78497,moment_controls=1080)
publish('massgrid','Density · below 0.156031 per million odds','computer-assisted upper bound',
    'Using Fang’s exclusion through 10²¹, the asymptotic share of odd weird numbers among odd integers is at most 0.00001560303%.',
    'Selected rows checked independently of the C++ recurrence implementation. No end-to-end independent replay or Lean verification.',steps=2000000,grid_cells=76003480,full_grid_controls=1020118)
publish('massfloor','Density · false positives at every large cutoff','asymptotic proof for review',
    'Even pseudoperfect numbers pass the small-divisor filter with density at least exp(−C√(log X log log X)) for large X. An explicit example passes at 10²¹.',
    'The upper bound has the same logarithmic order. A stronger filter needs further information about divisor sums. No Lean verification.',example_excess=102690)
publish('bandspan','Divisor sums · shorter uncovered ends','asymptotic proof for review',
    'A dense prime band supplies a central interval using pairs of products with a shared factor. For sufficiently rough candidates the uncovered ends have length O(P² (log log P)²) in some band starting at P.',
    'A least odd weird number then needs small excess or a separated large prime. Nine seed tests passed. No explicit starting threshold or Lean verification.',seed_tests=9)
publish('separated','Rough candidates · crossing a separated last prime','asymptotic proof for review',
    'For a primitive weird N with all primes ≥B, log N ≤ 4.4157 B² forces excess O(B) for large B. A modulo 15 exponent bound handles deficiency one.',
    'Two separate large primes remain possible in the wider range up to 5.8876 B². Small excess remains open. No effective starting B or Lean verification.',residue_classes=8,single_prime_shifts=2341,prime_square_shifts=23)
publish('kernelbias','Excess two · a logarithmic list of squarefree parts','asymptotic proof for review',
    'For least prime ≥B and log N ≤ C B², at most O(log B) squarefree parts ≤B^A can occur at excess two, for fixed A,C. Includes prime squarefree parts.',
    'The large sieve bounds the list size. Individual exceptions, larger squarefree parts and larger N remain open. No Lean verification.',kernel_tests=203,root_checks=18274,ordered_products=14641)
publish('kernelzero','Excess two · bounded list from Dirichlet zeros','asymptotic proof for review',
    'At fixed A,C and large B, excess two with all primes ≥B and log N ≤ C B² allows only O(1) squarefree parts ≤B^A. Each requires a nonreal Dirichlet L-zero within O(1/log B) of 1.',
    'The list bound is unconditional. GRH would exclude these candidates, but individual exceptions remain open unconditionally. No Lean verification.',scale_checks=961,zero_comparisons=51240,twist_checks=465)
publish('kerneltail','Excess two · no separate squarefree-part ceiling','asymptotic proof for review',
    'For log N ≤ c B² √(log B log log B) and large least prime B, the distinct squarefree parts of excess-two solutions have convergent reciprocal sum. Includes prime kernels and a movable cutoff extension.',
    'The bound counts possible squarefree parts and allows individual exceptions. Small-prime prefixes near perfection remain open. No explicit c or Lean verification.',root_checks=378,local_checks=7628,moment_tests=18)
publish('primegap22','Prime squarefree part · deficiency exponent 22/13','asymptotic proof for review',
    'For odd excess-two N=p^h m² with p prime, h odd and p∤m, distinct p with 2m²−σ(m²) ≤ p^(22/13−ε) have convergent reciprocal sum for every fixed ε>0.',
    'No least-prime or factor-count assumption. Individual candidates and the larger-deficiency range remain open. No Lean verification.',parity_tests=9145,elimination_tests=42811)
publish('powercuts','Excess two · bound on individual prime powers','elementary proof for review',
    'For N=p m² odd of excess two with p prime and p∤m, every exact power q^j in m is strictly below (5/2)m^(66/95). No size or factor-count limit.',
    'The eight interval checks passed. The result leaves smaller powers and higher odd exponents of p open. No Lean verification.',intervals=8,exponents_checked=3)
publish('twopowers','Excess two · two repeated prime factors','elementary proof for review',
    'For N=U p^h q^a odd of excess two with distinct exact powers h≥3, a≥2, the second power satisfies q^a ≤ 100 U^(10/3) and N ≤ 30000 U⁷.',
    'The whole-number exponent drops to six for a≥3. Cases with smaller powers remain open. No Lean verification.',identity_pairs=156)
publish('cubeshift','Excess two · a cube and a square','elementary proof for review',
    'If N=U p³ q² is odd of excess two and p,q are distinct with gcd(U,pq)=1, then N ≤ 400000 U⁶ and q ≤ 20 U^(8/5).',
    'The integer cancellation applies to this exponent pair. It leaves other factorizations and smaller powers open. No Lean verification.',cancelled_terms=2,exponent_pairs=1)
publish('shiftsquare','Excess two · uniform bound for two repeated powers','elementary proof for review',
    'For N=U p^h q^a odd of excess two with distinct exact powers h≥3, a≥2, the remaining factor satisfies N ≤ 4000000 U⁶. For h≥4 and a=2 the exponent improves to 41/7.',
    'The bound leaves candidates with larger remaining factors and those without the indicated pair open. No Lean verification.',equality_cases_excluded=1)
publish('anypair','Excess two · any two prime powers','elementary proof for review',
    'For an odd solution of σ(N)=2N+2, deleting any two distinct prime factors with their full powers leaves U satisfying N ≤ 4000000 U⁶.',
    'Larger cofactors and other excesses remain open. Symbolic checks only. No Lean verification.',linear_checks=100)
publish('primitivepair','Any excess · deleting two prime powers','elementary proof for review',
    'For a least odd weird number N, deleting any two exact prime powers leaves U with N < 10⁶ U⁹. The exponent drops to 26/3 except for a fourth power paired with the square of a larger prime.',
    'Larger cofactors remain open. Finite checks on primitive abundant numbers and symbolic algebra, no Lean verification.',primitive_examples=324,pair_checks=2823,identity_pairs=144)
publish('fourdigits','Fourth power and square · necessary missing sums','elementary proof for review',
    'For a primitive odd weird N=U p⁴ q² with p<q, N>10⁶ U^(26/3) and U≥10⁶, more than U^(7/9)/150 sums must be missing among the divisors of U. Its deficiency cannot be 1, 2, 3, 4, 6 or 8.',
    'The remaining factor could have many missing sums. The digit tests use synthetic prefixes. No Lean verification.',synthetic_tests=8,deficiencies_excluded=6)
publish('holegrid','Rough cores · upper bound on missing sums','asymptotic proof for review',
    'For sufficiently large B and fixed ε>0, if all primes of U exceed B and log U ≤ (4·2^0.5577−ε)B², the 26/3 deletion bound covers the fourth-power and square case too. The proof bounds missing sums of near-perfect deficient cores.',
    'Depends on prior prime-distribution arguments. No effective threshold or Lean verification. The finite controls test the sumset inequality only.',exhaustive_tests=161290,random_tests=2000)
publish('gapcut','Odd deficient numbers · a reciprocal gap test','computer-assisted bound',
    'For every odd deficient w with deficiency at least w/3000, the maximum gap between sums of proper divisors is strictly below the deficiency.',
    'Both implementations checked 3000. No Lean verification. Smaller relative deficiencies are not covered by this criterion.',exact_prefixes=92880,rounded_prefixes=93745,extended_prefixes=10513391,extended_exact=10507953)
publish('smallpart','Small prime factors · a variable initial part','asymptotic proof for review',
    'With a deficient small-prime part w satisfying the gap and size conditions, put Y=B^(2w/σ(w)). A primitive odd weird number below exp((3−ε)Y) has excess O(B). A missing-sum estimate also extends the 26/3 deletion bound.',
    'Requires a nontrivial remaining part with primes ≥B. No effective starting B or Lean verification.',deficient_examples=49790,interval_joins=204)
publish('valuationcost','Small primes · lower bounds from excess valuations','asymptotic proof for review',
    'For an odd excess-two candidate with 105 dividing the small part w, the log of the remaining tail is at least (2.111439…−o(1)) B^(2w/σ(w)) when B^(2w/σ(w))/B grows without bound.',
    'The bound controls size. A larger tail or other valuation patterns can remain. No effective threshold or Lean verification.',cost_tables=6,abundant_controls=582)
publish('tailpair','Uniqueness near the minimum tail size','asymptotic proof for review',
    'For a common deficient part w and remaining primes ≥B, at most one candidate at each fixed positive excess survives below log-tail size (4√2/5−ε) B^(2w/σ(w)), assuming B^(2w/σ(w))/B tends to infinity.',
    'This allows one candidate and larger tails. The finite tests check the arithmetic only, without Lean verification.',pair_tests=8911,shared_factor_tests=7136)
publish('taildet','Stronger uniqueness from shared powers','asymptotic proof for review',
    'At fixed excess the uniqueness coefficient rises to 2/√3. For excess two with 105 dividing the initial part, it exceeds 2.3947. For fixed deficient w the general range allows O_w(log B log log B) weird candidates across all excesses.',
    'Requires B^(2w/σ(w))/B tending to infinity and the stated tail ceiling. No effective threshold or Lean verification.',pair_tests=8911,unequal_shared_exponents=7828,cost_tables=9)
publish('pairmajor','Rough weird numbers · forced powers of three','asymptotic proof for review',
    'For sufficiently large B, if all prime factors are ≥B and log(N/excess) ≤ 2B², the divisor sum is divisible by 3 to exponent at least 0.013 B²/log B. Without restrictions on the divisor sum the size coefficient rises to 1.4722.',
    'Uses prime distribution and the earlier rough reduction. Exact integral bounds and finite class checks only. No effective cutoff or Lean verification.',active_cells=4049,cost_tables=8,finite_classes=6)
publish('roughdensity','A common divisor for rough weird numbers','asymptotic proof for review',
    'With all primes ≥B, every weird N with log(N/excess) ≤ 1.7 B² shares one divisor of log size at least (1.47224−o(1))B². The upper density of exceptions to divisibility, over all sizes, is at most exp(−(1.7−o(1))B²).',
    'Absolute upper density among positive integers. Neither existence nor relative prevalence follows. Analytic proof outside Lean.',ordered_checks=384,progression_groups=107)
publish('tailpoint','Relative excess without a size ceiling','asymptotic proof for review',
    'For deficient small-prime part w, write Y=B^(2w/σ(w)). If Y≥(1+δ)B, relative excess is at most exp(−(1−o(1))(Y−B)). A larger relative excess than exp(−3Y) forces a divisor of the rough part close to the target ratio.',
    'δ must stay positive. The argument leaves small absolute excess open. No effective cutoff or Lean verification.')
publish('tailcover','Concentration with small prime factors','asymptotic proof for review',
    'For each fixed odd deficient w and Y=B^(2w/σ(w)), all weird candidates with small-prime part w and log(N/excess)≤1.1547Y share a divisor of log size at least (1−o(1))Y. Exceptions to divisibility have upper density at most exp(−(1.1547−o(1))Y)/w.',
    'Absolute density, with no assurance any candidates exist. The note also treats varying w. Finite checks cover arithmetic only. No Lean verification.',decodings=19959,windows=7452,price_checks=10000)
publish('tailsigma','A restriction on the prime factors of excess','asymptotic proof for review',
    'For fixed deficient w, Y=B^(2w/σ(w)), and any fixed A>0, if log(N/excess)≤Y−B+Y/(100 log^A Y), the excess is either 2w or has a prime factor above log^A Y. No size ceiling on N.',
    'Both alternatives remain possible. Uses Siegel–Walfisz and the pointwise reduction. Arithmetic checks only, outside Lean.',proxy_tests=59049,valuation_tests=236196)
publish('tailgcd','When shared factors force a much larger tail','asymptotic proof for review',
    'For a sufficiently dense initial rough part a through B^D, if G=gcd(a,σ(a))/w≥B^(1000D), then log(N/excess)≥G^0.32 and at least G/B^(10D) further primes are necessary. For w=3, log(N/excess) exceeds (1+ε)B^1.5 for some ε>0 with arbitrary gaps and exponents.',
    'The first result needs the initial index and common-factor bounds. The w=3 result uses the earlier Baker–Harman input. Finite arithmetic only, no Lean verification.',divisibility_checks=384,receiver_incidences=7666)
publish('resonance','Two possible windows for the excess','ordinary proof for review',
    'For the twelve-prime core under the 0.9h cap, the excess of the first nondeficient prefix after B must lie within relative error 1.2 × 10⁻⁶⁷ of Mz or 2Mz for an isolated proper divisor z of its remaining factor. Repeated prime powers are included.',
    'The windows can contain integers. The result depends on the earlier core and second-gap arguments and is outside Lean.',batch_products=47904,toy_scales=440,toy_intervals=330)
publish('onecenter','One excess window and a prime completion test','ordinary proof for review',
    'For the twelve-prime core under the 0.9h cap, the first nondeficient prefix after B has excess within relative error 1.1 × 10⁻¹³⁴ of Mz. With two distinct fresh primes to exponent one, the smaller determines the larger by a floor formula.',
    'No qualifying construction found. Depends on the earlier core and interval proofs. Finite arithmetic controls, outside Lean.',divisor_comparisons=31020,floor_comparisons=14175,fringe_comparisons=750000)
publish('gapcharge','Which gaps can produce an odd weird number?','ordinary proof for review',
    'A construction with an arbitrary coprime block and one final prime power above the excess needs a divisor-sum gap at least as large as the initial deficiency. A divisor ratio inequality restricts such gaps.',
    'Other missing sums remain possible. Arithmetic tests only, outside Lean.',positive_cuts=210366,mesh_checks=115019,interval_models=4148255)
publish('wideunit','Deficiency-six returns after a prime gap','computer-assisted exclusion',
    'Returning to deficiency six with every new prime above the core requires at least eight distinct new primes for 15, six for 315 and five for 1155. With only odd new exponents the bound for 15 rises to ten.',
    'Larger supports remain open. Two traversals agreed at five new primes above 315. No Lean verification.',positive_controls=2,complete_ranks=16,refined_boxes=2636505,original_boxes=5506307,odd_rank9_boxes=2413155)
publish('lastpower','A repeated last prime must be squared','ordinary proof for review',
    'In the divisor-gap construction with the last prime above the excess, its exponent cannot exceed two. At a step ending at d>1, exponent two requires a gap strictly larger than the deficiency and square starting factors.',
    'For exponent two at step 1, only six shifts through 61 survive the Pell sieve. Other forms of missing excess remain open. Outside Lean.',floor_controls=1001000,residue_bounds=22499,pell_parameters=13)
publish('shifted','Two restrictions on the exponent at excess three','ordinary proof for review',
    'With a dominant prime power, at most O(X/log X) half-exponents through X survive. At exponent 52 the prime must lie in three classes modulo 37200.',
    'Exponent 52 remains open. The numerical screen starts after the earlier fourth-power exclusion. Outside Lean.',tested=41666,remaining=11742)
publish('orderunion','Sparse prime bases across all exponents','ordinary proof for review',
    'At fixed positive odd excess and bounded cofactor to prime-power ratio, possible bases through X number O(X/(log X)^A) for every fixed A, even taking all exponents together. Also applies to every dominant prime power at excess two.',
    'Qualitative constants. Does not exclude isolated solutions, balanced factorizations or growing excess. Outside Lean.',local_checks=720,largest_witness_prime=461)

publish('uniformorder','A uniform bound for growing excess and cofactor ratio','ordinary proof for review',
    'For some c>0 put H=c(log X)^(1/3). With odd excess and cofactor to prime-power ratio both at most exp(H/2), only O(X exp(−H)) prime bases through X survive across all exponents. Includes dominant powers at excess two and some other even excess cases.',
    'The constants are impractical. Sparse bases still allow isolated solutions. Even excess has extra hypotheses. Outside Lean.',prime_order_checks=3206,composite_order_checks=2620,decompositions=853)
publish('opposite','Opposite roots and the square-coefficient exception','ordinary proof for review',
    'Comparing roots of unity with their negatives removes the D=1 exception in the uniform bound for odd weird numbers through exponent exp(H^(3/4)). For even normalized quotient the exponent is unrestricted.',
    'H is a small constant times (log X)^(1/3). Size conditions remain. No Lean verification.',local_checks=17898,decompositions=143,exceptional_residues=456)
publish('missingorder','All exponents in the uniform sparse-base theorem','ordinary proof for review',
    'The exponent cutoff and square-coefficient exception are removed. For H=c(log X)^(1/3), at most O(X exp(−H)) bases through X occur with excess, cofactor ratio and squarefree cofactor part at most exp(H/2).',
    'Uses Matveev, Bombieri–Vinogradov and Weil bounds. Constants are impractical. Isolated solutions remain possible. Outside Lean.',fibers=1660883,inputs=4684278,testers=156,rows=468,excluded=2008426,classes=4040088)
publish('fivecolumn','A larger deficiency range for excess two','ordinary proof for review',
    'For N=p^h m² of excess two with odd h and p not dividing m, the possible primes p with 2m²−σ(m²) ≤ p^(481/281−ε) have convergent reciprocal sum. The previous exponent was 22/13.',
    'No dominance or rank assumption. Larger deficiencies and isolated solutions remain open. Outside Lean.',rescalings=385,divisibility_checks=11936,saturation_controls=9145)
publish('strictshift','Individual bounds for a square paired with a higher power','ordinary proof for review',
    'At excess two, N=U p^h q² with exact powers requires q ≤ 100 U^(4/3) for h≥5 and q ≤ 55 U^(7/5) for h=3. For prime squarefree part this limits every prime power in the square root.',
    'No rank or deficiency cutoff. Smaller powers remain open. Relies on the earlier two-power identities. Outside Lean.',strict_comparisons=2448,prior_replays=4)
publish('carryholes','Where divisor sums must be missing at arbitrary excess','ordinary proof for review',
    'If deleting two full prime powers from a primitive odd weird number leaves U≥10⁶ and N>10⁶ U^(26/3), more than U^(14/15)/500 sums of divisors of U must be missing. A free carry also gives a localized 80% missing interval under the stated small-hole hypothesis.',
    'No general upper bound rules out this concentration yet. Synthetic checks only, outside Lean.',synthetic_inputs=6,expansions=12000)
publish('threebridge','Three large primes after a gap in divisor sums','ordinary proof for review',
    'For a primitive odd weird N=U p^h q^a, the bound N ≤ 10⁶ U^(26/3) now reaches log U ≤ (4.2·2^.5577−ε)B² when all primes of U are at least B, for sufficiently large B. The earlier coefficient used 4 instead of 4.2.',
    'Asymptotic with no effective threshold. Depends on earlier interval and shifted-prime results. Outside Lean.',tangent_checks=12001,paired_grids=1983)
publish('adaptivegap','Covering the full three-prime range at arbitrary excess','ordinary proof for review',
    'The two-power bound N ≤ 10⁶ U^(26/3) reaches log U ≤ (5·2^.5577−ε)B² for rough U, and (5−ε)Y with a qualifying small-prime part. The shift now depends on the width of the first gap.',
    'Asymptotic with no effective starting threshold. A fourth remaining prime needs a further argument. Outside Lean.',paired_grids=4899,synthetic_deficiencies=149839,prior_replays=3)
publish('fouralign','Four remaining factors and a parity contradiction','ordinary proof for review',
    'At arbitrary excess the two-power bound reaches log U ≤ 5.04·2^.5577 B² for rough U and 5.04Y with a qualifying small-prime part. If four remaining factors align too closely, an integer polynomial would be constant, contradicting parity.',
    'Covers the beginning of the four-factor range. No effective threshold. Outside Lean.',coefficient_tests=1536,parity_patterns=128,grid_spacings=79800,layer_examples=210)
publish('alignall','An alignment obstruction for arbitrary multiplicities','ordinary proof for review',
    'A parity and moment argument rules out the constant polynomial behind close prime alignment for any multiplicity pattern. Applies to slowly growing factor counts under the stated size and deficiency bounds.',
    'This gives a separated residue. Covering all divisor sums still needs a further argument. Outside Lean.',odd_branch=177930,even_branch=207922,binomial_checks=321)
publish('rationalcover','Covering wider gaps with several prime residues','ordinary proof for review',
    'A growing number of clustered factors gives missing fraction at most m^(−1/2+θ+o(1)) under the stated prefix conditions. Includes two-power size exclusions with five remaining factors at θ=.05 and six at θ=.01.',
    'Requires a dense initial set, even prefix deficiency, small final deficiency and controlled factor ratios. Outside Lean.',single_meshes=9733,combined_meshes=5000,degree_insertions=22023,endpoint_batches=5000)
publish('farbands','A distant prime after three or four clustered factors','ordinary proof for review',
    'The missing fraction stays below m^(−1/2+o(1)) under the stated hypotheses even at integer-power scales. A polynomial divisibility test eliminates the last slope family.',
    'Requires a dense prefix and small positive final deficiency. See farall for the extension to larger clusters. Outside Lean.',slope_patterns=7862,division_patterns=30,synthetic_polynomials=1212)
publish('widerfour','A wider four-factor range','ordinary proof for review',
    'Extends the two logarithmic size ranges from coefficient 5.04 to any fixed coefficient below 5.15625. This bounds a final pair of prime powers at arbitrary excess under the prefix hypotheses.',
    'Relies on the earlier analytic and polynomial arguments. No effective threshold or Lean verification.',single_meshes_replayed=9733,combined_meshes_replayed=5000)
publish('farall','A distant prime after a growing cluster','ordinary proof for review',
    'A reciprocal polynomial and a modulo-four obstruction remove every exceptional prime scale under the farbands hypotheses. The factor count can grow subject to the stated height bound.',
    'Requires a dense initial divisor sum set, even initial deficiency, small final deficiency and controlled cluster spread. Outside Lean.',patterns=192801,reciprocal_cases=529,local_expansions=2496)
publish('farpower','A distant prime raised to any odd exponent','ordinary proof for review',
    'Extends the growing-cluster hole bound to arbitrary odd exponents of the distant prime. For even exponents a single relation between the exponent, cluster size and scale remains.',
    'Requires the farall prefix conditions. See fareven for the remaining scale. Outside Lean.',binary_candidates=91800,reciprocal_cases=76,degree_checks=18339,integer_checks=1829)
publish('fareven','A distant prime to every positive exponent','ordinary proof for review',
    'The exceptional even-exponent scale splits into two cases. Coefficients at roots of unity and reduction at a slope prime exclude both under the growing-cluster hypotheses.',
    'Requires a dense prefix, small deficiency and controlled cluster spread. See centralmesh for multiple distant primes with bounded tail growth. Outside Lean.',binary_shapes=570,local_pairs=780,power_candidates=22,geometric_checks=175,next_coefficients=30)
publish('centralmesh','Arbitrary prime spacing after a dense prefix','ordinary proof for review',
    'A central interval suffices to insert the first product scale. The missing fraction stays small across multiple distant prime powers. Extends the two logarithmic coefficients from 5.15625 to any fixed value below 6.',
    'Requires a dense initial set, controlled tail count and final deficiency, with a separate deficiency-one condition for squares. Outside Lean.',tent_centers=48,widths=2000,vertex_checks=1095,finite_intervals=302)
publish('onegap','Deficiency one with two remaining factors','ordinary proof for review',
    'A positive integer separation bound controls both remaining factors at any spacing. Extends both logarithmic coefficients for the two final powers to any fixed value below 8.',
    'Uses the earlier prefix construction. Deficiency one with three or more large remaining factors still needs a general argument. Outside Lean.',identities=250048,shifted=29041,multiple_steps=18933,bitsets=429)
publish('threeone','Three remaining factors at deficiency one','ordinary proof for review',
    'Under the stated product ceiling, parity and a cubic moment give enough room to insert the first product. Extends both logarithmic coefficients to any fixed value below 8.3.',
    'Three remaining factors require v≤s^3.15 and the stated hole and deficiency bounds. See wideshift for a larger range. Outside Lean.',parity_checks=6472,widths=19828,moments=276,square_cases=49)
publish('wideshift','Switching primes at a deficiency-one prefix','ordinary proof for review',
    'Two congruences supply a translation with sufficient overlap in the wider three-factor range. Extends both logarithmic coefficients to any fixed value below 10.',
    'Assumes the stated prefix and deficiency bounds. The three-factor product still has a size ceiling. Outside Lean.',cyclic_checks=100000,zero_identities=2376,quotient_tests=567)
publish('inertprefix','Excluding deficiency one throughout fixed logarithmic ranges','ordinary proof for review',
    'A quadratic character sieve excludes deficiency-one prefixes at every fixed budget coefficient. The two final powers bound now reaches any coefficient below 15. At excess two only O(log B) squarefree parts up to a fixed power of B remain in the stated range.',
    'Asymptotic with the stated small-prime and size assumptions. No effective cutoff. Individual exceptions remain open. Outside Lean.',progressions=60,local_orders=3030,inert_tests=763,moments=24,dyadic_blocks=57)
publish('roughdual','Excess two · a bounded list across varying prime cutoffs','ordinary proof for review',
    'For admissible cuts with K≤B^A, only O(1) distinct squarefree parts K per interval [U,U²]. When Y/B grows without bound, K must exceed a fixed positive power of B. Includes a separate cost bound for fixed prime K.',
    'Requires deficient small part, Y≥exp(c)B and log h≤CY. No numerical cutoff or exclusion of individual large exceptions. Outside Lean.',orders=752,splitting=7926,weights=23,periods=7510,cross_terms=230,moments=80)
publish('shiftedpair','Excess two · deficiency exponent 23/13','ordinary proof for review',
    'For prime squarefree part p, the possible p with D≤p^(23/13−ε) have convergent reciprocal sum. A half-unit shift gives a sharper count for two primes, with no rank or roughness restriction.',
    'Requires the stated deficiency bound and earlier counting lemmas. Exceptional primes may still support solutions. No Lean verification.',determinants=1508,factorizations=5274)
publish('prefixpair','Excess two · a near-perfect square in the three-prime case','ordinary proof for review',
    'With prime squarefree part p and D≤p^(515/289−ε), the possible p have convergent reciprocal sum. A square-root congruence counts small factors of varying deficiency.',
    'The bound permits isolated solutions and leaves larger D open. Depends on earlier counting lemmas. Outside Lean.',unit_roots=33780,square_divisibility=18751,greedy_crossings=16771)
publish('primevolume','Excess two · counting all prime squarefree parts by number size','ordinary proof for review',
    'Through X, at most X^(349/1152+o(1)) odd excess-two solutions have prime squarefree part. Includes all deficiencies, ranks and odd exponents.',
    'Counts N rather than primes by p. Individual solutions and composite squarefree parts remain open. Outside Lean.',scale_pairs=19321,overshoots=61,binary_jumps=57900,index_bounds=50650,progressions=39)
publish('smallkernel','Excess two · composite squarefree parts','ordinary proof for review',
    'Through X, the count for squarefree part ≤X^δ is at most X^(max(δ,5/14)+o(1)). Without that cutoff the exponents are 5/14 for at most two odd exponents and 9/22 for at most three.',
    'Individual solutions remain possible. The three-prime extension uses the earlier prefix estimate. Outside Lean.',partitions=3843,two_power_cases=2,mixed_identities=6111,positive_excess=896,ordered_triples=884)
publish('twosided','Excess two · counting from both sides of a divisor split','ordinary proof for review',
    'For all odd solutions of σ(n)=2n+2 through X, the proposed count is O(√X/(log X)^0.10). The logarithmic exponent increases from 0.04 with no restriction on prime factors.',
    'This allows infinitely many candidates. Uses earlier prefix estimates and the prime number theorem in fixed progressions. Outside Lean.',crossings=57933,coprime_moduli=157232)
publish('multishift','All weird numbers · a uniform small-excess count','ordinary proof for review',
    'For any fixed 0<c<1/2, the proposed count through X with excess at most Y is O(Y√X/(log X)^c). Both parities and arbitrary prime patterns are included.',
    'The estimate permits individual examples and is ineffective for large excess. No practical threshold or Lean verification.',primitive=523,jumps=508,shared=14,transfers=266,moduli=2032,aggregate_comparisons=3600,crt_means=3)
publish('logpowers','All weird numbers · every fixed logarithmic power','ordinary proof for review',
    'For fixed A>0, the proposed count through X at excess ≤Y is O_A(Y√X/(log X)^A). This implies convergence of the reciprocal square roots of odd excess-two solutions.',
    'The constants depend on A. Large excesses and isolated solutions remain open. No Lean verification.',distinct_indices=30401,primitive=673,short=8507,long=5509,means=15,direct_sums=249999)
publish('balancedrank','Small excess · a growing logarithmic exponent','ordinary proof for review',
    'With D=log log X and T=log log D, the proposed count through X at excess ≤Y is Y√X exp(−D(T−log T)/(2 log 2)+O(D)). Applies to either parity and all prime patterns.',
    'The onset may be enormous. No individual exclusion, practical cutoff or Lean verification.',predecessor=598,complement=499,nontrivial_H=833,crt_residues=1440)
publish('fiveadic','Dominant prime · near-dominant power requires k≥480','ordinary proof and integer certificates',
    'For an odd excess-two solution n=pm with prime p>m>1 and q^(2k) exactly dividing m with 3q^(4k)≥2m, k must be 0 or 24 modulo 120 and n>10^34559.',
    'The size bound applies only with both dominance conditions. Other families and higher exponents remain open. Outside Lean.',indices=8,new_polynomial_pairs=6,lift_digits=39,moduli=4)
publish('pellthree','Dominant prime · two billion primes required at quotient three','computer-assisted proof for review',
    'For odd excess two n=pm with prime p>m>1 and q² exactly dividing m, either 2m>51q⁴ or m has more than two billion primes above 10¹⁰ and n>10^80000000000.',
    'Only exact squares in the dominant-prime construction are covered. The large alternative remains open. Outside Lean.',head_primes=664579,tail_primes=454387932,orbit_checks=167,index_classes=720720)
publish('pellfilter','Dominant prime · 330 trillion large primes at quotient three','computer-assisted proof for review',
    'For odd excess two n=pm with prime p>m>1 and q² exactly dividing m, either 2m>51q⁴ or m has over 330 trillion primes above 10¹⁰ and n>10^21600000000000000.',
    'This leaves unbounded ranks and the other constructions open. Uses explicit prime progression bounds. Outside Lean.',surviving_classes=141336,projection_checks=148)
publish('quotient51','Dominant prime · quotients 51 and 75 excluded','ordinary proof for review',
    'For odd excess two n=pm with prime p>m>1 and q² exactly dividing m, either 2m>99q⁴ or m has over 330 trillion primes above 10¹⁰. A forced divisor sum and a 30-step cycle exclude 51 at every rank.',
    'Quotient three and quotients from 99 onward remain open. Outside Lean.',balanced_seeds=4,period=30,forced_indices=4)
publish('normorbit','Pell quotients · unbounded exponents and varying quotients','ordinary proof for review',
    'In the dominant-prime excess-two branch with q² exact, write m=q²y². After fixing a deficient square prefix of y², if remaining primes are at least B and j≤(log B)^C, then log y eventually exceeds every fixed power of B.',
    'Unconditional size estimate with ineffective onset. Bounding B itself for j≤B^C uses GRH. Small prime factors and larger quotients remain open. Outside Lean.',norm_examples=4167,group_counts=8,harmonic_checks=2400)
publish('normsupport','Varying small primes · odd squares of excess 3, 7 or 11','ordinary proof for review',
    'For odd squares of excess −1, 3, 7 or 11 with q² exact and the stated quotient and size bounds, the number of distinct primes below B other than q grows at least as the fourth iterated logarithm divided by log 4, asymptotically.',
    'No GRH assumption. This has no practical cutoff and leaves larger quotients and squares with every exponent at least four open. Outside Lean.',gap_examples=62200,affine_groups=7,offsets=7)
publish('heightpower','Higher prime powers · a uniform exponent bound','ordinary proof for review',
    'For exact q^a with a≥3, an explicit height bound forces a to grow when excess, quotient and squarefree part of the cofactor are small. This includes dominant powers at excess two and near-dominant powers at fixed odd excess.',
    'Balanced factorizations, larger parameters and exponents one and two remain outside this estimate. Uses Bérczes–Evertse–Győry. Outside Lean.',polynomial_gcds=16758,full_powers=4973,synthetic_controls=252)
publish('nestedcount','Balanced factors · recursive count at fixed squarefree part','ordinary proof for review',
    'For odd n up to X with fixed nonzero offset and prescribed squarefree part, the count is at most X^(0.188263+o(1)), improving 3/14. For odd offsets this counts the entire family.',
    'This is a counting estimate. It permits isolated solutions and does not sum over unrestricted squarefree parts at excess two. Outside Lean.',congruences=108162,pair_checks=21145,grid_points=570)
publish('cubeaggregate','Cube-root count across squarefree parts','ordinary proof for review',
    'At excess two, at most X^(1/3+o(1)) odd solutions up to X have squarefree part at most X^(1/3), or have at most two odd exponents. The argument extends to odd weird numbers of subpower excess.',
    'Larger squarefree parts with three or more odd exponents remain outside the cube-root estimate. This allows isolated solutions. Outside Lean.',pair_endpoints=5342,spacing_bins=6373,mixed_checks=19638)
publish('oddgroups','Excess two · three and four odd exponents','ordinary proof for review',
    'Odd excess-two counts through X have upper exponents 5/14 with at most three odd exponents and 13/28 with at most four. All even exponents are unrestricted.',
    'The count permits individual solutions. The two reconstruction bounds alone do not improve the five-prime case. Outside Lean.',scale_checks=374835,deletion_checks=21433,three_block_checks=25)
publish('supportpower','Rough abundant numbers · a power bound on divisor-sum primes','ordinary proof for review',
    'For least prime P sufficiently large, log n ≤ P^(4−ε) forces more than P^(ε/100000) distinct primes in σ(n), for fixed 0<ε≤1. The same power bound with ε=1 holds at bounded exponents without a size limit.',
    'With unrestricted size and exponents the lower bound is (1−o(1)) log P / log log P. Small P and larger divisor-sum support remain open. Outside Lean.',crt_checks=331,root_lifts=530,packing_checks=2000,mass_checks=20188)
publish('tailmoment','Odd weird candidates · a restriction at every prime cut','ordinary proof for review',
    'For a least witness split at P, put u=log P/log(2s) with s distinct primes in the tail divisor sum. When u grows and log n ≤ P^(2−ε), the number k of distinct primes below P satisfies 4^k log(2k+2) ≫ min(log P,u log u).',
    'Requires a nonempty tail. Large divisor-sum support and very large exponents remain open. Outside Lean.',prefixes=3970,group_checks=5394,moment_checks=25159)
publish('densitygrid','Odd weird numbers · upper density below 0.0035%','computer-assisted bound for review',
    'With the 61-smooth exclusion, the upper density among odd integers is at most 0.00349621425556%. The separate massgrid result gives a stronger bound using Fang’s exclusion through 10²¹.',
    'Uses the prior 61-smooth exclusion. A positive upper bound still permits witnesses. Outside Lean.',recurrences=13562934,cores=1074,branch_exclusions=79435)

publish('uniformflip','Odd weird bases · a simultaneous test across an entire prime interval','ordinary proof for review',
    'An odd weird base would force many odd weird m at every large Y for which mb is pseudoperfect whenever 2 ≤ b ≤ Y and b does not divide m. Every prime between Y^0.68 and Y gives a primitive representation, but repeating the largest prime of m preserves weirdness.',
    'Conditional on an odd weird base. The resulting density lower bound for transitions is still below the known upper bound. Outside Lean.',prime_checks=816,scale_sequences=200)

publish('powerflip','Every multiplier through a power of a weird number','ordinary proof for review',
    'Any odd weird base would imply arbitrarily large odd weird m with bm pseudoperfect for every 2 ≤ b ≤ m^(2/5). In the even control m=6071999710 all multipliers through 33606 work.',
    'Uses a Fourier estimate for triples of primes. No odd base or nonexistence proof. Outside Lean.',multipliers=33605,repeated_primes=6,triple_windows=33)

publish('splitdecode','Small excess · recovering primes on both sides','ordinary proof for review',
    'The growth factor drops from 2 to 1.801938, raising the uniform saving coefficient from 0.72134 to 0.84909. Odd excess-two solutions through X with at most (log log X)/log 2 linear primes number at most √X exp(−(log X)^0.15) eventually.',
    'Uses the earlier prefix and shifted-prime estimates. No effective cutoff, exclusion of isolated solutions or Lean check.',partitions=186186,index_tests=1260,primitive_examples=673)
