# A half-unit shift in the excess-two pair count

Let N=p^h m² be odd, p prime, p∤m, h positive odd, σ(N)=2N+2.
Put D=2m²−σ(m²). For fixed 0<ε<1/3 the distinct p in [P,2P)
admitting such a solution with D≤p^(23/13−ε) number at most

    P^(1−13ε/46+o(1)).

Thus their reciprocal sum converges. This replaces 481/281 in
[fivecolumn](fivecolumn.md) by 23/13. In [residualkernel](residualkernel.md)
one can therefore require D>p^(23/13−ε) outside a set of squarefree
parts with convergent reciprocal sum. No rank or roughness condition
is needed. The exceptional set could contain solutions, and larger D
remains open. Ordinary analytic argument for review.

## Setup

Use the reduction of [fivecolumn](fivecolumn.md). Specifically,
I(n)=σ(n)/n, 0<2−I(m²)<2/p, gcd(m,σ(m²))=1 and
m²≤((p+1)D+2)/2 ≪ P^(36/13−ε). Since p^h divides
σ(m²)+2(p−1), positive and eventually below P³, h=1. Hence
(p+1)D=2(m²−1) determines p. Discard m<P^.9 at cost O(P^.9).
Choose any fixed w slightly above 1/5, say 1/5<w<.21, with
1+2/(2+3w)>23/13−ε. For M≤m<2M set

    b=1+w,    c=2+3w,    T=(M²/P)^(1/(c+2)).

Then P≥T^c, M≥T^(1+c) eventually, and M,P are polynomial in T.
We prove the bound M T^(−1+o(1)) on this scale. This is
M^(c/(c+2)) P^(1/(c+2)) T^o(1). After substitution and summing,
take the limsup of the logarithmic exponent first for each fixed w,
then let w decrease to 1/5. This gives the stated exponent since
(18/13−ε/2)13/23+5/23=1−13ε/46.

A power means a full exact prime power of m. A single means one
of exponent one. We use dyadic scales for a bounded number of
powers and bases, and allow T^o(1) for these and exponent choices.
Errors O(1/log T) in the scale exponents are harmless.

As in [productwindow](productwindow.md), any power ≥T suffices
by elimination. For any product V of powers with V=T^z, u=m/V,
the progression pV²≡−1/u² modulo σ(u²) gives O(1+PV²/u²)
possibilities per u on fixed scales, since a prime times a square
has unique such decomposition. Relative to M this costs at most

    T^(−z)+T^(3z−c−2)                                             (1)

up to T^o(1). So exclude every product with 1≤z≤b. For z>b it
suffices to save 3(z−b) in the exponent when counting u.

## Two singles, with the shift

Take singles q<r on scales Q=T^x≤R=T^y with x bounded away from
zero, P≥R³ T^κ for some fixed κ>0. For each fixed u=m/(qr) the
number of pairs is at most

    T^o(1) ( Q^(1/3) + (Q⁴ R/P)^(1/3) ).                       (2)

Indeed put f(t)=log(1+1/t+1/t²). Then f(r)+f(q)=log(2/I(u²))+O(1/P).
Let q=Y(r) describe the exact equality without the error. As in
[fivecolumn](fivecolumn.md), restrict to the interval with
Q/2≤Y≤3Q inside [R,2R]. All counted r lie there by monotonicity
and |f'| ≍ Q^(−2) at that scale, and q=Y(r)+O(Q²/P).
There is at most one integer q for each integer r.

The key approximation is

    f(t) = 1/(t−1/2) + O(t^(−3)).

The error after j derivatives is O_j(t^(−3−j)) by the convergent
series at infinity. Center locally at r₀, Y₀=Y(r₀) and put
s=(r−r₀)/R, v=(Y−Y₀)R/Q². The exact v is within O(Q^(−2))
in C³ of the graph v₀ obtained by replacing f on both sides of

    R [f(r)−f(r₀)+f(Y)−f(Y₀)] = 0

by the shifted reciprocal. Indeed on a sufficiently small fixed
box about zero the error from r is O(R^(−2)). The error from Y
in degree zero uses subtraction and is O(R Q^(−4) Q²/R).
In derivatives 1≤j≤4 it is O(R Q^(−3−j)(Q²/R)^j)=O(Q^(−2)).
Both equations have bounded derivatives through order four and
their v derivatives are bounded away from zero. The mean value
theorem followed by three implicit differentiations gives the claim.
The shifted equation gives explicitly, for a=r₀−1/2, d=Y₀−1/2,

    v₀(s)=−(R d/(Q a))² s / (1+(R/a)(1+d/a)s).

In particular v'' ≍ 1 on a small fixed interval, so Y'' ≍ Q²/R³.

On a subinterval of normalized length δ centered as above, consider
the four columns 1,r,q,rq on four integer points. Translating and
scaling gives Q⁴ times the determinant on 1,s,v,sv with v perturbed
by O(e), e=R/P. For unperturbed v the normalized determinant is
O(Q^(−2) δ⁶). In fact for v₀ it vanishes by the linear fractional
relation. Subtract by multilinearity, gaining Q^(−2) from a
difference column in C³. The factor δ⁶ follows by replacing the
four rows by successive divided differences of orders 0 through 3,
which are bounded by the corresponding derivatives, and restoring
the Vandermonde product. With one perturbed column, expand along
that error column. Each smooth three-row minor is O(δ³) by the same
argument. With two errors the remaining minor on 1,s is O(δ).
Thus the integer determinant has magnitude at most

    O(Q⁴ (Q^(−2) δ⁶ + e δ³ + e² δ)).

Choose δ a sufficiently small constant times
min(Q^(−1/3),(Q⁴ e)^(−1/3)). Since e≪Q^(−2) T^(−κ), we have
e=o(δ²). The determinant is strictly below one in absolute value.
Thus every point in the interval satisfies A+B r+C q+D₁ rq=0
with a common nonzero integer coefficient vector of polynomial
height, by minors. When D₁≠0,

    (D₁ r+C)(D₁ q+B)=BC−A D₁.

A nonzero right side gives T^o(1) choices by the divisor bound.
Otherwise we have two lines, and D₁=0 also gives at most a line.
No three points with distinct integer abscissas are collinear,
since the second divided difference of Y is ≫Q²/R³ while the
perturbation costs O(Q²/P). Vertical lines give at most one point.
Summing over O(1/δ) intervals proves (2).

## How to select the factors

Multiply singles in decreasing order to first reach T. If impossible,
the powerful part is ≥M/T, saving (M/T)^(1/2)≥T by the powerful
tail estimate in [window10](window10.md). Let the first k singles
before crossing have product T^(1−a), a>0, and V be the crossing
product including the next single. Then

    b<z≤(1+1/k)(1−a),   k=1,2,3,4,   g=w+a.

All selected singles exceed T^g. For k≥2 we have a<1−2b/3<w.
The product v of all powers below T^w satisfies v<T^a by greedy
insertion after the first k singles, since no product lies in
[T,T^b]. Every power outside v is ≥T^g by appending it alone
to those k singles if it was not already selected.

For k=1 let the two scales be x≤y. If y≥6/7, deleting the larger
single saves y/6 in counting the rest by the uniform lemma of
[window10](window10.md) at precision T^(−y), and reinserting
it gives O(1) choices by differentiation since R²≪P. Thus
7y/6≥1 suffices. Otherwise 3y≤18/7<c and (2) applies. Deleting
both saves x/6 in counting u by the same uniform lemma, since
0<2−I(u²)≪1/Q. The pair costs at most the exponent

    max(x/3,(4x+y−c)/3) ≤ x+y−1+x/6.

The first comparison follows from x+y>1.2 and x≤6/7, the second
from x/2−2y+3−c<0 since y>.6. This proves the required saving.

### Savings from repeated powers for k≥2

Use the smallest n prime bases outside v, in increasing order q_i.
Whenever 2^n a<g with uniform slack, n≤2, they satisfy
q_i≤T^(2^i a+o(1)) and their powers are repeated. For the first,
1/v²≤2−I(v²)≪1/q₁ by removing boundedly many powers and using
1/P≪1/q₁. For the second saturate the first local index at
q₁/(q₁−1). The resulting index differs from 2 by at least
1/(v²(q₁−1)) by its odd numerator. Saturation costs O(T^(−2g))
and the remaining powers O(1/q₂), giving the assertion.

For u obtained by deleting any of the selected singles as a group,
I(u²)=2+O(T^(−g)). The n repeated powers remain. Counting u saves

    ng−(2^n−2)a

in the exponent relative to its size bound. Indeed fix the first
n−1 bases at cost T^((2^n−2)a+o(1)). If the last base has scale
T^t and its exact power scale T^l, removing the n powers saves
(n−1)g+l in counting the rest. After reinserting the fixed powers
the derivative of the final local index has magnitude at least
1/q_n², allowing O(1+T^(2t−g)) choices. Since l≥max(g,2t) this
saves at least g at the final power.

For k=2 delete **only the first two singles**, of scales x≤y,
leaving the third in u. Then x+y=1−a, x≥g, y≤1−w<.8.
Use n=1 above, valid with slack since w>1/5. In (2) we have
4x+y≤2.5<c. Thus the net saving is at least

    1−a+g−x/3 ≥ 1+w−1/6 > 1.

For k=3,4 delete the full crossing product V. If a≤.05 take n=2,
saving 2w>.4. Otherwise take n=1, saving w+a>.25. Both suffice
in (1) since 3(z−b)≤1−3w−4a<.4−4a. This completes the proof.

## Verification scope

shiftedpair.py checks the log expansion, exact determinant scaling,
the bilinear factorization and the affine bounds at their endpoints.
See shiftedpair.log. These controls do not prove the analytic estimates
or independently verify the cited counting lemmas. No Lean verification.
