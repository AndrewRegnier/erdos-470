# An exact-product bound for prime squarefree parts of excess two

Suppose N=p^h m² is odd, p prime, h odd, p∤m, and σ(N)=2N+2. Write D=2m²−σ(m²). For fixed 0<ε<1/3 the distinct possible p in [P,2P) with D≤p^(5/3−ε) number at most

    P^(1−3ε/10+o(1)).

In particular these p have convergent reciprocal sum. This strengthens [the 10/7 estimate](window10.md). There is no bound on the number of primes of m or their exponents. This does not prove nonexistence.

## Reduction and scales

As in [the original window](primewindow.md), I(n)=σ(n)/n, 0<2−I(m²)<2/p, gcd(m,σ(m²))=1, and m²≤((p+1)D+2)/2. Since σ(m²)≡2(1−p) modulo p^h by multiplying the equation by 1−p, and 0<σ(m²)+2(p−1)≪P^(8/3−ε), we have h=1 eventually. Now

    (p+1)σ(m²)=2pm²+2,    (p+1)D=2(m²−1).

Thus m determines p. Values m<P^.85 cost at most P^.85, sufficient. In the remaining dyadic intervals M≤m<2M put

    T=(M²/P)^(3/5),    M²=P T^(5/3).

Here M≪P^(4/3−ε/2), so P≥T^(1+c) for some c=c(ε)>0. Both M and P are polynomially bounded in T and M≥T^(4/3). We show there are at most M T^(−1/3+o(1)) possibilities. This equals M^(3/5) P^(1/5+o(1)), giving the assertion after summing scales.

Below all sizes of factors are expressed as powers of T. Dyadic choices of a bounded number of sizes, and choices of a bounded number of exponents, cost T^o(1). Endpoints of dyadic ranges incur only constant factors. Products of exact powers always include the full exponent of each selected prime in m.

## Three ways to save a factor T^(1/3)

**One large power.** Suppose q^j exactly divides m, q^j≥T^(1/3). Fix u=m/q^j and j. Put s=σ(u²), d=2u²−s. We have u≥3 since I(q^(2j))≤3/2. Modulo D we have u²q^(2j)≡1 and s(1+…+q^(2j))≡2. Multiply the latter by u²(q−1) and rearrange to get

    d q ≡ −u²(s−2) mod D,
    D | u²[u²(s−2)]^(2j)−d^(2j).

The last integer is positive since 0<d<2u² and s≥u². For j≤√log log T its log is O(j log T), so the standard divisor bound gives T^o(1) choices of D. Each gives at most 2j roots of the degree-2j equation D=2u²q^(2j)−s(1+…+q^(2j)). For larger j there are only T^o(1) bases outright. There are O(M/T^(1/3)) choices for u.

**An intermediate product.** Write m=uV with V a product of exact powers, V in [Y,2Y). The crucial constraint is

    p V² ≡ −1/u² mod σ(u²).

Indeed σ(u²) is odd and coprime to u and divides 2pm²+2. Since σ(u²)≥u², fixing u leaves O(1+PY⁴/M²) integers pV², each with at most one decomposition as a prime times a square. Thus the count on this scale is

    ≪ M (1/Y + Y³/T^(5/3)).                                  (1)

This suffices for any V between T^(1/3) and T^(4/9). The same count with the same relative saving applies if only a restricted fraction of u are admissible, multiplying (1) by that fraction.

**Two large powers.** Suppose the product of the two largest exact powers exceeds T^(4/9), with both below T^(1/3). Let their prime bases have dyadic scales Q≤R and write u for the remaining factor. If the product scale is H, then H≥QR and H≫T^(4/9) up to dyadic constants. Here use dyadic intervals for the two powers separately as well as for their bases, avoiding any exponent-dependent scale error.

The [curvature argument](primewindow.md) gives O(1+Q^(2/3)) base pairs per u. It applies because R³/P and RQ²/P both tend to zero with a power saving, exactly the conditions used for the vertical tolerance and triangle area. When Q≤T^.1 this alone suffices since 4/9−.1·2/3>1/3. Otherwise 0<2−I(u²)≪1/Q by deleting the two powers. Apply the [uniform counting lemma](window10.md) at parameter Q to the remaining u, with size bound O(M/H) polynomial in Q. Its coprimality follows by full-power deletion. This gives

    ≪ T^o(1) (M/H) Q^(−1/6) Q^(2/3) ≤ T^o(1) M/H^(3/4),

as required.

## The remaining three-prime case

Suppose none of the three preceding cases occurs. Let T^t be the product of the two largest exact powers. There are at least three since M≥T^(4/3). Necessarily t<1/3. Write w=1/9. The third largest power is at least T^w, since otherwise appending the smaller powers in order to the pair would reach the intermediate interval. The largest three therefore have product at least T^(1/3), hence above T^(4/9), but at most T^(3t/2). In particular

    a=1/3−t satisfies 0<a<1/27.

Let v be the product of all powers below T^w. Then v≤T^a by the same greedy insertion starting from the pair. A single is a prime occurring once in m. Unless there are at least three singles ≥T^w, the product of all singles is at most T^t v≤T^(1/3). Then m is divisible by a powerful integer ≥M/T^(1/3), saving at least T^(1/2) in the count by the powerful-number tail estimate in window10.md.

Take V to consist of three singles ≥T^w. Write V=T^z. Then 4/9<z≤3t/2. Estimate (1) loses at most a factor

    T^(3z−4/3) ≤ T^(1/6−(9/2)a)

relative to our target. We recover this from constraints on u=m/V.

### Why at least one or two powers must have small bases

The least base q outside v satisfies q≤T^(2a+o(1)). Indeed 2−I(v²)≥1/v² while removing the O(1) powers outside v from m changes the index by O(1/q), and 2−I(m²)≪1/P. There are O(1) removed powers since each is ≥T^w. Because 2a<w, the exact power q^j≥T^w has j≥2 and belongs to u. The number of these u up to O(M/Y) is

    ≪ (M/Y) T^(−w+2a+o(1))

by summing over q and j and counting multiples. For a≥1/45 this suffices since w−2a≥1/6−(9/2)a.

For a<1/45 saturate this one power. Oddness gives the crucial separation

    |2−I(v²)q/(q−1)| ≥ 1/(v²(q−1)) ≥ T^(−4a−o(1)),

since the numerator 2v²(q−1)−σ(v²)q is odd. The error in replacing the actual local index by q/(q−1) is O(q^(−2j))=O(T^(−2w)). Both this and 1/P are negligible. Thus the next smallest base r outside v and distinct from q must satisfy r≤T^(4a+o(1)), by the same removal estimate. Since 4/45<w, its power is also in u and at least T^w. Counting multiples of both powers gives a saving T^(2w−6a−o(1)) in u. This suffices since 2w−6a≥1/6−(9/2)a throughout this range.

To make the count uniform, subdivide by the dyadic size of the largest pair and which side of 1/45 contains a. Within a bin, using the largest permitted a for base counts and the smallest for the loss changes all exponents by O(1/log T). This completes the proof.

The proof uses ordinary analytic estimates and the earlier counting lemmas. It has no Lean verification.

[Arithmetic replay](productwindow.py) checks the affine inequalities at their endpoints, tests the linear elimination at common divisors of D and m²−1, and compares brute modular survivors against recovery by the product progression. [Output](productwindow.log). These are local controls, not solutions of the excess equation.
