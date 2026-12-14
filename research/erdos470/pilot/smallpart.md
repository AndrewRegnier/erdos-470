# Allowing a variable small-prime part

Let B tend to infinity and fix ε>0. In each assertion w is the
entire part supported on primes below B, and the remaining factor
is >1. The integer is odd. Write I(w)=σ(w)/w, D(w)=2w−σ(w),
and G(w) for the largest consecutive difference in the subset sums
of distinct proper divisors of w, with G(1)=0. Assume

    G(w)<D(w),    τ=2/I(w),    Y=B^τ ≥ B (log B)³.

The [finite criterion](gapcut.md) below makes the first test automatic
when D(w)≥w/3000. In particular w can vary with B, with unrestricted
exponents at its primes subject to the hypotheses.

1. For a primitive odd weird N (all proper divisors deficient), write
   e=σ(N)−2N. If log N≤(3−ε)Y then e=O(B). If log N≤(4−ε)Y
   then e=O(B) or e/N≤exp(−(2−o(1))Y).
2. For a deficient U with 0<D(U)≤U^(1/4) and log U≤(4−ε)Y,
   the number of missing sums among all divisors is O(B U^(3/4)).
3. If U p^h q^a is primitive odd weird with p<q fresh primes,
   w the small part of U and log U≤(4−ε)Y, then
   U p^h q^a ≤ 10⁶ U^(26/3). Here no separate bound on D(U) is needed.

Examples include w=3, 9, 15, 21, 45, 105, 315, 1155 and 9018009.
The first two assertions control actual excess and missing sums,
respectively. The third excludes only the indicated size imbalance.
No effective starting B is claimed. For w=1 the stronger constants
in [separated](separated.md) and [holegrid](holegrid.md) apply.

## Getting a starting interval uniformly in w

Write n=wh for N or U. In both cases I(h)≥τ−O(B^(−3/4))
by h≥B. Let C be the part of h supported on [B,B³]. Primes
above B³ contribute O(1/(B log B)) in log index since log n≤4B².
Thus I(C)≥τ−O(B^(−3/4)). Comparison to the smallest primes ≥B
gives log rad C≥(1−o(1))Y. Indeed the product of p/(p−1) on
[B,(1−η)Y] is τ+log(1−η)/log B+o(1/log B) for fixed η in (0,1),
by the prime number theorem with classical remainder. These estimates
are uniform for the indicated Y.

There are ≫B/log B prime factors of C in [B,8B]. Otherwise the
comparison above 8B using primes through 5Y gives at most
τ+(log 5−τ log 8)/log B+o(1/log B), with strictly negative
coefficient. More explicitly, each factor at most 8B contributes
O(1/B) in log index. The primes of C in [B log B,B (log B)²]
contribute at least (log log B−O(1))/log B in log index. The
whole available product through 5Y has log index log τ+O(1/log B),
and primes above 5Y contribute O(1/log B) by the size budget.
The indicated band is inside this range and has available log index
(log log B+o(1))/log B. It thus supplies ≫B log log B distinct primes.

Use the [linear radius construction](linearrough.md) on the primes
through 8B. The auxiliary band just obtained replaces the fixed
power interval there. Its primes fit the initial length ≫B²/log B,
and their sum exceeds (8B)² eventually. The remaining replacement
and scale arguments there are unchanged. Thus the proper C digits
of total T=σ(C)−C cover [R,T−R] with R=O(B). In particular their
gap is at most R+1. Here T/C≫log log B/log B by hypothesis.

## Attaching all small prime powers

Insert copies of these digits scaled by every divisor z of w in
increasing order. For z>1, a previous scale z/l with l|z prime
already contributes Tz/l, so the width after radius loss exceeds
(R+1)z since l<B. This gives a central interval of radius R and total
σ(w)T. The remaining proper divisors of wC are C times the proper
divisors of w. To insert them it suffices that

    σ(w)T−2R+1 ≥ C G(w).

The left side divided by C is at least D(w)−O(w B^(−3/4)).
Here the strict gap assumption gives enough uniform slack even for
growing w. In fact for every k|w, k>1, the weight w/k minus all
smaller weights, divided by w, differs below D(w)/w by

    2 − Σ_{j|w, j≤k} 1/j − 1/k.

These differences are positive by the [sorted gap formula](../six_distinct.md).
For k≤log B/log log B their denominators divide lcm(1,…,⌊k⌋)
which is B^o(1) by the prime number theorem. For larger k use
D(w)/w=2(τ−1)/τ≥3 log log B/log B and bound the weight by 1/k.
This proves the required slack. The case w=1 needs no insertion.

## After the first failure

Apply the fresh-prime interval lift from linearrough, starting at wC.
At a prefix m of full powers the proper sum is (1−o(1))m or larger,
so the first failed prime r satisfies r≫m/B. If no lift fails the
proper interval forces e<R in the weird case and gives at most
4R+D(U) holes in the deficient case.

Otherwise log m≥(1−o(1))Y and there are at most two remaining
prime factors with multiplicity, at most one under the smaller
budget. The deficiency D of m is O(B) by saturation, including
the O(m^(1/4)(n/m)^(−3/4)) term in the deficient case as in holegrid.
Odd D would force m square, hence log m≥(2−o(1))Y from the radical
of C. Including r contradicts the larger budget. Thus D is even.

For N the final one-prime, square and two-prime arguments of
[separated](separated.md) now apply directly. Their only extra size
requirement, for N=mrt with r<t, is Bt=o(mr), since
log(Bt/(mr))≤(4−ε)Y−4 log m+O(log B). The exceptional bound
e=O(Bt) gives the stated relative estimate. For U the final layer
calculation of holegrid applies with D≥2, proving assertion 2.
Finally [fourdigits](fourdigits.md) forces D(U)<2U^(1/18) and
more than U^(7/9)/150 holes if assertion 3 fails. The starting
estimate log U≥(1−o(1))Y then makes this impossible.

[Controls](smallpart.py) · [Output](smallpart.log). These check
49,790 deficient odd bases through 100000 and reconstruct actual
intervals in 204 coprime tests. They do not verify the analytic
inputs or the full proof. No Lean verification or independent
mathematical review.
