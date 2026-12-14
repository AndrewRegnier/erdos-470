# A near-perfect square inside the three-prime case

Let N=p^h m² be odd, p prime, p∤m, h positive odd, σ(N)=2N+2.
For 0<ε<1/3 the number of distinct p in [P,2P) with a solution
satisfying D=2m²−σ(m²)≤p^(515/289−ε) is at most

    P^(1−289ε/1030+o(1)).

Their reciprocal sum converges. This raises 23/13 in
[shiftedpair](shiftedpair.md) to 515/289. The main change is to
use a second square-root congruence inside a small divisor when
three large singles are present. The argument allows arbitrary
rank and does not exclude individual solutions. Ordinary proof
for review.

## A uniform version of the square count

For Y≤v²<2Y odd, gcd(v,σ(v²))=1 and 1≤d≤Y^(1/4), the count
for each prescribed d=2v²−σ(v²) is ≤Y^(3/14+o(1)), uniformly.
Here are the details to extend [squaremesh](squaremesh.md).

For a unitary divisor U of v², write v²=U r². Then
2U r²≡d modulo σ(U). Both the coefficient and r are units,
since σ(U) is odd and divides σ(v²). Thus at most Y^o(1) classes
are possible by the prime-power square-root bound. On scale H
for U the count is at most

    Y^o(1) H^(1/2) (1+√Y/H^(3/2)).

This works for U between Y^(2/7) and Y^(3/7), and through Y^(4/7)
when every exponent in U is at least four (replace H^(1/2)
by H^(1/4+o(1)) via the powerful-number bound on √U).
If a full power exceeds Y^(4/7), prescribe its square complement
and exponent, then solve a nonzero polynomial in its base, as
the linear coefficient from the divisor sum is nonzero. Hence
assume each full power of exponent ≥4 is below Y^(2/7).

At a full square q², q²+q+1 divides 2(v/q)²−dq by multiplying
the equation modulo that divisor by q. The expression is odd,
so q²≤4Y/q²+Y^(1/4)q, giving q≪Y^(1/4). For each prime q|v
with smaller-base prefix W of v², deficiency gives
1/W≤2−I(W)≪d/Y+(log Y)/q by saturation, I(n)=σ(n)/n.
For full squares this implies q≪W log Y. Two full squares above
Y^(3/7) are therefore impossible as the smaller would have
W≤2Y^(1/7). Remove the possible unique one. The product left
is ≫√Y. Visit its unitary divisors in binary order, smallest
base the lowest bit. At first crossing of Y^(2/7) the product
changes from RW' to Rq^j by turning off all retained smaller
bases W'. For j=2 the removed square cannot have smaller base,
so W'=W and q≤Y^(1/7) by exclusion of the middle range. Thus
Rq²≪Y^(3/7) log Y, sufficient. For j≥4 if Rq^j exceeds Y^(3/7)
then each such divisor has Y^o(1) completions and the possible
R,q cost Y^(1/7) and Y^(1/14), respectively. This proves the
uniform assertion. The coprimality is essential to this version
of the root count.

## Scales and the pair estimate

Use the reduction of shiftedpair with

    w₀=21/113,    w₀<w<.19,    b=1+w,    c=2+3w,
    T=(M²/P)^(1/(c+2)),    M≤m<2M.

Take w sufficiently close to w₀ that 1+2/c>515/289−ε.
As there, m²≪P^(1+515/289−ε)<P³/3 eventually, h=1, m
determines p, and we discard m<P^.9. We have P≥T^c,
M≥T^(1+c). It suffices to save one power of T relative to M
up to T^o(1). Indeed M/T=M^(c/(c+2))P^(1/(c+2)), so taking
the limsup of the exponent then w down to w₀ gives the claim.
All scale exponents below use base T with O(1/log T) dyadic errors.

Use the same exclusions of any exact power ≥T and any product
of exact powers in [T,T^b]. For a product V=T^z above T^b,
saving 3(z−b) in the exponent when counting u=m/V suffices
by (1) of shiftedpair. Multiply the singles (primes occurring
once in m) in descending order to first reach T, using the
powerful-number bound there if impossible. For k singles before
crossing, their product T^(1−a) and crossing product V satisfy

    a>0,   b<z≤(1+1/k)(1−a),   k≤5,   g=w+a.

Each selected single exceeds T^g. Put v equal to the product of
all exact powers below T^w. For k≥2 we have v<T^a by appending
these powers to the first k singles. Otherwise the first crossing
would give a product in the excluded interval.

For k=1 use shiftedpair when the larger scale y≥6/7. Otherwise
let x≤y be the pair scales. We allow a loss of max(0,(3y−c)/2)
in the exponent in its estimate (2). Indeed, writing Q=T^x,
R=T^y, e=R/P, the determinant proof needs e=o(δ²), which holds
for δ a small constant times min(Q^(−1/3),(Q⁴e)^(−1/3))
since 5(c−y)>8x. The graph and curvature estimates are unchanged.
In the line case, three points spaced consecutively by at least
H have second divided difference error O(Q²/(PH²)). Taking
H a sufficiently large constant times max(1,√(R³/P)) therefore
precludes such a triple. Greedily picking integer abscissas
H apart bounds the line count by O(H). This explains the loss.
The uniform lemma of window10 still saves x/6 after deletion.
On x≤y≤6/7, x+y≥1+w₀, direct endpoint comparison gives

    x+y+x/6−max(x/3,(4x+y−c)/3)−max(0,(3y−c)/2)>1.

## Three selected singles (k=2)

Here a<1−2b/3≤71/339. All powers outside v either have scale
in [w,a) or have scale ≥g, by appending one to the first pair
when it is not already selected.

If a scale in [w,a) occurs, v<T^(a−w). Indeed append that power
to the pair, then the factors of v, each below T^w. A crossing
is impossible. Now 4(a−w)<w. The two smallest bases outside v
are therefore repeated powers, by the saturation argument below
with threshold w and initial exponent a−w. Delete the full
crossing product V. Counting u saves 2w, sufficient since a>w
and 3(z−b)≤3/2−3w−9a/2<2w.

Otherwise all powers outside v are ≥T^g. If even one is repeated,
delete only the first two singles. Their scales x≤y satisfy
x+y=1−a, x≥g, y≤1−w, 3y<c and 4x+y≤5/2<c.
The repeated power saves g in the remaining factor by the derivative
argument below. Pair estimate (2) then saves in total at least
1−a+g−x/3≥1+w−1/6>1.

Finally suppose every power outside v is a single. There are only
boundedly many and each base is ≥T^g. Put v on scale T^s. Then

    1≤d=2v²−σ(v²)≪T^(2s−g),    g/2−o(1)≤s≤a+o(1).

This follows by deleting those singles from m and using
0<2−I(m²)<2/p. Hence a≥w−o(1). Also 2s−g≤a−w+o(1)<s/2
with uniform slack. Coprimality descends from m since v is
unitary. Apply the uniform square count to v² and sum over d.
There are at most T^(3s/7+2s−g+o(1)) such v. Delete the three
singles V and count u by multiples of these v. This saves

    g−10s/7 ≥ w−3a/7−o(1) ≥ 3/2−3w−9a/2−o(1) ≥ 3(z−b)−o(1).

The middle inequality is tight at a=w=w₀. This is the origin
of the new exponent.

## Repeated powers and the remaining cases

For clarity suppose v<T^A, every power outside it is ≥T^G and
2^n A<G with fixed slack, n≤3. In the cases using this assertion
there are at least n powers outside v from the selected singles.
In increasing order the first n bases satisfy q_i≤T^(2^i A+o(1)).
Saturate preceding powers at q_j/(q_j−1). The index differs
from 2 by at least 1/(v²∏_{j<i}(q_j−1)) by odd numerator.
The cost of saturation is O(T^(−2G)) and omitted powers cost
O(1/q_i) since their number is bounded. Induction proves the
claim, forcing all n powers to be repeated.

After deleting selected singles of scale ≥G, the remaining
factor u has I(u²)=2+O(T^(−G)). As in shiftedpair, removing the
n repeated powers and solving for the last base saves
nG−(2^n−2)A. The first n−1 bases cost at most (2^n−2)A in
the exponent. For the last base of scale t and power scale l,
the index derivative gives O(1+T^(2t−G)) choices, saving G
since l≥max(G,2t). This last step alone works for any one
repeated power of scale ≥G without the initial base bounds.

For k=3,4,5 we have a<w, hence every power outside v is ≥T^g.
Delete V and take A=a, G=g. Use n=3 for a≤.024, n=2 for
.024<a≤.055, and n=1 otherwise. Then 2^n a<g with slack.
The savings 3w−3a, 2w, w+a respectively all exceed
1−3w−4a≥3(z−b) on their ranges. This completes the argument.

## Scope of checks

prefixpair.py tests the affine endpoints, unit square-root and
divisibility identities, and sampled greedy crossings. See
prefixpair.log. These finite checks do not certify the asymptotics,
the earlier analytic dependencies or any solution. Outside Lean.
