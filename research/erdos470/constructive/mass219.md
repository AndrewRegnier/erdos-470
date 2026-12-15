# Run 219 — Localizing a polynomial-rank cutoff even at enormous ambient rank

Let V be odd deficient with least prime P tending to infinity.
Let b>1 be a proper divisor whose step exceeds D(V)/2. Write
z=V/b, p=min supp(z), r=ω(z), D(V)=2V−σ(V), I(V)=σ(V)/V.

**There is an absolute c>0 such that if V is squarefree and
p≤P^12, then r>P^(2+c/2) eventually.** No bound on the rank
of V is assumed. The proof up to the shifted-prime invocation
also works with arbitrary exponents and without minimality.

## A charge without coprimality requirements

Let W=∑_{e|V,e>z}z/e. Since the step is b(1−W), we have
W<1 and I(V)>2−2/z. For any fixed t|b, the terms s/t for s|z
with s<t all occur in W, since e=(z/s)t divides V and exceeds z.
The same holds fixing s and varying t. Either fixed coordinate
ensures distinctness, even if b and z have common prime factors.
We never add charges from two different such lists.

Suppose r≤P^(2+c/2), taking 0<c<1. Fix s=p. The reciprocal sum
over t|b with t>p is less than 1/p. It follows that I(b)=1+o(1).
Indeed all products of 13 distinct prime factors of b exceed p.
If the sum of reciprocal primes of b stayed above a fixed δ>0,
the ordered sum of products of 13 distinct reciprocals would be
at least (δ−12/P)^13 by choosing one prime at a time. Dividing by
13! contradicts the bound 1/p. Geometric saturation now gives
the assertion. Since I(V)≤I(b)I(z), this gives I(z)→2.

Let H₀ take the full z-powers on primes ≤P³. The part omitted
has reciprocal prime mass ≤r/P³=o(1), so I(H₀)→2 as well.
Some dyad [X,2X) with P≤X≤P³ contains h≫X/log² X distinct
prime factors of H₀. Otherwise the O(log P) dyads together would
have mass O(1/log P), impossible. In particular H₀ exceeds every
fixed power of P.

## Interior divisor mass

We show for every real t in [P^50,H₀/P^50] that

    ∑_{s|H₀, 1<s<t} s ≥ 2t.                                     (1)

Take the largest divisor x of H₀ strictly below t. Then x≥t/P³
since multiplying x by a prime of H₀/x reaches or exceeds t.
Both x and H₀/x exceed X^12. At least h/2 block primes are
absent from x or at least h/2 are present. These two exchanges
adapt [the descent proof](descent215.md).

* If absent, take d|x by multiplying factors with multiplicity
  until X^12≤d<X^12 P³≤X^15. Let j=⌊log d/log(2X)⌋, so
  11≤j≤15 for large P. Replace d in x by any product of j
  distinct absent block primes. Each result is at most x and
  greater than x/(2^(j+1) X) by d<(2X)^(j+1).
* If present, take d|H₀/x in the same range, j=⌊log d/log X⌋+1.
  Replace any j distinct present block primes in x by d.
  Each image divides H₀ since xd does. Each is smaller than x
  and at least x/(2^j X). Here 13≤j≤16.

For each construction the images are distinct divisors and exceed
1. They have total ≫x h^11/X≫x X^10/log^22 X, which exceeds 2t
as t≤xP³. This proves (1).

Extend H=H₀ by the remaining prime factors of z in increasing
order with multiplicity while each next q satisfies q≤H/P^100.
For Hq, the old interval [P^50,H/P^50] and its q-multiple
overlap. On the latter interval the q-multiples of the earlier
divisors alone prove (1). Thus (1) holds through H/P^50 for
the final H. Remaining prime factors of z exceed H/P^100.

## A near-perfect divisor of polynomial deficiency

By fixing t in the charge, **no divisor of b** lies in
[P^50,H/P^50]. Let U take all powers of b on primes <P^50.
Then U<P^50, since a first product reaching P^50 would be less
than P^100 and thus in the forbidden interval. Choose v|H₀ with
P^50<v≤P^53 by multiplying small prime factors. Fixing s=H/v,
every remaining prime t of b exceeds H/P^50>s, so

    ∑_{t prime dividing b/U} 1/t < v/H ≤ P^53/H.

Set C=HU. This divides V even with shared prime factors. We have

    0< D(C)/C = 2−I(C)
      ≤ 2−I(V) + O((P^53+r P^100)/H)
      ≪ (P^53+r P^100)/H.

Indeed the omitted part has index at most one plus the indicated
error by geometric saturation, and 2−I(V)<2/z≤2/H.
Consequently D(C)≪P^153 and I(C)→2. This argument has eliminated
the ambient rank from the bound on the deficiency.

## Squarefree conclusion

For squarefree V, apply [the shifted-prime inequality](cubes215.md)
to C on [P,P²]. The lower endpoint need not divide C. All
its prime factors are ≥P. The common-divisor term is o(1) since
gcd(C,σ(C)) divides D(C) and log D(C)=O(log P). The missing
reciprocal mass in [P,P²] is therefore bounded below by a fixed
positive constant. As in [the size proof](audit218.md), comparison
of log I(C) with the full prime mass through P^(2+c) forces

    ∑_{q prime dividing C, q>P^(2+c)} 1/q ≫ 1

for sufficiently small absolute c>0. As U<P^50 has at most 50
distinct prime factors, H alone supplies positive mass there.
This requires r≫P^(2+c), a contradiction. In particular the
proof is uniform for p≤P^12 even if the ambient rank exceeds
every fixed power of P. For arbitrary exponents the concluding
edge estimate would additionally have to control the reciprocal
mass of even exponents.

## What remains true for arbitrary exponents

Even without the shifted-prime input the 13-fold charge gives,
for p≤P^12,

    r ≥ (1−o(1))P²/(2 log P).

In fact the prime reciprocal sum of b is at most
12/P+(13!/p)^(1/13), so I(z)≥2−o(1/log P). For each fixed
0<a<1 the saturated index over [P,aP²] is
2+log(a)/log P+o(1/log P) by the classical prime number theorem
with zero-free-region error. As the initial primes maximize the
saturated index for a given rank, z must have at least as many
prime factors as the number of primes there. Let a tend to one.
