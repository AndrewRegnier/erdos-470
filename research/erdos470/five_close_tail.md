# Five tail primes in a common short interval

Let the core be a covered 105 prefix as in the [three-tail theorem](anchor105_three_gaps.md). Append five distinct larger primes to arbitrary positive powers. Write their smallest and largest as P and Q. If Q ≤ 13P/12, every abundant completion is pseudoperfect. This proof uses no primitivity assumption.

A perfect or abundant covered prefix already has a proper-divisor representation. If the first prime fits the width, lift its entire power. The four remaining primes are within ratio 5/4 of each other and are excluded by the [four-prime theorem](close_four_tail.md). At the empty seed 105, failure means P ≥ 31. Since its deficiency is 18, abundance requires P < 10·105/18 < 59. The permitted diameter is then less than five, too small for five distinct odd primes.

At a nonempty deficient prefix m and a failed first width we have m ≤ 3(T−35)/2 < 3P/2, with T the proper divisor sum. For deficiency D the reciprocal bound gives DP < 10m, so D < 15. Since D is 6 modulo 12, D = 6. In particular T = m−6, P ≥ m−40 and m > 3P/5. The proper-digit subset sums contain [18,T−18] and their consecutive gaps are at most two. Put W = m−42 and H = Q−P ≥ 8.

## A central interval for P ≥ 10⁸

Use the proper core digits at scales 1,P,Q. Write J for the least nonnegative integer with JH ≥ P−W−1 and put R = 18(1+P+Q)+PJ. Then H ≤ W+1 and J ≤ 1+(2P/5+41)/8 < W. The [two-digit lemma](CloseDigitLayers.lean) gives the interval [R,T(1+P+Q)−R]. In particular R < P²/18. The interval width exceeds 2Q, so we may append each of the other three singleton scales while retaining radius R.

For a composite divisor t of the tail k, all preceding divisor scales have already been attached in increasing order after the singletons. There are five distinct earlier divisors of k at least tP/Q². For each distinct prime dividing t use the single deletion. Choose any two prime factors of t with multiplicity, and for every prime absent from t replace those two factors with that prime. Each replacement divides k, is strictly smaller than t since Q < P², and contains a distinct absent prime. Every deletion is at least t/Q. This proves the stated count also for a pure prime power. The width already attained, including endpoints, exceeds
\[
 (5TP/Q^2)t-2R > 2t
\]
because t ≥ P² and 5TP/Q² ≥ (3−30/P)(12/13)². Thus successive translates by the proper core digits scaled by t join throughout, preserving R. The final interval is [R,Tσ(k)−R]. Its upper endpoint exceeds the actual excess e since Tσ(k)−e = m(2k−σ(k)) > mk/2 > R, using σ(k)/k < (P/(P−1))⁵ < 3/2.

## Attaining the lower end for H > 40

The actual excess is 6 modulo 12. For 0 < e < 2m the full unit layer represents it by the [core fringe calculation](far_low_digits.md). Otherwise we need only consider 2m ≤ e < R. Write the five primes in increasing order P,p₂,p₃,p₄,Q. Let c = 18+(Q−p₂)+(p₃−p₂), and let t = floor((e−c)/p₂). Here p₃+H ≤ 7P/6 < 2m−42. Hence p₂+c ≤ 18+p₃+H ≤ 2m−24, so t ≥ 1. The bound e < R gives t < T.

If t−1 is attained by proper core divisors, put that digit on p₂ and one on either P or Q. Otherwise t ≥ 3 and t−2 is attained, since consecutive attainable digits differ by at most two, and 0 and 1 are attained. Put t−2 on p₂, one on p₃ and one on either P or Q. The two resulting residuals differ by H. They are at least 18, by e ≥ p₂t+c and the definition of c, and at most 18+p₃+H by e < p₂(t+1)+c. Throughout this interval the only possible failures in the full unit layer lie in [m−23,m+17], of diameter 40. One of the two residuals is therefore attained. All chosen layers are disjoint and their divisors are proper in the full number.

## Positive excess when H ≤ 40

Put U=H+1 and use the local expansions of [the four-prime proof](close_four_tail.md) with five factors. For offsets cᵢ=pᵢ−P put bᵢ=1 if the exponent is at least two and zero otherwise, gᵢ=1 if at least three, and dᵢ=cᵢ−bᵢ. Write z=1/P and J₁=σ(k)/k−1. Direct multiplication gives
\[
 J₁=5z+Bz²+Cz³+E_4,  B=10-\sum_i d_i, 
 C=10-4\sum_i d_i+\sum_i(c_i^2-2b_ic_i+g_i).
\]
In particular V=5C−B² is the sum of (dⱼ−dᵢ)² over pairs minus 50 minus five times the number of exponents exactly two. Each difference is at least 2(j−i)−1. Their squared lower bounds sum to 130, so 55 ≤ V ≤ 10U². Also |B| ≤ 7U and |C| ≤ 8U² for U ≥ 9.

For clarity a uniform Taylor bound follows by expanding each local factor in w=z/(1+cᵢz). At |z|=1/(2U) we have |w| ≤ 1/U. The absolute value of the product minus one is at most (1+1/(U−1))⁵−1 ≤ 10/U, by the expansion or by monotonicity of U times this bound for U ≥ 9. Cauchy's bound on coefficients gives |E₄| ≤ 320U³/P⁴ for P ≥ 4U. With A=5P−B, the residue E=AJ₁−25 differs from V/P² by at most 2000U³/P³. Since U ≤ 41 and P ≥ 10⁸, this yields E ≥ 1/P² and 6E < J₁ (use J₁ ≥ 1/P). The exact [integer short-residue inequality](ClosePrimeSpread.lean) with t=25 now gives 25e ≥ 6kE ≥ 6P³. This exceeds 25R and completes the large-prime proof.

## Small primes

For P < 10⁸ the core satisfies m ≤ P+40. The [unit-core classifier](bounded_unit_cores.py) through 10¹⁶ leaves only m=1155 in this range among nonempty covered prefixes of deficiency six. At that core 1115 ≤ P < 1925 and the four later primes are at most floor(13P/12). The [finite replay](five_close_small.py) found 206,213 potentially abundant supports. It checks the radius, initial width, five-predecessor width, and final upper endpoint directly with their actual prime values. At 204,875 supports with H>40 the same low-fringe argument applies, since the checker verifies p₃+H ≤ 2m−42 and R < PT. At the remaining 1,338 supports the exact exponent-box traversal needed 1,338 boxes; every nondeficient minimum already had its excess in the central interval or was perfect. No positive excess below R occurred. A pseudoperfect minimum supplies all its multiples. All stacks were exhausted. Replay with `python3 five_close_small.py`.

The generic digit heuristic alone failed at the squarefree tail (1297,1301,1303,1307,1319), with excess 10759753353502230. The five-predecessor width certificate covers that support. This example distinguishes a failed digit heuristic from a missing representation.
