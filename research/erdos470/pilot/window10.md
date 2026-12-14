# Excess two with prime squarefree part up to deficiency exponent 10/7

Let N=p^h m² be odd with p prime, h odd, p∤m, and σ(N)=2N+2. Put D=2m²−σ(m²). For fixed 0<ε<1/7, the distinct possible p in [P,2P) with D≤p^(10/7−ε) number at most

    P^(1−ε/2+o(1)).

Thus their reciprocals sum to a finite value over all scales. This improves [the earlier exponent 7/5](primewindow.md). There is no rank bound. It does not exclude particular primes or cover arbitrarily large deficiency.

## Counting tools

Write I(n)=σ(n)/n. We count m≤X with gcd(m,σ(m²))=1 and 0<2−I(m²)≪1/P. Throughout X≤P^C for a fixed constant C. The following savings are relative to X. Dyadic scales and exponent choices for a bounded number of powers cost P^o(1). For m=uV with V a product of exact powers, the index of V² is determined to O(1/P) by u. We use three estimates proved in [primewindow.md](primewindow.md).

* At a single exact power q^a with q in [Q,2Q), fixing u leaves O(1+Q²/P) bases by differentiation.
* For V in [Y,2Y), fixing u leaves at most P^o(1)(1+Y²/√P+Y³/P) choices by rational approximation. The fractions I(V²) are reduced.
* At two exact powers with bases in [Q,2Q), [R,2R), Q≤R≤P^(3/14), fixing u leaves O(1+Q^(2/3)) pairs by curvature. The earlier proof stated R≤P^(1/5), but uses only R³=o(P) and RQ²=o(P) in the strip and area bounds. Both hold here.

All estimates tolerate fixed constants in the precision by the same proofs. Divisors u inherit coprimality whenever V consists of full powers.

### A uniform saving for the remaining factor

For any fixed C the count under these hypotheses is at most X P^(−1/6+o(1)). Indeed any prime base in [P^(1/6),P^(5/6)] gives this by the first estimate and at most X/Q choices for u. Otherwise remove the primes above P^(5/6) with their full powers. There are O_C(1) such primes, so the remainder is deficient to within O(1/T), T=P^(5/6). For each fixed removed factor n the remainder is bounded by X/n and every base is below T^(1/5).

Use the original three cases at precision 1/T. An exact power ≥T^(1/5) has O(1) base choices once the rest and the exponent are fixed. A product of exact powers in [T^(1/5),T^(3/10)] gives the same saving T^(1/5) by the second estimate. Otherwise the two largest powers have product >T^(3/10). Indeed the remainder is ≫√T by integrality. If the second power is below T^(1/10), greedily append powers to the largest until reaching T^(1/5). Otherwise the two already reach that threshold. In the pair case the third estimate costs at most a constant times the cube root of the product, again saving T^(1/5). Sum over n using ∑_{n≤X}1/n≪log(2X). This proves the uniform saving.

## Using the equation at very large bases

By the identities in primewindow.md we can take X=C₀ P^(17/14−ε/2), with a sufficiently large constant C₀. The coprimality and near-perfection conditions hold and each m supplies at most three p. In fact h=1 for large P. Multiplying the equation by 1−p gives σ(m²)≡2(1−p) modulo p^h, impossible for h≥3 since 0<σ(m²)+2(p−1)≤2X²+4P<P³.

Set d=3/14. Bases in [P^d,P^(1−d)] already give a saving P^d by differentiation. A base q>P^(1−d) has exponent one in m. Write m=uq and s=σ(u²). We have u≥3 for large P by near-perfection. The polynomials

    F(x)=2u²x²−s(x²+x+1),    G(x)=2(u²x²−1)

satisfy F(q)=D>0 and G(q)=(p+1)D. Their integer resultant is nonzero since s≥u² and s(1±1/u+1/u²)>2. It has size P^O(1) by the fixed degrees and coefficient bounds. By the resultant identity D divides this integer, leaving P^o(1) choices of D and at most two q per D. There are at most X/P^(1−d) choices of u.

## The intermediate product and the three-prime obstruction

All bases are now below P^d. An exact power ≥P^d or any product of exact powers in [P^d,P^(1/2−d)] gives the desired saving P^d by the first or second estimate. Suppose neither exists. Write w=1/2−2d=1/14. Call primes occurring once in m singles. The product of all other full powers is powerful. If it reaches P^(2d), the saving follows immediately since the number of multiples up to X of powerful integers ≥Z is O(X/√Z). Indeed powerful integers are of the form a²b³ and there are O(√Y) up to Y by summing over b. Sum reciprocals dyadically.

Discard m≤P^.90 at negligible cost. The singles below P^w have product below P^d by greedy insertion, since a jump of size at most P^w cannot skip the intermediate interval. Hence the singles ≥P^w have product exceeding P^(.90−3d). There are at least two. Let the largest two have product P^t.

If t>1/2−d, let Q≤R denote their dyadic base scales. The remaining u is deficient to within O(1/Q) by removing just these primes. Since Q≥P^w/2, the uniform saving applies at parameter Q with a fixed polynomial size bound. Thus the count on these scales is

    ≪ P^o(1) X/(QR) · Q^(−1/6) · Q^(2/3)
    ≤ P^o(1) X/(QR)^(3/4).

This suffices because (1/2−d)·3/4=d.

Otherwise t<d. There must be a third single ≥P^w since .90−3d>d. Take V the product of the three largest singles, V=P^z. Then z≤3t/2 and z>1/2−d. To see the latter, if t+w<d then t<d−w=2w, impossible. Thus z≥d and the intermediate interval was excluded. Consequently t>4/21 and d−t<1/42.

Remove all singles ≥P^w from m, leaving U. Only O(1) primes were removed, so 0<2−I(U²)≪P^(−w), implying U≫P^(w/2) by integrality. Since w/2>1/42, appending exact powers from U to the largest pair would reach the intermediate interval if all those powers were below P^w. Thus U contains an exact power ≥P^w, necessarily of exponent at least two.

It follows that u=m/V is a multiple of a powerful integer ≥P^w. On V in [Y,2Y) there are O((X/Y)P^(−w/2)) such u. Apply the second estimate per u. Since P^(1/2−d)/2≤Y≤P^(3d/2), the resulting bound is

    P^o(1) X P^(−w/2) (1/Y + Y/√P + Y²/P) ≤ X P^(−d+o(1)),

using 1/2−3d/2+w/2=d. This proves the claimed count. The dyadic reciprocal bound is summable for each fixed ε. The argument is ordinary mathematics, without Lean verification.

[Exact arithmetic checks](window10.py) verify the exponents, sample the pair and triple split on a rational grid, and test the resultant identity through small parameters. [Output](window10.log). They check the numerical steps only.
