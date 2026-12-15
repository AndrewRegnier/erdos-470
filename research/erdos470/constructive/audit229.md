# Run 229 — Written audit of Run 228

The spread and window estimates, cubefree valuation bounds in
[Run 228](run228.md), and [elementary start](elementary228.md)
including the stated weaker descent pass review as asymptotic
arguments. I take the [failed-prefix input](cap225.md),
[product estimate](run227.md), composite-scale payment lemma,
and [reviewed edge bounds](audit228.md) as given. This review
does not verify Lean files, numerical searches or the separate
downstream assemblies in Runs 213 and 214.

## Fourth powers

Write A=2m−D. For either the full tail or the retained j primes
through Y=m^(2+δ), put e′=I(mT′)−2 for the corresponding product.
In the proper truncation, 2(1−k/Y)≤I(mT′)<2 by the Euler factors
and full-power minimality with weirdness. Moreover
j/p≥D/(2m)−k/Y, so pB>H+1 implies j≫D/B. The full-tail case
uses the product bound instead for e′. In both cases mp|e′|=o(1)
with a fixed power saving.

Under the narrow spread hypothesis with 0<ε<1/2, set
C=j(j+1)/2−∑(q_i−p) on the retained primes. The quadratic
coefficient includes one contribution per pair of distinct primes.
After multiplying by p the index equation gives

    Dp−Aj = AC/p + O(m^(−2ε+o(1))) − mp e′.

Thus |D−Aj/p|≤m^(−1/2−ε+o(1)). Multiplying this error by
|C|≤m^(1/2−ε+o(1)) still gives o(1), as does multiplying the
previous remainder by j. Integrality gives j(Dp−Aj)=DC.
Solving for the mean gives 2mj/D−(j−1)/2, so the consecutive
comparison points end at 2mj/D as required.

For deviations h_i from those points, h_l−h_i≥l−i for l>i.
Hence j∑h_i²=∑_{i<l}(h_l−h_i)²≥j²(j²−1)/12. The linear Taylor
term is nonnegative because f′ is increasing and ∑h_i=0.
The curvature gain dominates the fourth-power correction by
a factor ≫j²p². Thus log(1+e′/2)≫j³/p³, impossible in both cases.

For w=Q−p≤H, J=2B+⌈Q/w⌉ is o(m) by the spread. The left
endpoint at coefficient sum s is B+ps+w max(B,s−R+B).
Its increments are p or Q and the width is at least
H+w(J−2B)≥Q. Reflection sends s to 2R−s, verifying both losses.
The width already dominates BQ so the other prime scales fit.
All primes precede p², and m∑1/q_i>D/2 pays the composite
condition. After those scales the width is at least mT/2,
enough for the proper top digits. Since the opposite margin
at E is N, weirdness implies E<B+pJ+wB. The resulting upper
bound is m^(3/2+o(1)) in order of magnitude or smaller.

## Simultaneous valuations

In [the edge formula](sieve227.md) denote the upper exponent
by β to distinguish it from the requested b. At β=2 the integrand
for M vanishes linearly at 2, giving M=O((2−a)²). For any fixed
positive class density take a>b sufficiently close to 2, then
δ sufficiently small. The incoming constant is finite for this
fixed δ, so increasing β slightly preserves a positive margin.
Positive reciprocal mass gives ≫P^a squared sources. Taking a
minimum over the finite cutoff handles all small receivers and 3.

For the remaining bad receivers each term is below γ/10, so
both greedy selections fit. For a dyad at x≥P^u the pair moduli
have exponent at most 2z/u<1/2 relative to x. Each occurs once
by disjointness and unique factorization. The first moment main
coefficient is 2 times the product of the two sums of 1/(r−1),
bounded below independently of the selections. In the square,
each coordinate contributes either one reciprocal totient or
a product of two, according to equality. There are at most four
classes per tuple and the modulus is ≤x^(4z/u), with 4z/u<1.
Brun–Titchmarsh thus gives the asserted uniform second moment.
Full dyads supply positive reciprocal mass since u<2.

Each present source pays at least once via q+1 or q²+q+1.
Its total present mass is therefore ≤γP^(b−u). Missing mass
through P^(2+2c) is at most log(1+c)+o(1) by abundance and
the tail bound P^(−c), giving the contradiction for small c.
For r<P odd dividing E the valuation is zero. The stated log
size follows by using γ below (log 2)/2, the limiting class mass
in the specified interval, and log r≥(z/2)log P there. This
choice may require decreasing c. No individual growing exceptional
prime is ruled out.

## Elementary progression and descent

Sorted disjoint gaps sum to at most X. The repeated gap supplies
≫n/R pairs against O(R) needed because n/R²≥K³. While half
remain the bin bound gives a same-class span ≥W/(132R) by
spacing d and W≥1000dR. The crude O(R log X)=o(n) cost therefore
closes the induction before freezing survivors.

For an expensive group every adjacent gap within a component is
≤a by maximality. A first cumulative distance exceeding a would
be ≤2a<τ, impossible. The component intervals at a have total
length ≤2a per component and those at τ have length ≥τ each
without overlap between components in a class. Distinct expensive
ranges are ordered and disjoint by maximality on the same frozen
set. Monotonicity of V bounds the product by 66R. For factors
at least two their sum is at most their product when nonempty.
The additive one per scale costs O(log X), proving the improved
bound.

Growth removes o(n) primes and the class discard costs at most
1280n/K³. On a shortest path of length l, disjoint balls give
(⌊l/3⌋+1)(k+1)≤d. Both pools fit since 2h≤6d+2 and kh=O(d).
After reservation the most populous retained class has span
≥d(n/(4k)−1) while at least n/4 remain. The O(R) additional
trades preserve this condition. A path uses at most h changes
in total, so the trimmed interval works for either sign. Both
losses are bounded by committed mass since its endpoints lie
within the committed subset sum range. Appending unused primes
preserves these losses, with integer rounding harmless.

At the modified [descent](descent215.md) threshold the reserved
prime leaves at least K X^(2/3) others. Width ≫nX² after scaling
dominates both X² and X^(7/3). The exchange bound ≫n²/X diverges
and its order parameter remains below n/16 for large X. A failed
search costs O(H^(−1/3)), a rich move costs O(1/u), and each
nonempty move therefore costs O((q′)^(−1/3)). Backward squaring
makes the total O(P^(−1/3)), including a possible empty last move.
The same block size gives log v≥n log X and log q≤X^(1/6),
justifying the subpower radius. This substitution retains the
weaker error stated in Run 228.
