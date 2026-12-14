# Covering divisor sums with a growing number of remaining prime factors

For odd n write H(n) for the number of missing integers in [0,σ(n)]
among sums of distinct divisors, allowing n. Let U=mv, gcd(m,v)=1,
v>1, and write v=∏ c_i^e_i with distinct prime bases, r=min c_i,
h=∑ e_i. Fix 0≤θ≤.1. As m tends to infinity assume

    s=σ(m),   D=2m−s positive even,   H(m)≤√m,
    0<d=2U−σ(U)≤√m,       r≥m^(1−o(1)),
    h=o(log m/log log m),  v/r^h≤m^θ.

Then

    H(U)/U ≤ m^(−1/2+θ+o(1)).

This bounds the missing fraction, without prescribing where the holes
lie. There is no fixed upper limit on h. The product condition means
the prime factors in v stay clustered. The proof uses the polynomial
lemma in alignall.md and the sparse translate estimate in holegrid.md.
It is an ordinary argument for review.

## An application to arbitrary excess

Let N=U p^i q^j be odd weird with every proper divisor deficient,
where p,q are distinct fresh primes and i,j positive. Take the same
hypotheses on m and v, omitting the bound on d, and take h fixed.
Then

    N ≤ 10⁶ U^(26/3)     if    h+1+θ < 15(1/2−θ).

Indeed D=s(σ(v)/v−1)+d/v, and in a violation we have
0<d<2U^(1/18) and H(U)>U^(14/15)/500 by fourdigits.md and
carryholes.md. Since v≥r and r≥m^(1−o(1)), d/v=o(1).
Saturation gives r=O(hm) and U≤m^(h+1+θ+o(1)). Hence d≤√m
and the upper bound on H(U) contradicts the lower bound. This
includes five remaining factors at θ=.05 and six at θ=.01.
These are restrictions on particular factorizations. They do not
advance the unconditional log budgets in fouralign.md without
a separate argument for the other configurations.

## The first digit

Put X equal to the full divisor sum set of m. The sum set of U
is the sum of independent copies bX for b|v. We have

    D=s∑ 1/c_i + o(1),    r=O(hm),    D=m^o(1),

by expansion, since h=m^o(1), s≤2m, d/v≤√m/r and r≥m^(1−o(1)).
If r≤s+√m, the sparse translate bound for X+rX already gives
a missing fraction O(H(m)/s+√m/r)=m^(−1/2+o(1)).
We explain how to start when r>s+√m. Then h≥3 for large m:
indeed D≤hs/r+O(h²m/r²+d/v), and at h=2 the error is
O(1/m), too small for the gap. At h=1 the assertion is immediate.

Fix 0<β<1/2−θ. It suffices to achieve missing fraction
m^(−β+o(1)) for each such fixed β. For each c_i other than r,
use the pigeonhole principle on multiples modulo r to find

    1≤b_i≤ceil(8r/s),    |b_i c_i−a_i r|≤s/8.

Reduce the fraction a_i/b_i, reducing the error with it.
All denominators are O(h). The following two cases construct a
list of vectors of nonnegative integer coefficients on the primes
other than r. Its length is polynomial in h, the largest coordinate
is at most m^(1−β+o(1)), and the cyclic gaps of their dot products
with those primes modulo r are ≤s+m^(.5+o(1)).

1. If some error δ=|b_i c_i−a_i r|≥m^β, use that prime alone.
   With j=floor(s/(2δ)) we have s/4<jδ≤s/2. The multiples
   0,b_i j,2b_i j,… through multiplier floor(r/(jδ)) have the
   required spacing in one of the two cyclic directions.
2. Otherwise include the fraction 1/1 for r. Take successive
   denominators until their lcm B reaches r/(s+√m), or until all
   have been used. Thus B=O(h²). If it reaches the threshold,
   the fractions generate all multiples of 1/B modulo one, by
   the definition of lcm. Each representative uses coefficients
   from 0 to b_i−1, since its individual summands have order b_i.
   The term from r is unnecessary. Taking one vector per residue,
   the actual dot products perturb these B grid points by at most
   h m^β modulo r. Their gaps are at most r/B+2h m^β as needed.

## Why the denominators cannot all fail

Suppose the second construction runs out below threshold. Set
R=r/B, k_i=B a_i/b_i and f_i=c_i−k_i R, including k₁=B, f₁=0.
Now R>s+√m, |f_i|≤m^β and gcd of the k_i is one by minimality
of the common denominator. In particular at least one k_i is odd.
Put K=∏ k_i^e_i≤m^(θ+o(1)), since B^h=m^o(1). With W=∑1/k_i,
the exact index equation gives

    D=sW/R+O(m^(β−1+o(1))),     W>D.

The strict inequality uses D≥2 and R−s>√m. We give details of
the adaptation of alignall.md because R and the offsets can now
be rational.

Use w_i=1/k_i, u_i=f_i/k_i, M=max(1,max |u_i|). Expand

    σ(v)/v−1=W/R+C/R²+T/R³+O(m^o(1) M³/R⁴),

with C,T exactly as in alignall.md. For s₀(Z)=DZ/W−DC/W²,
the same expansion gives

    |s−s₀(R)| ≪ m^o(1)(M²/R+d/R^(h−1)).

Here B(KW)² clears the denominator of s₀(R), because B f_i
are integers and K² B C is integral. Since 2θ+2β<1 we have
s=s₀(R). The weighted variance estimate in that proof still
works: the anchored weight is now 1/B instead of one, losing
only a factor B=O(h²) in the lower bound. In detail, writing
V=∑ w_i u_i², the variance is ≥V/(BW), and the next coefficient
bounds it above by

    O(poly(h)(1+√V+M³/R+d/R^(h−2))).

For M>1 we have M²≤KV and KM/R≤m^(θ+β−1+o(1)), so the cubic
error is absorbed and V is polynomially bounded in h. All implicit
polynomial degrees are absolute, from the expansion through order
three. Thus |f_i|≤poly(h) k_i^(3/2).

Form P,Q from the linear bases k_i Z+f_i as in alignall.md.
The polynomial D P−s₀(Z)(Q−P) has value d at R. Multiplying
by B^(h+1)(KW)² makes its coefficients integral. Their absolute
values are ≤m^(3.5θ+o(1)) by the coefficient norm bound there,
and the scaled value is ≤m^(.5+2θ+o(1)). Even at rational R>m
a nonconstant polynomial with these integer coefficient bounds
has magnitude ≥R−o(R) by domination of its leading term.
It must be constant.

Translating Z=R+x gives twice polynomial (1) of alignall.md.
That lemma works with gcd-one slopes in place of k₁=1.
The parity step needs just one odd slope, which may be relabeled
first. Once all slopes are odd, the length argument uses only
W>D and k_i≥1. The last three-base case forces two slopes equal
to one from W>2, so its moment argument needs no change.
This contradiction proves the required grid exists.

## Using many shifts without losing control of the endpoints

Let c run over all distinct prime bases except r, C=∑ c, and
let J be the largest coordinate of our list. For each integer
a in [0,s−J] translate every vector by adding a to every coordinate.
All but m^(.5+o(1)) values of a keep all coordinates in X, by
the union bound on the list and H(m). Each such a supplies
translates of X+rX with starts in [aC,(a+J)C]. Cyclic spacing
is unchanged. Here C≤m^(1+θ+o(1)), CJ=o(rs) since we may and
do take β>θ.

On [(a+J)C,aC+rs] the ideal translates with full interval digits
at 1,r miss at most m^(1.5+o(1)) values by cyclic spacing.
Indeed every complete period has polynomially many in h gaps
of length at most m^(.5+o(1)) after inserting intervals of length s.
Two end periods cost O(r). Replacing ideal digits with X costs
at most 2(s+1)H(m) per translate. Take valid a near both endpoints
and on a mesh of step floor(rs/(4C)), moving by m^(.5+o(1)) to
avoid invalid choices. This step is ≥m^(1−θ−o(1)), so the
resulting intervals overlap. Their number is O(1+C/r).
The two ends cost O(C(J+m^(.5+o(1)))+s). Dividing by the
total length s(1+r+C) gives missing fraction ≤m^(−β+o(1)).
This uses all prime scales. In the easy r≤s+√m case the remaining
prime scales can be added as in the next paragraph.

## Inserting all higher divisor scales

Order scales b|v by degree (number of prime factors with multiplicity).
At degree j≥2 the smallest b is the product of the j smallest prime
factors counted with multiplicity. The sum of degree j−1 scales
is at least b∑1/c_i. For each distinct prime dividing b use b/c_i.
For each prime not dividing b use c_i times the product of the
first j−2 factors, at least b/c_i since c_i is at least both of
the last two selected factors. These divisors are all distinct.
Consequently the length already available is ≥b(D−o(1))>b.

At each degree insert the smallest scale and then the largest
if distinct. The latter fits since the ratio at a common degree
is ≤v/r^h≤m^θ<s. Each application of the sparse translate lemma
in holegrid.md increases the missing fraction by at most an
absolute factor plus O(H(m)/s). At degree one in the easy case
the smallest scale was already inserted.

For all other scales of this degree use only the endpoint choices
0 and bs. Each increment bs is at most the current total T, since
the largest scale was inserted. Use prefix sums of increments as
translation starts, greedily taking the farthest available next
start within distance T until their total V is reached. Every
second step advances more than T over two steps, so there are
at most 2+2V/T copies. Ideal copies cover [0,T+V], and deleting
the missing digits costs at most this number times the old hole
count. Thus this entire batch costs an absolute factor in missing
fraction. With O(h) batches the total multiplier is m^o(1).
This proves the asserted estimate by taking β arbitrarily close
to 1/2−θ.

## Evidence and limits

rationalcover.py checks single and combined rational meshes,
the injection at every degree for small multisets, and greedy
endpoint batches. See rationalcover.log. The polynomial controls
in alignall.py were replayed as well. These do not verify the
asymptotic proof. The assumptions on even D, the initial hole
count, final deficiency and factor sizes remain important.
This does not establish existence or nonexistence of odd weird numbers.
