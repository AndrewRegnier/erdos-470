# Run 219 — Unbounded cutoff rank for arbitrary odd exponents

Write D(n)=2n−σ(n), I(n)=σ(n)/n. Let V be odd deficient and
divisibility-minimal for G*(V)>D(V)/2, where G* is the maximum
spacing among proper divisor sums. Let P be the least prime of V.
Choose **any** offending digit b, so

    b | V,   1≤b<V,   b−∑_{d|V,d<b}d > D(V)/2.

Write z=V/b, p=min supp(z), r=ω(z). As P tends to infinity,

    r≥P,    and r≥P+1 for squarefree V.

There is no exponent restriction in the first assertion. More
precisely, along any sequence with r=O(P), the full part L of V
on primes below p satisfies, eventually,

    P | L,   L<p,   2(P−1)≤D(L)<2r,   L/p≥(1−o(1))(P−1)/r.

Consequently log p≥log L≥(1−o(1))P². In the squarefree case
[the Run 218 shifted-prime argument](audit218.md) strengthens this
to log p ≫ P^(2+c) log P for an absolute c>0. For r=P the
general case forces D(L)∈{2P−2,2P−1}, so L is either of Euler
form or a square. This does not exclude a growing-r violation.

## Reciprocal charge and a forbidden interval

It suffices to treat r=O(P). By [the deletion theorem](half207.md)
one has r≥3 and every full prime power is below z. Write b' for
the p-free part of b and δ=2−I(b). As in the [three-prime
argument](run208.md), the normalized lower-digit sum satisfies

    W=∑_{e|V,e>z} z/e < 1,   I(V)>2−2/z.

Reducing e/z=t/s gives t|b, s|z, t>s and gcd(s,t)=1, and each
such pair is obtained once. The terms s=1 cost I(b)−1, the
terms s=p therefore yield

    ∑_{t|b', t>p} p/t < δ.

Let A=∑_{q|z prime} 1/q. Saturating just the primes of z gives

    I(b')≥I(V)∏_{q|z prime}(1−1/q) > 2−2A−2/z.

This works even with shared prime factors, since b' contains all
full powers outside z. Thus δ≤2A+2/z<(2r+1)/p. In particular
there is no b'-divisor in (p,pH] for H=p/(2r+1). Also

    I(L) ≥ ∑_{t|b', t<p}1/t > 2−(2A+2/z)(1+1/p).

Here L divides b' and contains all primes of b' below p to their
full powers. By Mertens, A=o(1) since at most O(P) primes lie in
the selected set and the primes in [P,P log² P] have reciprocal
sum o(1), while those above cost O(1/log² P). Hence I(L)→2.

## Keeping the entire lower part below p

Saturation on [P,p] and Mertens first give p≥P^(2−o(1)). Thus
H≥p^(1/2−o(1)). At most one L-prime lies in (√p,p^0.6], since
the product of two would lie in (p,pH]. Their omitted reciprocal
mass inside [P,p] is log(1.2)+o(1), even if √p<P as then the
logarithmic endpoint ratio changes by 1+o(1). Consequently

    log 2−o(1) ≤ log I(L) ≤ log(log p/log P)−log(1.2)+o(1).

So p≥P^(2.4−o(1)) and H>√p. Let U be the part of L on primes
at most H. Necessarily U≤p by multiplying its prime factors with
multiplicity until the first crossing, which would be forbidden.
Likewise wU≤p for every prime w>H of L, starting the same
multiplication at w. If such a w exists, U≤2r+1=O(P), so
I(U)=1+o(1). Each pair of distinct such w gives an L-divisor
in (p,p²), costing more than 1/p in the reciprocal charge.
There are at most 2r+1 pairs and thus O(√r) such primes. Even
saturation on all of them contributes only exp(O(√r/H))=1+o(1).
This contradicts I(L)→2. Therefore L=U<p, since p does not divide L.

## Integer deficiency and prime size

Ordering the r distinct odd primes gives

    A ≤ r/p − r(r−1)/(p(p+2r)).

Since z≥p³, p≫r² and r≥3, we have
(2A+2/z)(1+1/p)<2r/p eventually. It follows that D(L)<2rL/p.
Furthermore I(L)→2 implies L is composite. The least prime of V
is below p and equals the least prime of L. Its step P−1 forces
D(L)≥2(P−1) by minimality. These estimates imply the stated lower
bound on L/p and r≥P. For squarefree L the deficiency is 2 modulo
4, hence D(L)≥2P. This gives the sharper integer bound on r.

Because r=O(P), the bound for D(L)/L is O(P/p)=o(1/log P).
For any fixed 0<a<1, the saturated index of primes from P to aP²
is 2+log(a)/log P+o(1/log P), by the classical prime number theorem
with its zero-free-region error. Consequently L must have at least
as many distinct prime factors as this interval contains, since the
first such primes maximize saturated index at fixed rank. Their
product has logarithm (a+o(1))P². Let a tend to one. The squarefree
improvement follows from D(L)=O(P)=O(log L) and [Run 218](audit218.md).

When r=P, D(L)=2P−1 forces σ(L) odd, hence L square.
D(L)=2P−2 forces exactly one factor of two in σ(L), giving
L=w^e s² with w prime, gcd(w,s)=1 and w≡e≡1 mod 4. This follows
by pairing terms in the geometric sums of odd primes with odd
exponent. The proof uses no assumption about the density of
primes at a missing integer. In particular it avoids the issue
that a missing integer below b can lie entirely below the first
covered interval of a descended prefix.
