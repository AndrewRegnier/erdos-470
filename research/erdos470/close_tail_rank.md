# Fixed tail rank and a narrow first failed width

Fix an integer r ≥ 4. Consider a nonempty covered 105 prefix with a failed first width, followed by exactly r distinct larger primes with unrestricted positive exponents. Let P,Q denote their endpoints and H=Q−P. There is no sequence of odd weird numbers in this family with P tending to infinity and H/√P tending to zero. This is an ordinary asymptotic proof; all implicit constants may depend on r. The prefix support size can vary without bound.

Write m for the core, D=2m−σ(m), T=m−D. A nondeficient covered core is already pseudoperfect. For a deficient core the inherited width bound gives m < 3P/2. Abundance of a completion gives DP < 2rm by the reciprocal estimate. Hence 6 ≤ D < 3r and m > 3P/r. Put U=H+1. Then Q/P tends to one and DU²/P tends to zero.

Let the tail product be k and write its index as 1+J. For offsets cᵢ from P let bᵢ and gᵢ indicate exponent at least two and three, respectively. Write dᵢ=cᵢ−bᵢ and h for the number of exponents equal to two. Multiplying the finite geometric factors at z=1/P gives J=rz+Bz²+Cz³+Oᵣ(U³z⁴), with

* B = binom(r,2) − Σ dᵢ,
* C = binom(r,3) − (r−1)Σ dᵢ + Σ dᵢ² − h.

The coefficient error is uniform in all exponents. On the circle |z|=1/(2U), each single inverse prime has modulus at most 1/U. The absolute value of the full product minus one is at most (1+1/(U−1))ʳ−1 = Oᵣ(1/U). Cauchy's coefficient estimate and the geometric tail bound give the stated remainder for P ≥ 4U. This proof applies also to constant H.

The [pinned coefficient and variance lemmas](CloseTailRank.lean) verify the list identity and the sign under the spacing bound. Put V=rC−B². Expanding gives the sum of (dⱼ−dᵢ)² over pairs, minus r²(r²−1)/12 and minus rh. Odd distinct primes imply dⱼ−dᵢ ≥ 2(j−i)−1. Summing these squared lower bounds gives r(r−1)(2r²−2r−1)/6. After subtracting both penalties the result is positive for all r ≥ 4, as follows by expanding in r−4. Also the endpoint pair alone contributes at least (H−1)². Thus V is between two positive constants depending on r times U²: for large H use that endpoint inequality, and for the finitely many smaller H use strict positivity.

Set A=rP−B and E=AJ−r². Then E=V/P²+Oᵣ(U³/P³). Consequently 0 < DE < J eventually and E is bounded below by a positive constant times U²/P². The [integer residue lemma](ClosePrimeSpread.lean) gives r²e ≥ DkE for the actual positive excess e. Since k ≥ Pʳ, this grows at least as a positive constant times U²Pʳ⁻².

For the interval put W=T−36. The [two-digit construction](CloseDigitLayers.lean) at 1,P,Q gives radius R=18(1+P+Q)+P ceil(max(0,P−W−1)/H). Here H ≤ W+1 eventually, and the ceiling is at most P/H+1 < W because H ≥ 2(r−1) and W ≥ 3P/r−Oᵣ(1). Hence R/P² ≤ 1/(2(r−1))+o(1). The initial interval width is at least (6/r−1/(r−1)−o(1))P², enough to attach all remaining individual prime scales. At every composite divisor scale t of k there are r preceding distinct scales of size at least tP/Q², by the deletion and replacement construction in the [five-prime argument](five_close_tail.md). Their contributed width is at least rTtP/Q²−2R ≥ (3−1/(r−1)−o(1))t > 2t. The proper digit gaps are at most two, so this attaches all divisor scales and gives [R,Tσ(k)−R]. The top exceeds e because σ(k)/k tends uniformly to one.

For r ≥ 5 the excess lower bound exceeds R eventually. At r=4 and bounded H the displayed asymptotic orders alone need a coefficient comparison; the stronger [four-prime theorem](close_four_tail.md) covers this rank directly. Thus a growing sequence satisfying the hypotheses cannot be weird. For r=5 the [explicit short-interval theorem](five_close_tail.md) works up to Q=13P/12, including small cores and primes. For larger ranks, H of order √P or greater escapes the present argument.
