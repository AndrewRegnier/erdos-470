# Almost arbitrary divisor choices in primitive pseudoperfect extensions

Write τ for the divisor count. Suppose an odd weird number exists and
let w be the least one. Then there are odd primitive pseudoperfect
integers n → ∞ with both of the following properties.

* Their indices I(n)=σ(n)/n tend to F(w)=(σ(w)+g)/w>2, where g is
  the least positive undershoot of w by sums of distinct proper divisors.
* Of the τ(n)−1 proper divisors, all but τ(n)^{o(1)} can be designated
  free, **simultaneously**. Every choice of which free divisors to include
  extends to a representation of n by distinct proper divisors.

Thus such n would have at least 2^{τ(n)−τ(n)^{o(1)}} representations.
Since all divisors are odd, every full representation has odd cardinality,
but even this parity constraint leaves arbitrary choices on the free set.
Counting even a very large number of representations by itself presents
no obstruction to primitive extensions of a hypothetical odd weird base.
Conversely existence of such an odd primitive sequence with limsup I>2
implies an odd weird number, even without the free-choice condition:
otherwise every proper divisor is deficient, so deleting one copy of a
prime with largest exact prime power p^a gives I(n)<2+2/(σ(p^a)−1)→2.

The construction works also in even parity with a primitive weird base
(all proper divisors deficient). It strengthens the construction of
[sharp_flip.md](../sharp_flip.md) and uses [rough_pair_digits.md](../rough_pair_digits.md).

## A crossing with room on the lower side

Put S=σ(w), z=w−g and A=S+g. For a squarefree h coprime to w put
D(h)=Sσ(h)−Ah. If D(h)<0 then wh cannot be pseudoperfect. Its proper
divisors divisible by h can contribute at most hz to any representation,
and the remaining weight S(σ(h)−h) is then less than hg.

For large dyadic P take the product of successive primes starting at the
first prime ≥P, stopping at the first product Hq with D(Hq)≥0. Let r,s
be the two primes immediately after q. By Mertens and the prime number
theorem q=P^{A/S+o(1)}, r,s∼q, where 1<A/S<2. In particular eventually
2P<q<r<s<P². As D(H)<0,

    0 ≤ D(Hq) = q D(H)+Sσ(H) < Sσ(H) < A H.

If D(Hq)≥H/q² take h=Hq. Otherwise replace q by r. Then

    D(Hr) = D(Hq) − (r−q)(Sσ(H)−D(Hq))/q.

Since Sσ(H)≥SH and r−q≥1 this is negative for large P, while
D(Hr)=o(H) by r−q=o(q). Take h=Hrs. Now

    D(h)=sD(Hr)+Sσ(Hr) ≥ SHr/2

eventually. In both cases, with ℓ the largest prime of h,

    D(h)≥h/q³,       D(h)<A h/ℓ,      D(h/ℓ)<0.

The upper bound follows by the same recurrence as at Hq. Deleting
any prime of h gives an index at most I(h/ℓ), since ℓ has smallest
individual index. Thus w times every proper divisor of h is not
pseudoperfect. Also I(h)→A/S. For any proper d | w we have
g≤(w/d)(2d−σ(d)) by scaling all proper divisors of d, and S>(w/d)σ(d).
Consequently A/S<2/I(d), so dh is deficient eventually for every such
d. This proves primitivity of wh once it is represented.

## A small family of correction weights

Let b be the product of all primes in [P,2P), v=h/b, and list v's primes
in increasing order. Let 1=v₀,v₁,…,v_j=v be their successive prefix
products. Set aside exactly the following weights for corrections:

    d v_i,       d | b, d < b,       0≤i≤j.

They are distinct proper divisors of h. Write T=σ(b)−b. By the earlier
band lemma the proper b digits cover [R,T−R] with R≤P^6 and their
successive differences are at most G=4P². They also have
T/b≥ω(b)/(2P)≫1/log P. The correction weights therefore cover

    [R, T sum_i v_i − R].

Indeed each new copy joins since the preceding length is at least
T v_{i−1}−2R+1 ≥ G v_i by v_i/v_{i−1}<P² and b=exp((1+o(1))P).
The upper endpoint exceeds D(h) since T v ≫ h/log P and D(h)<Ah/ℓ.
This uses only a chain of scales, with no need to reserve every v divisor.

## Free choices

Use a fixed representation of hz in the top layer, leaving hg to be
represented in the lower layer of weights u d with u | w and d | h,
d<h. Equivalently omit lower weights totaling D(h). Designate as free
every lower weight outside the correction family satisfying

    h/d ≥ exp((log q)^3).

With λ=1/log q, the sum of all free weights divided by h is at most
S sum_{c|h,c≥exp((log q)^3)} 1/c, which is at most

    S exp(−(log q)²) prod_{p|h}(1+p^(−1+λ)) = o(q^−3),

because p^λ≤e² and sum_{p|h}1/p stays bounded by Mertens. Thus whatever
the free choices, the sum of free omissions is less than D(h)/2. The
residual omission is in the correction interval since h/q³≫P^6.
Omit that correction subset and include every remaining lower weight.
This gives the claimed representation with exactly the prescribed free
choices.

Finally log τ(n)≥ω(h) log 2 ≫ q/log q. There are at most
τ(w) exp((log q)^3) lower weights failing the threshold, plus τ(w)
top weights and at most (j+1)2^{ω(b)} corrections. Their total is
τ(n)^{o(1)} since ω(b)=O(P/log P), P=q^{S/A+o(1)}, and j≤s.
The proof is ordinary and asymptotic. It establishes no odd example.
