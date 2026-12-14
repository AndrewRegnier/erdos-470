# Two bounds without a deficiency cutoff in the linear-prime case

For any odd solution N=p m², p prime, p∤m, σ(N)=2N+2,

1. Every exact prime power q^j in m is below m^(8/11).
2. The number of such N with m≤X is at most X^(4/5+o(1)).

Neither statement assumes a bound on D=2m²−σ(m²) or the number of prime factors. In particular the reciprocals of these square roots m have finite sum. This counts square roots, not the distinct p in [the prime window](productwindow.md). The second result is asymptotic and does not exclude isolated solutions.

## The size of one power

Write m=u q^j, s=σ(u²), d=2u²−s, C=dq−2u². By the [2-adic condition](residualkernel.md), p≡15 modulo 16, so p≥31. We have u≥5 since otherwise I(m²)≤(3/2)(5/4) and I(N)≤(32/31)(3/2)(5/4)<2. The positive deficiency D satisfies

    (q−1)D=C q^(2j)+s.

C is odd. If negative, q^(2j)<s<2u² suffices. Otherwise the [linear elimination](productwindow.md) gives

    K=(C+u²s)/D=(q−1)u²−C(p+1)/2.

Indeed (p+1)D=2(m²−1). Thus K is a positive even integer. In particular

    q^(2j−1) < (1+u²s/C)/2 < u⁴

since s≤2u²−1. For j≥2 this gives q^j<u^(8/3). For j=1 the inequality 2D≤dq+u²(s−2) gives

    2d q² ≤ (2s+d)q + (s−2)u² + 2s < 4u²q + 2u⁴.

To check the strict inequality, expand the middle expression as (4u²−d)q+2u⁴+(2−d)u²−2d. For d≥2 this gives the strict bound as written. For d=1, C>0 implies q>2u², which absorbs the extra u². Hence q<(1+√2)u²<u^(8/3) for u≥5. Rearranging proves the first result.

## Counting all linear candidates

Work on M≤m<2M. Put d=1/5−η with any sufficiently small fixed η>0. We save M^d in the count up to M^o(1) and then let η decrease to zero. All factor sizes below are in powers of M. As p is determined by m, counting m suffices. By [one large power](productwindow.md) any exact power of size ≥M^d gives the saving already, using M in place of T in the divisor bound. Assume all powers are smaller.

For p≤M^.6 the product progression (1) there, now with PY⁴/M² replaced by M^(.6−2)Y⁴, gives the saving for any product of exact powers with exponent in [d,.4]. Such a product exists by greedy insertion since 2d<.4.

For p>M^.6, the curvature bound applies to any two powers because the cube of either base is o(p) uniformly, with a power margin. In particular if their product is M^t, for t≥4/15 the count is at most M^(1−3t/4+o(1)) on dyadic scales. Indeed with smaller base scale Q the factor Q^(2/3) from curvature is offset by Q^(−1/6) from the [uniform counting lemma](window10.md) on the remaining part, exactly as in productwindow.md. For Q<M^.05 one can omit the uniform lemma and use Q^(2/3) directly whenever t≥4/15.

For M^.6<p≤M^.9, the product progression suffices for products in [d,.3], meaning the logarithm to base M lies there. For p≥M use instead the rational approximation estimate in [primewindow.md](primewindow.md) with precision O(1/M), which gives the same interval. In either case the two largest powers either have product above M^.3 or product below M^d once this interval has been excluded. In the latter case the second largest is below M^(d/2), so appending further powers must reach the interval. The former case is handled by curvature.

Finally suppose M^.9<p<M. The product progression supplies the interval [d,4/15]. If the top pair exponent t exceeds 4/15, curvature suffices. Otherwise t<d. Write w=1/15. The third power is at least M^w by greedy insertion, and the top three have exponent ≥3w>d, so t>8/45. The product of all powers below M^w is at most M^(d−t) by inserting them after the pair. Hence there is at least one power ≥M^w of exponent at least two. Indeed if all powers ≥M^w were single primes, deleting them would leave v≤M^(d−t) with

    1/v² ≤ 2−I(v²) ≪ M^(−w),

impossible since 2(d−t)<2/45<w. Only a bounded number are deleted.

If fewer than three single primes ≥M^w occur, the total product of singles is at most M^d and the powerful-number estimate in window10.md suffices. Otherwise select three such singles, with product V at dyadic scale Y. Then M^(4/15)/2≤Y≤M^.3 by the excluded interval and t<d. Write a=d−t. As in productwindow.md, the least prime base q among powers ≥M^w satisfies q≤M^(2a+o(1)) by deleting those powers and using 1/v²≤2−I(v²). Since 2a<w its power lies in u=m/V and has exponent at least two. Counting its multiples gives at most (M/Y) M^(−w+2a+o(1)) choices of u. Apply rational approximation at precision O(M^(−.9)) per u. The resulting count is at most

    M^(1−w+2a+o(1)) (1/Y + Y/M^.45 + Y²/M^.9).

Here Y≤M^(1.5t)≤M^(.3−1.5a), so the middle term saves at least .15+1.5a before including the restriction on u. In total this saves at least .15+w−.5a>.2 because a<1/45. The other two terms save more than .2 directly. As before, subdivide by the dyadic size of the top pair to use a uniformly. This concludes the count.

Both arguments are ordinary proofs, without Lean verification. The [arithmetic controls](productwindow.py) include the power recurrence and parity test.
