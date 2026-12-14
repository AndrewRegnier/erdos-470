# A third of a prefix must be missing

Take the notation and the first two conclusions of [splitlift](splitlift.md). Outside at most X exp(−1.043 Y) exceptions for sufficiently large X, every primitive odd weird n ≤ X also has an integer y with

    m P^(−.19) ≤ y ≤ m,
    |[0,y] ∖ S(m)| ≥ (1/3 − o(1)) y.

Here S(m) consists of sums of distinct proper divisors of the small-prime part m. In fact we can count only missing integers in [P^.65, min(y,T−P^.65)] with the same asymptotic constant, where T=σ(m)−m. This strengthens a single missing value into a density condition at some scale. The exceptional set could still include all primitive odd weird numbers. This is an ordinary asymptotic proof for review.

## A uniform discrepancy estimate

For a prime q and a finite set H of integers in [0,U], count pairs x in H, z in an interval J of consecutive integers with ax+z=t modulo q. The mean term is |H| |J|/q. For a uniform nonzero residue a the mean square of the **supremum** of the absolute discrepancy over t and J is

    ≪ log²(q) |H| (1+U/q).

Indeed with F(j)=∑_{x in H} exp(2πijx/q), Fourier inversion and the geometric series give a simultaneous upper bound ∑_{0<|j|≤q/2} |F(aj)|/(2|j|), even for intervals longer than q. Apply weighted Cauchy and average. Parseval gives ∑|F(j)|²=q∑ c_i² for the residue multiplicities c_i≤1+U/q. The estimate holds also for inverse slopes.

Use a dyadic base D ≤ P < 2D for counting. Put h=1/log D, M=m D^(−.19), A=[0,⌊m/4⌋] in integers. For fixed m and q in [D^.91,2D], require the following for slope r modulo q.

* With inverse slope, H=A or A ∖ S(m), error at most h² |A| M/q for all intervals.
* With direct slope, H=[0,y] ∖ S(m), error at most h² |A| y/q. Test y=⌊m/4⌋ and the ceilings of M(1+h)^j for integers j≥0 through the first point reaching m, clipped at m.

There are O(log² D) tests. Since m≥D^.909, M≥D^.719, the fraction of bad slopes in the first test is at most

    D^o(1) (q²/m+q)/M² ≤ D^(−.347+o(1)).

The second costs at most D^o(1)(q²/M+q)/m². Together they cost ≤D^(−.30). Thus at most O(D^1.70) ordered pairs (q,r) of distinct tail primes fail for this m, allowing O(D/q) integers per residue.

Use the last pair count in splitlift with one important ordering detail. Fix wQ/(qr) first. The cutoff D^.6 recovers w, and the mesh applied to m with scale D^.91/(4 log₂ X) leaves exp(o(Y)) choices of V, hence m=Vw, independently of the omitted pair. The fixed integer has radical ≤X D^(−2.275+o(1)). Counting bad pairs **after** fixing m gives net saving exponent 2.275−1.70=.575 in (1) of splitlift, hence coefficient at least √1.15 > 1.043. All other exclusions there have strict slack too. We may now use both orientations of every distinct pair.

## Lifting with holes

Suppose every tested prefix has at most δy holes, δ=1/3−10h. For every q other than the two retained primes r and s=P, match the current target by a+rb modulo q with a,b in A. The raw count is (1+O(h²))|A|²/q by multiplying the congruence by the inverse of r. Removing a holes uses the same inverse test, removing b holes uses the direct test. At most a fraction 2δ+O(h²) of the main term is lost. Subtract and divide by q as in splitlift. All layers are disjoint by the first omitted prime.

The remaining target e differs from E rs/Q by at most O(mP^.09), by geometric summation. Hence .5mrs/P^1.09 ≤ e < 2mr. If e>(1+h/2)mr, take the extra divisor mr in surviving units and set e′=e−mr. Otherwise keep e′=e. Then

    .5mrs/P^1.09 ≤ e′ ≤ (1+h/2)mr.

Put V=e′/r and Z=e′/s (V here is unrelated to the counting factor). Both exceed M/h for large D. Count a in A and integers b in [hV,(1−h)V] with a+rb=e′ modulo s. The determined integer c=(e′−a−rb)/s lies in [0,(1−h)Z] since m/e′=o(h). Both upper endpoints are below m. Write N=|A|V/s=|A|Z/r.

* The raw count is (1−2h+O(h²))N by the inverse test. Pairs with missing a cost at most (δ+O(h²))N.
* Round (1−h)V up to the next tested grid endpoint. It is ≤V+1. Missing b cost at most (δ+O(h²))N by the direct test modulo s.
* Count missing c via pairs (a,c) satisfying a+sc=e′ modulo **r**. Each determines at most one b. Rounding (1−h)Z the same way and using the reversed direct test costs at most (δ+O(h²))N.

Since 1−2h−3δ=28h, some exact representation survives. The three proper m layers scaled by 1,r,s avoid mr and each other. This represents E and therefore n by complementation, a contradiction.

Finally T=m−O(mP^(−.91+o(1))) by the tail reciprocal estimate. Removing the two endpoint strips thus costs o(y) even for the smallest allowed y. This proves the interior version.

[Finite controls](densitylift.py) · [Output](densitylift.log). The script checks the second moment inequality with exact integer discrepancy maxima and rational harmonic bounds. It also deletes one residue class modulo four from the available sums for m=315 and verifies 166 choices of primitive abundant tail and retained prime, using fixed finite cutoffs h=.01. These are successful witnesses, not an exhaustive finite analogue of the asymptotic theorem.
