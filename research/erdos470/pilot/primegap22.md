# A larger deficiency range for excess two with prime squarefree part

Let N=p^h m² be odd, p prime, h positive odd, p∤m and σ(N)=2N+2.
Put D=2m²−σ(m²). For fixed 0<ε<1/3 the number of distinct p in
[P,2P) admitting such a solution with D≤p^(22/13−ε) is at most

    P^(1−13ε/44+o(1)).

Their reciprocal sum converges. This increases the exponent from
[5/3](productwindow.md) to 22/13 without a lower bound on the
other primes or a bound on the number of factors. In particular,
in [residualkernel](residualkernel.md) one may replace the last
condition by D>p^(22/13−ε) outside a reciprocal-summable set
depending on ε. This does not rule out individual solutions.

## Normalization and tools

Use the opening identities of [productwindow](productwindow.md).
Specifically D>0, 0<2−I(m²)<2/p for I(n)=σ(n)/n, and
gcd(m,σ(m²))=1. We have m²≤((p+1)D+2)/2≪P^(35/13−ε).
Also σ(m²)+2(p−1) is divisible by p^h and is positive and less
than p³ eventually, forcing h=1. Thus (p+1)D=2(m²−1) determines
p from m. Discard m<P^.9 at negligible cost. On m in [M,2M) set

    T=(M²/P)^(9/44),   w=8/27,   b=1+w,   c=2+3w=26/9.

Then M²/P=T^(c+2), P≥T^c eventually, M≥T^(c+1), and M,P are
polynomially bounded in T. We prove a count at most

    T^o(1) M/T = T^o(1) M^(13/22) P^(9/44).

Substitution of the bound for m gives the result. Dyadic choices
for boundedly many factors and choices of their exponents cost T^o(1).
Below, sizes such as x=log_T q may use the actual factor or its
dyadic endpoint up to O(1/log T). All linear comparisons for counts
are stable up to T^o(1) factors. Strict power separations below
have fixed slack where used for analytic hypotheses.

A power means a full exact prime power of m. If one reaches T,
[the elimination argument](productwindow.md) suffices. Namely
for m=u q^j fix u≤2M/T and j. With s=σ(u²), d=2u²−s,

    D divides u²[u²(s−2)]^(2j)−d^(2j).

This follows from D dividing m²−1 and σ(m²)−2. The integer is
positive as u≥3 by near perfection. For j≤√log log T the divisor
bound gives T^o(1) choices, each giving at most 2j bases by the
equation defining D. For larger j there are T^o(1) bases directly.

For V a product of powers of size T^z (meaning V=T^z), fix u=m/V.
Then pV²≡−1/u² modulo σ(u²), since this odd modulus divides
2pm²+2 and is coprime to u. The decomposition pV² is unique.
Using σ(u²)≥u² gives this bound for the count, relative to M,

    T^(−z) + T^(3z−(c+2)),                                    (1)

up to constant factors in each dyadic bin. Thus any z in [1,b]
suffices. Above b it suffices to save an additional T^(3(z−b))
in the count of u.

## Choose the crossing using exponent-one factors only

Assume no preceding case applies. Call primes of exponent one in
m singles. If their product is below T, m is divisible by a powerful
number at least M/T, saving ≫√(M/T)>T by the powerful-number
tail estimate in [window10](window10.md). Otherwise multiply singles
in decreasing order until first reaching T. Their product V exceeds
T^b. Write the log size of the product immediately before crossing
as t=1−a, with k singles used. Thus

    b<z≤(1+1/k)(1−a),   k∈{1,2,3},   a>0.

Indeed no single reaches T and 5/4<b. Each of the selected k+1
singles exceeds T^(w+a). This choice leaves *every repeated prime
power* in u, which will pay for the loss in (1).

## Crossing with two singles

Write V=qr, q<r, x=log_T q, y=log_T r. We have w<x≤y<1.
Deleting q,r gives 0<2−I(u²)≪1/q. Apply the uniform estimate of
[window10](window10.md) at the dyadic scale of q. This saves
T^(x/6−o(1)) in the count of u since M/V is polynomial in q and
coprimality is inherited.

If y≥24/25, fixing u and q leaves O(1) choices of r by the
derivative bound, since T²/P tends to zero. The saving exponent
is y+x/6≥24/25+w/6>1. Otherwise the [curvature estimate](primewindow.md)
gives O(T^(2x/3)) choices for the pair per u. Its conditions hold
since 3y≤72/25<c and y+2x≤3y. The total saving exponent is
z−x/2, sufficient if z≥1+x/2.

In the other case 2x≤z<1+x/2 gives x<2/3. Use (1) instead,
retaining the same saving in u. This works because

    3(z−b) ≤ 3(x/2−w) ≤ x/6

by w=8/27. Using both methods on the same pair is important here.

## Crossing with three or four singles

Let k=2 or 3. Put g=w+a. Let v be the product of all powers below
T^w. These are disjoint from the first k singles. Appending them
to those singles cannot reach T, as the first crossing would land
in [T,T^b]. Thus v<T^a. Moreover every power outside v is at least
T^g. Indeed the first k singles already exceed this, and any other
power can be appended to that k-fold product. Its log size is at
least w>a since a<1−kb/(k+1)≤11/81, so the resulting product
must exceed T^b.

Order the bases outside v increasingly as q₁,q₂,… . We force the
first n of them to satisfy

    q_i ≤ T^(2^i a+o(1)),   1≤i≤n,

where n=3 for a≤1/25, n=2 for 1/25<a≤9/100, and n=1 otherwise.
In each range 2^n a<g with uniform slack. Hence each such base
has exponent at least two, and its power belongs to u.

For the induction replace the first i−1 local indices by their
infinite geometric sums. Oddness makes the distance from two of

    I(v²) ∏_{j<i} q_j/(q_j−1)

at least 1/(v² ∏_{j<i}(q_j−1)) ≥ T^(−2^i a−o(1)), since the
numerator before reduction is odd. Saturation costs O(T^(−2g))
in total since each replaced power in m is at least T^g. There
are only O(1) powers outside v and dropping the rest costs O(1/q_i).
The error 2−I(m²) is O(1/P). These bounds force the asserted
inequality. There are at least k+1≥3 powers outside v.

Counting multiples of these n powers in u by summing over their
bases and exponents saves the exponent

    n g − (2^(n+1)−2)a.

Indeed their product is at least T^(ng), with at most
T^((2^(n+1)−2)a+o(1)) choices. The required saving is at most

    3(z−b) ≤ 3(3(1−a)/2−b) = 11/18 − 9a/2.

For n=3,2,1 the available exponents are respectively 3w−11a,
2w−4a and w−a. Each dominates the required one on its stated
interval by checking endpoints. This completes the argument.

[Exact controls](primegap22.py) · [Output](primegap22.log).
The script checks the affine inequalities, parity separation and
the earlier modular and product identities. These controls do not
verify the asymptotic counting lemmas. Ordinary proof for review,
without Lean verification.
