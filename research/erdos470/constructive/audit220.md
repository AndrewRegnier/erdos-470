# Run 220 — Audit of Run 219 and a stronger variable-threshold rank bound

## Review

I checked [Run 219](run219.md), [the interior mass argument](mass219.md)
and [the general cutoff proof](general219.md). Their written conclusions
pass with their stated hypotheses. I used the cited [descent](descent215.md),
[deletion](half207.md) and [shifted-prime](cubes215.md) results as inputs.
This is a mathematical review. It does not replay the computer searches,
independently formalize the arguments, or verify the external analytic
theorems from first principles.

* The descent permits a deficient starting number of index tending to
  two. Its block size gives X≪h² and B≪h⁵ for h block primes. At a
  failed insertion the tail costs at most 2n/t in index, even with
  arbitrary exponents. The shifted-prime estimate applies because
  gcd(u,σ(u)) divides D(u) and the ambient-rank argument only needs
  the estimate when D(u) is polynomial in P.
* For the interior mass proof, keeping either s or t fixed gives
  distinct divisors (z/s)t even without coprimality. In the exchange
  argument x≥t/P³≥P^47 and H₀/x>P^50. Thus the two constructions
  have enough factors to cross X^12, and both image counts dominate
  the required factor P³. Extension to Hq uses scaled copies of an
  inequality separately on each interval, so repeated primes create
  no double counting. The omitted tail above H costs at most
  O((P^53+rP^100)/H) in index. The U<P^50 factor then yields
  D(HU)≪P^153 as claimed.
* In the unrestricted-exponent proof the reduced fractions charged
  at s=1,p are disjoint because the latter denominators are p-free.
  Saturating primes shared between b and z is legitimate. Omitting
  the primes in (√p,p^0.6] except at most one costs log(1.2)+o(1)
  once p≥P^(2−o(1)). This yields H>√p. Finally r≥3 makes the
  ordering gain r(r−1)/(p(p+2r)) exceed the losses from 1+1/p
  and 1/z. The strict D(L)<2r step and the squarefree parity
  improvement both follow.
* In the three- and four-prime group proof the p-digit must be
  counted once. The regrouping when (1) fails does that explicitly.
  At the first scale z of degree j all replacement images have
  degree j−1, and each newly inserted prime identifies its image.
  The later same-degree scales differ by at most m^o(1), making
  the first proper block sufficient. A second block pays the largest
  delayed top when j<l. The single-remote-prime argument needs
  C/L²→∞, which follows from C≥mp³. No assertion here eliminates
  the residual interval up to D/2.

## Variable-threshold consequence

Let V>1 be odd deficient with least prime P tending to infinity.
Fix an integer 2≤h≤P−1. Suppose

    h G*(V) > D(V),    D(V)=2V−σ(V),

and V is divisibility-minimal for this inequality **with h fixed**.
For any witnessing proper divisor b let g be its step, z=V/b,
p the least prime of z, r=ω(z), and n=ω(V). There are absolute
0<η<c<1 such that for squarefree V

    n>P^(2+η),     r>h(P−1)/2.

More precisely, either r>P^(2+η) or the full part L of V supported
below p satisfies

    L<p,    h(P−1)≤D(L)<2r,    I(L)→2,
    log p>log L ≫ P^(2+c) log P,    ω(L) ≫ P^(2+c).

For h=P−1 and squarefree V the lower bound on D(L) improves
to (P−1)²+2 by parity. The ambient-rank bound for squarefree V
extends to violations without minimality by taking a minimal divisor
with the original h fixed. The least prime can only increase.
The cutoff statements pertain to witnesses on the minimal divisor.

For arbitrary exponents the same D(L) and L<p bounds hold if p>P^12
and r≤P^(2+η), without the shifted-prime size conclusions.
When p≤P^12 one still has r≥(1−o(1))P²/(2 log P) for arbitrary
exponents. No unconditional exclusion of all such violations follows.

### A weaker deletion statement suffices

For t^a exactly dividing V write C=V/t^a. If b>C then t divides b.
Among digits below b are all C-divisors and t times the digits
of V/t below b/t. These sets are disjoint. Consequently

    h g ≤ h t G*(V/t) − h σ(C)
        ≤ t D(V/t) − h σ(C) = D(V) − (h−1)σ(C),

a contradiction. Therefore z≥t^a for every t. The case V prime
cannot violate the inequality, as then G*=1 and D=P−1.

In fact z/P tends to infinity uniformly for such violations.
Otherwise pass to a subsequence with z=O(P). All prime powers
are then first powers, and z itself is the largest prime t.
Thus b=C=V/t. All primes of C are in [P,O(P)], so I(C)→1
by Mertens. Since V is composite, t≥P+2, giving t−h≥3.
Hence (t−h)D(C)≥σ(C) eventually. But g≤D(C) from the
proper C-divisors, and D(V)=tD(C)−σ(C)≥hD(C), impossible.
This proves the assertion and

    0<2−I(V)<h/z=o(1).

### Ambient rank by descent

Suppose V squarefree and n≤P³. Repeat the first proof in Run 219
to a covered prefix u with B≪n⁵. At completion D(V)<hB.
At failure t≫u/B, the weak deletion inequality z≥t gives

    D(u)/u ≤ 2−I(V)+2n/t < (h+2n)/t.

In either case D(u)≪(h+n)n⁵≪P^18. Thus I(u)→2 and
log D(u)=O(log P). The shifted-prime argument forces positive
reciprocal mass above P^(2+c) and n≫P^(2+c). Take η=c/2.
The case n>P³ already gives the desired bound.

### Cutoff rank at small p

For p≤P^12 use [the interior mass proof](mass219.md). Its
initial estimates become W<1 and I(V)>2−h/z=2−o(1),
which still yield I(b)→1 and I(z)→2 by the same thirteenfold
charge. In particular r→∞ by saturation, so h/z=o(1/log P).
The arbitrary-exponent rank estimate therefore follows unchanged.
When r≤P^(2+η), the only other change is replacing 2/H by h/H
in the final deficiency estimate. Since h≤P this is absorbed by
P^53/H. Thus the same shifted-prime comparison excludes
r≤P^(2+η) for squarefree inputs.

### Cutoff rank at large p

Assume p>P^12 and r≤P^(2+η). Let b' be the p-free part of b,
A the reciprocal sum of the distinct primes of z, and δ=2−I(b).
As in [the general proof](general219.md),

    ∑_{t|b', t>p} p/t < δ ≤ 2A+h/z ≤ (2r+h)/p,
    2−I(L) < (2A+h/z)(1+1/p).

The last bound uses I(b')>2−2A−h/z and removes the b'-divisors
above p using the charge. Thus I(L)→2. Write M=2r+h and
H=p/M>√p. No b'-divisor lies in (p,pH].
The part U of L on primes ≤H is at most p by the first crossing
of p. For any L-prime w>H, the same argument starting with w
gives wU≤p, hence U≤M. This would give I(U)→1 since
M=O(P^2.5). Pair products of distinct primes above H each cost
more than 1/p in the charge, so there are O(√M) such primes.
Even saturating their powers adds only O(√M/H)=o(1) in log
index. This contradicts I(L)→2. Therefore L=U<p.

The first proper step after 1 in L is P−1. Minimality yields

    h(P−1) ≤ D(L) < (2r+h)(1+1/p).

In particular r≫P, so h/z is smaller than p^(−3) eventually.
The distinct odd prime spacing estimate

    A ≤ r/p − r(r−1)/(p(p+2r))

now gives (2A+h/z)(1+1/p)<2r/p. Indeed after multiplying
by p² the saving has order r² and the losses are O(r)+o(1).
This proves D(L)<2r and the strict cutoff bound. For squarefree L,
log D(L)=O(log P) again gives the stated size and rank by shifted
primes. Since L is composite and odd squarefree its deficiency is
2 modulo 4, yielding the additional two units for h=P−1.
