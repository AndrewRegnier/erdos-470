# A logarithmic saving for all odd numbers of excess two

Let L=log X. For sufficiently large X the number of odd n≤X with σ(n)=2n+2 is

    O(√X / L^.04).

No assumptions on the exponents, number of primes, or size of the squarefree part are imposed. This improves the earlier [square-root estimate with a subpower loss](radicalmesh.md) for this equation. It does not settle whether any such n exists. The proof is a draft, without a formal check or priority claim.

## Information retained after choosing a divisor

Use H and the notation of [crossmesh](crossmesh.md). Write n=H p₁⋯p_k with p₁<…<p_k the primes of exponent one. Set D=log L. We can discard n≤X^.6 by the square-root estimate there applied at X^.6, and H≥√X by its large-H argument.

For a divisor V=H times j of the k primes, write t=n/V. Then

    2^(k−j) σ(V) divides 2Vt+2,

since all k−j remaining primes are odd. The gcd of the modulus with 2V divides two in any soluble case. Thus the number of completions for this V, if k−j≥b for a nonnegative integer b, is at most

    1 + 2X/(V² 2^b).                                             (1)

The same bound holds when we only know a lower bound b on the number omitted, with no need to guess that number. This extra power of two matters even when H=1.

Bin H in [B,2B) dyadically. Put W=√(XB) L^(−c), with c=2.02 for B>L^500 and c=.042 otherwise. Use the binary traversal of crossmesh starting with H, stopping just as V would first reach W. This is legitimate if H<W≤n. The first inequality follows from H<√X. For the second, if n<W then n< X^.75 and the square-root estimate at X^.75 suffices for that whole case. Denote the last value below W by V and the crossing prime by p. The successor-to-V ratio is at most p and at most 2Hk, since the prefix consisting of H and all smaller linear primes has only linear primes remaining, and the reciprocal estimate applies to it. In particular

    W / min(p,4Bk) ≤ V < W.                                    (2)

The binary predecessor V contains all powers of n on bases below p. When summing (1), the 1 can be charged once for each V, even if different completions can have different k. To keep this term small, we will count by H bins and sum over V geometrically.

## Large H

Suppose B>L^500. Count O(Y/√B) possible V in each dyadic interval [Y,2Y). Sum the 1 in (1) over V<W once per B, giving O(√X L^(−2.02)) per B. For the second term use b=0 and split according to the crossing prime. For each V choose one witnessing prime p from one completion. Apply (1) with b=0 once to all completions for V, so the first term is never multiplied by the number of possible p scales.

* For p≤L^200, sum geometrically over Y≥W/(2 L^200) by (2). This costs O(√X L^(2.02+200)/B) per B.
* For p>L^200 use the following quantitative version of the second prefix estimate in crossmesh on a dyadic p scale P. The number of possible V in [Y,2Y) is at most

      O(L^8 P^(−.10) Y/√B).

  Indeed the proof there removes either a single full power, or a subproduct A≤P^.60. Binning its size and its repeated part costs O(L²). Guessing a single exponent costs O(L), and the derivative bound costs O(1) choices for the base. The spacing branch uses O(L³) possible rational values since the denominator bound is O(√P L) and the interval length is O(L/P). Each ratio uniquely determines its denominator because gcd(n,σ(n))=1. In the overshoot branch the loss P^.10 for guessing the base has already been deducted in the exponent .15 of crossmesh. The reduction from .15 to .10 leaves slack. These bounds apply with P≥L^200/2.

  Summing the second term on the V scales with V≥W/(4Bk) and k≤2L costs O(√X L^(8+2.02+1) P^(−.10)) per B,P. Even O(L²) scale pairs are harmless. Sum the first term once per B using the ordinary baseline.

## Small H

Here B≤L^500 and we use W as originally defined. Since n≤(2kH)^(2^k) by adjoining the linear primes one at a time, n>X^.6 forces

    k≥1.44D

eventually. Indeed if k<1.44D the log of this upper bound is O(L^(1.44 log 2) D)=o(L).

Group k into intervals [K,2K) starting at K=1.44D and doubling. For each B,K, inequality (2) gives V≥W/(8BK). Summing the first term of (1) over V<W costs O(√X L^(−.042)) per B,K.

Put z=1.44. For each V, j=ω(V/H) is known. Take b=max(0,⌈K⌉−j), so 2^(−b)≤z^(j−K). For T≤X,

    ∑_{m≤T} z^ω(m) ≤ T ∏_{p≤T prime}(1+(z−1)/p) ≪ T L^(z−1).

Indeed expand over squarefree divisors with weights (z−1)^ω(d), then use the prime harmonic sum. Apply this to m=V/H for each powerful H in [B,2B). Thus the sum of 2^(−b) on Y≤V<2Y is at most a constant times (Y/√B) L^(z−1) z^(−K). Summing the second term of (1) geometrically down to Y≥W/(16BK) gives

    ≪ √X L^.042 K L^(z−1) z^(−K).

Here K z^(−K) is decreasing throughout the range for large X. At K=1.44D we have 1.44 log 1.44−.44 > .085, so this term is O(√X D L^(−.043)). There are O(D) choices each of B and K. This proves the claimed .04 saving.

[Finite controls](crossmesh.py) · [Output](crossmesh.log). The examples use primitive abundant integers with their actual excesses, without assuming that a solution of excess two exists. They check factor selection and divisibility. The exponent calculations are separate from these examples.
