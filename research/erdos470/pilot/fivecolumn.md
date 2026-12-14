# Five columns and a larger deficiency window at excess two

Suppose N=p^h m² is odd, p prime, h positive odd, p∤m and σ(N)=2N+2.
Write D=2m²−σ(m²). For fixed 0<ε<1/3, the number of distinct p in
[P,2P) admitting any such solution with D≤p^(481/281−ε) is at most

    P^(1−281ε/962+o(1)).

Hence the reciprocal sum of these primes converges by dyadic summation.
This improves 22/13 in [primegap22](primegap22.md) to 481/281. It does
not require a dominant prime power, a rank limit or a roughness assumption.
It still imposes a size restriction via D and does not exclude individual
solutions. Ordinary proof for review.

## Reduction and notation

The opening identities of [primewindow](primewindow.md) give D>0,
0<2−I(m²)<2/p with I(n)=σ(n)/n, gcd(m,σ(m²))=1 and
m²≤((p+1)D+2)/2. In particular m≪P^(381/281−ε/2).
Multiplication by 1−p shows p^h divides σ(m²)+2(p−1), positive and
less than P³ eventually. Thus h=1 and (p+1)D=2(m²−1) determines p.
Discard m<P^.9, costing O(P^.9). On M≤m<2M put

    w=.27,  b=1+w,  c=2+3w=2.81,  T=(M²/P)^(1/(c+2)).

Then P≥T^c, M≥T^(c+1), and M,P are polynomially bounded in T.
We prove the count M T^(−1+o(1)) on each scale. This is
M^(281/481) P^(100/481) T^o(1), giving the result. We allow T^o(1)
factors for dyadic ranges and exponent choices of boundedly many factors.
Sizes x=log_T q may use dyadic endpoints with O(1/log T) errors.

A power is a full exact prime power of m. As in primegap22, one
power ≥T suffices by the elimination lemma of [productwindow](productwindow.md).
For a product V of powers of size T^z, fix u=m/V. The congruence
pV²≡−1/u² modulo σ(u²) and uniqueness of the prime-times-square
decomposition give at most O(1+P V²/u²) choices at a fixed scale.
The count relative to M is thus bounded up to T^o(1) by

    T^(−z)+T^(3z−(c+2)).                                      (1)

This suffices for 1≤z≤b. For z>b a saving of 3(z−b) in the
T-exponent of the count of u suffices.

Assume these easy cases absent. Multiply primes occurring once in m
(singles), largest first, up to the first product V reaching T.
If their total product is below T then m has a powerful divisor
≥M/T and the powerful-number tail gives O(M/√(M/T)), sufficient.
With k singles before crossing, their product T^(1−a) satisfies

    b<z≤(1+1/k)(1−a),   k=1,2,3,   a>0.

Indeed 5/4<b. Each of the selected singles exceeds T^(w+a).

## Two singles

Let V=qr, q<r, with q and r on scales Q=T^x and R=T^y, x≤y<1,
z=x+y up to dyadic errors. We repeatedly use the uniform lemma
of [window10](window10.md). Deleting a bounded number of full powers
with bases ≥S leaves a deficient square with index within O(1/S)
of 2 if S≤P. The inherited coprimality and polynomial size bound
then save S^(1/6−o(1)) in counting the remaining roots.

If y≥6/7 delete just r. This saves y/6 in counting m/r, and fixing
m/r leaves O(1) choices by the derivative bound since R²≪P.
The total saving 7y/6 suffices. Otherwise deleting both saves x/6
in the count of u. The curvature lemma of primewindow applies since
3y≤18/7<c. It gives O(Q^(2/3)) choices per u, sufficient when
z≥1+x/2. Also (1) suffices when z≤b+x/18. The remaining region obeys

    b+x/18<z<1+x/2,   x>243/400,   y<557/800.

Here use the following sharper bound per u:

    T^o(1) R^(1/5) Q^(2/5).                                  (2)

The resulting saving is z−y/5−2x/5+x/6 = 4z/5−x/30 > 1,
by the lower bound on z.

### Proof of (2)

Put f(t)=log(1+1/t+1/t²). In the strip
f(r)+f(q)=log(2/I(u²))+O(1/P), q is within O(Q²/P) of the graph
q=Y(r) defined by exact equality. As in primewindow we take the
interval where Q/2≤Y≤3Q inside [R,2R]. There is at most one integer
ordinate per integer abscissa. For 1≤j≤4,

    |Y^(j)| ≍ Q²/R^(j+1),     sign Y^(j) = (−1)^j.

Indeed f^(j)(t)∼(−1)^j j! t^(−j−1) by the expansion at infinity.
In the j-th derivative of f(Y), a term with l≥2 factors of derivatives
of Y has sign (−1)^(l+j), so cancellation must be checked. To see
the leading constants, at a point r write λ=Y(r)/r and use scaled
coordinates r(1+t), Y(r)(1+λ v). Subtract the equation at t=0
and multiply by r. The equation becomes

    1/(1+t)−1 − v/(1+λ v) + o(1) = 0.

The error tends to zero with derivatives through order four on a fixed
small neighborhood of zero uniformly for bounded λ, by expanding f;
the ordinate remainder after subtraction is O(rλ/Y²)=O(1/Y).
The limiting local solution is v=−t/(1+(1+λ)t). Its derivatives at
zero alternate and have magnitudes j!(1+λ)^(j−1), bounded away from
zero. Implicit differentiation gives the stated estimates.

Normalize r by R and the ordinate after a constant translation by
Q²/R. On intervals of normalized length

    δ=c₀ (R² Q⁴)^(−1/10)

the normalized ordinate, translated to zero at the left endpoint,
has bounded derivatives through order four, with perturbation O(R/P)
which is o(δ⁴) since 1.8y+1.6x<c. Use the five columns

    1, r, q, r², rq.

Their determinant on five integer points equals the normalized
determinant times R² Q⁴ by triangular column operations. The normalized
determinant is O(δ^10). Indeed Taylor expansion to degree three gives
four rank-one terms of orders 0,1,2,3 plus an O(δ⁴) remainder.
Multilinearity requires distinct Taylor degrees among non-remainder
columns. For sufficiently small absolute c₀ the integer determinant
vanishes. Thus all points in one interval satisfy

    (A+B r) q + C + D₁ r + E₁ r² = 0

with nonzero coefficient vector of polynomial height in T, by minors
of a maximal independent set of rows. If B≠0 and
K=C B²−D₁ A B+E₁ A²≠0, the nonzero A+B r divides K, giving T^o(1)
points by the divisor bound. If K=0 and B≠0, the relation gives a
line apart from one vertical fiber. If B=0 it gives a polynomial of
degree at most two or at most two vertical fibers.

No four points can lie on a quadratic graph. Their third divided
difference for Y has magnitude ≫Q²/R⁴ by the derivative estimate
and the mean value theorem, while perturbing at distinct integer
abscissas costs O(Q²/P)=o(Q²/R⁴) since 4y≤2.785+o(1)<c.
Thus each interval gives T^o(1) choices, proving (2) by summation.

## Three or four singles

Let g=w+a. As in primegap22, the product v of powers below T^w
is below T^a, since appending them to the first k singles cannot
cross T without entering the excluded interval. Every remaining
power is at least T^g by appending it alone, since a≤1−2b/3<w.
List bases outside v increasingly as q₁,q₂,… . As in that proof,

    q_i≤T^(2^i a+o(1)) for i≤n,

where n=3 if a≤.038, n=2 if .038<a≤.085 and n=1 otherwise.
Indeed 2^n a<g with uniform slack. Saturating the preceding i−1
powers gives an index with odd numerator, hence distance from 2
at least 1/(v²∏_{j<i}(q_j−1)). The saturation cost is O(T^(−2g))
and the remaining bounded number of powers cost O(1/q_i) in index.
Induction gives the bound. Each of these n powers is therefore
repeated and belongs to u.

Here we improve the count by solving for the last repeated base.
The first n−1 powers cost at most T^((2^n−2)a+o(1)) choices.
Fix these, the exponent j≥2 of q_n and its dyadic base and power
scales T^t and T^l. Then l≥max(g,2t) up to dyadic errors.
After deleting all n powers from u, there are at most
O((M/V) T^(−(n−1)g−l)) remaining integers on these scales.
Reinsert the first n−1 fixed powers. Since V consists of singles
above T^g, I(u²) is determined within O(T^(−g)) of 2. The derivative
of 1+1/q+…+1/q^(2j) has magnitude at least 1/q², leaving
O(1+T^(2t−g)) choices for q_n. Thus l−max(0,2t−g)≥g is saved
at this last power. The total saving relative to M/V is

    ng−(2^n−2)a ≥ 3(z−b).

For n=3,2,1 the left sides are 3w−3a, 2w, w+a respectively.
Each dominates .69−4.5a on its stated interval, and that expression
bounds the required saving since z≤3(1−a)/2. This proves the count.

## Replay

fivecolumn.py checks the affine endpoints, 385 exact determinant
rescalings and 11,936 linear-denominator divisibility instances.
The prior primegap22.py replay also passed, including 9,145 saturation
controls. These are arithmetic checks, not verification of the analytic
lemmas. No claim of Lean verification.
