# Five close primes followed by one unrestricted distant prime

Take a nonempty covered 105 prefix m and a failed first width. Append five distinct larger prime powers with smallest prime P and largest prime Q, then a sixth prime q>Q to any positive exponent. If P ≥ 10⁸, 40 < Q−P ≤ P/25, and q ≥ 2P, every abundant completion is pseudoperfect. The factorization and the failed-width hypothesis concern the given prefix. No primitivity is required. The product of the five close prime powers is denoted by k.

Write N=mk after the five close prime powers. A nondeficient prefix m is already pseudoperfect. For deficient m the six-prime reciprocal estimate gives DP<12m<18P, where D=2m−σ(m) is positive and is 6 modulo 12. Hence D=6, T=σ(m)−m=m−6, and m>P/2. If N is nondeficient, perfection or the [five-close theorem](five_close_tail.md) at the same prefix supplies a representation. Suppose N is deficient.

## A central interval at the penultimate prefix

Use the same interval construction at 1,P,Q as in the five-close theorem, with H=Q−P≥8 and W=T−36. Now m>P/2 gives R=18(1+P+Q)+P ceil(max(0,P−W−1)/H) < P²/15. The starting width exceeds 2Q and the five-predecessor estimate gives width before each composite scale t at least (5TP/Q²)t−2R > 2t because 5TP/Q² > (5/2−30/P)(20/21)². For each sorted divisor t of k attach the scaled proper digits of m. In addition attach the optional full-core weights mt for all t<k. This last step can be done after processing all proper-digit layers, since the interval width Tσ(k)−2R exceeds m·k/P, the largest of these optional weights. The resulting interval runs from R to T_N−R, with T_N=σ(N)−N, among the proper divisors of N.

For q ≥ 2P, abundance gives 3/m < 5/P+1/q ≤ 11/(2P). Therefore m>6P/11 and p₃+H ≤ 27P/25 < 2m−42. With H>40 the [low-fringe argument](five_close_tail.md) actually represents **every integer** from 2m to R: its two residuals differ by H and at most one can lie in the missing band. The initial bound t<T follows from R<P²/15 and T>P/2−6. These representations use only proper divisors of N. For smaller targets all full unit-layer digits of m are available. Their first copy ends at m−6 and their second begins at m, with consecutive gaps at most two inside each copy. The second ends at 2m−6, within six of 2m. Reflecting in T_N now gives a full central interval [2m,T_N−2m] of proper digits at N, with consecutive gaps at most six everywhere.

## Last primes below N/8

Let q<N/8. Then 6q ≤ T_N−4m+1 for P≥10⁸: even the core proper digits scaled up by k give T_N ≥ (m−6)k = N(1−6/m). Attach disjoint proper-digit layers at scales 1,q,…,qᵃ. At scale qʲ the previous width is at least T_N qʲ⁻¹−4m+1 ≥ 6qʲ. The high-digit gaps are at most six. Their translates join to give every integer from 2m to T_Nσ(qᵃ)−2m. This upper endpoint exceeds the actual excess e, since T_Nσ(qᵃ)−e=N(2qᵃ−σ(qᵃ))≥Nqᵃ/2. For a smaller positive e the actual excess is 6 modulo 12, and all such e<2m are supplied by full core digits. Thus each abundant completion in this range is pseudoperfect.

## The exact terminal alternative

Let D_N=2N−σ(N)>0. The endpoint deficiency is 6 modulo 12, since σ(m) is divisible by 192, and the odd N is divisible by 3. We have R<N/32. A fresh prime q≥N/8 that makes Nqᵃ abundant satisfies qD_N<2N by saturation, so D_N=6. If a≥2 and Nq is nondeficient, its positive excess e₁=2N−6−6q (or zero in case of perfection) already tests the first power. If Nq is deficient but Nqᵃ is abundant, saturation places q strictly between (2N−6)/6 and 2N/6, an open interval of length one. Since 3 divides N, that interval has no integer. Thus Nq is abundant or perfect whenever an abundant power exists. This only requires evaluating the single e₁. If R≤e₁≤T_N−R the central interval suffices; if e₁>T_N−R, the [terminal inequality](TerminalFringe.lean) puts e₁−3q in that interval, using 3q as one further proper divisor of Nq.

For q≥N/8 the sole residual is therefore 0<e₁<R. Here e₁=2N−6−6q is **6 modulo 12** since N is an odd multiple of 3 and q is odd. The low-fringe bounds above apply here as well. Every such small e₁ is attained. For e₁<2m use full core digits; for 2m≤e₁<R the two choices of residual separated by H cannot both be missing. The construction uses only the proper divisors of N. Together the two ranges prove the exclusion for every q≥2P and 40<H≤P/25. The case H≤40 needs a new exclusion for the possible values of q=(2N−6−e₁)/6. A small value of e₁ is possible arithmetically even when the large-core central interval reaches both endpoints.

## Removing the sixth-prime bound in a growing family

Suppose now that P tends to infinity, Q−P=H>40 and H/√P tends to zero. The sixth prime can have **any value above Q**. There is no sequence of odd weird completions with these properties.

For q≥2P the preceding proof applies eventually. For Q<q<2P and q−P>24H+500, the reciprocal bound gives
\[
 2m-P> P(q-P)/(5q+P) ≥ (q-P)/11 > 2H+42 .
\]
Thus the crucial low-fringe bound p₃+H ≤ 2m−42 still holds. Every other step used only m>P/2, small H/P, and q<N/8, which hold eventually in this range. If instead q−P≤24H+500, the diameter of all six primes is little-o of √P. The [fixed-rank theorem](close_tail_rank.md) at r=6 excludes such a growing sequence. These three cases exhaust the position of q. This combines two restrictions that neither proof supplies separately.

When H≤40 the six-close alternative still works if (q−P)/√P tends to zero. Conversely an unbounded q/P² is impossible at bounded H even without a sixth-prime diameter bound. Indeed, with the five-close notation J, E, k and m, the exact signed identity is
\[
 25(σ(N)-2N)=[50m-6(25+A)]kJ+6kE .
\]
For large P, 0<6E<J/2. If N is strictly deficient, the integer bracket is ≤−1, giving D_N ≥ kJ/50 ≥ k/(50P). A sixth prime at any exponent that can reach abundance must have q<2N/D_N ≤100mP <150P². If N is nondeficient its own representation already settles every completion. Thus a genuinely open bounded-H asymptotic regime has a sixth prime no larger than a constant times P² and diameter not little-o of √P.

The bounded-diameter case now has a [five-layer fringe classification](five_fringe_choices.md). If the core represents 14, it closes for arbitrary sixth prime along the entire narrow-diameter family. Otherwise five explicit affine offsets are necessary.
