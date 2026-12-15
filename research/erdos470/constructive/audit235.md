# Run 235 — Audit of the Run 234 weighted gap proof

**Pass** for [Run 234](run234.md) with integer weights, arbitrary
exponents, least prime P≥440000 and log Q≤T=P²/100000. The proof
can dispense with the unrestricted descent in Run 232 and the chain
theorem in Run 233. This is a written review. I used the reciprocal
prime estimate and numerical enclosures in [audit233](audit233.md)
and inspected the Lean theorem statements without rebuilding them.

## Coverage and dependencies

Fix P throughout, even if a divisor loses the least prime. For
I(v)>2(1−1/P²) the loss in the log index lower bound is less than
2/P². The Euler correction and the prime sum on [P,X₀) are unchanged.
With a=log P, X₀=P²/28 and M,F from [bound232](bound232.md),
the margins a(M−F)>.006 and aM>1.58 lose less than .001 each,
since 2a/P²<2/P. Thus the first qualifying dyad exists and the
support from its left endpoint X carries mass >.005/a>8/P
(the ratio P/a increases). Removing a full prime power costs at
most one of the >X₀M′ support primes above or at X₀. Consequently

    log(v/q^j) > (1.57·1.74/28)P²−2a > .09P²

also when j=0. Here and below q denotes any prime and q^j its full
power in v. In particular 2Q³<v/P since 3T+log(2P)<.09P².

For h block primes, n=h−1 still exceeds both 20R² and
48+16T/log X, with R the ceiling of (2X)^(1/3). The primes exceed
R and are at most R³, as required by [Window229.cube](Window229.lean).
The reserved prime b gives disjoint proper digits bS in addition
to S. The span from S exceeds 2X>b, so the scaled shifts overlap.
The combined span exceeds 4X² and .003 times the initial sum.
The loss B<X³≤Q³ uses that a qualifying dyad contains a prime.

For an unused z≥4X² with u=v/z≥X, fix a crossing factor t before
choosing each product H of i primes from r≥n/2 available primes.
In the absent case H divides u and t divides z. In the present
case H divides z and t divides u. Thus (z/t)H or (z/H)t divides v,
respectively, even if in the second case t shares primes with H.
The choices of i in [bound232](bound232.md) ensure strict decrease
and 2≤i≤3+log Q/log X≤r/8. The images are distinct and each is
at least z/(2^(i+1)X). Their total exceeds 1000z by the cited
binomial estimate, so .003 of the accumulated mass pays z.
An image already among the starting digits is counted once.

For u<X, properness forces u≥P. The distinct digits v/s for
support primes s≥X are strictly smaller than z and already counted.
They give mass >8v/P. Subtracting 2B leaves span >7v/P>z.
This proves coverage through exhaustion without any excess test.
The resulting interval is nonempty since σ(v)−v>(1−2/P²)v>2B.
Both endpoints 0 and σ(v)−v occur as sums, so every spacing is
at most B, including in the two tails.

## Direct application to N and W

Apply coverage first to N. If E≥B then E lies in [B,N+E−B]
because N>B. Taking the complement would represent N. Hence
E<Q³ directly. For each p dividing N with full power p^k,
pD(N/p)=σ(N/p^k)−E>0 by the cofactor bound. Every proper
divisor divides some N/p, proving strict deficiency by monotonicity
of I. This derives the two necessary Run 232 conclusions using only
the coverage argument above.

For a near-perfect proper W take any prime q dividing N/W and
write W=Cq^j with q coprime to C. The geometric sum recurrence gives
qD(W)=σ(C)+D(Wq), including when q already divides W. The worst
case D(Wq)=−E still gives D(W)>exp(.09P²)/(2Q). Thus

    G*(W)/D(W) < 2 exp(4T−.09P²) < exp(−.089P²) < 1/(P−1).

For a minimal violation at h=P−1, W=1 is impossible. The
[spacing formula](chainaudit234.md) turns the violation into a
witnessing proper digit and gives [Minimal](Weighted220.lean) on
all smaller divisors. Deficiency makes the natural subtraction
agree with signed D. For each full power t^b the cofactor is odd,
coprime to t and has all nonunit divisors >h. Thus
[Full221.deletion](Full221.lean) gives t^(b+1)D(W)<2W, forcing
the near-perfect hypothesis and contradicting the ratio. Smaller
weights follow by monotonicity. The standalone claim uses the same
minimality at a fixed integer 2≤h<P, with deficiency inherited
from W. For any prime extension of index ≤2, qD(W)≥σ(C)≥C,
which yields the printed lower bound using D(W)<P Q_W³.
No upper bound on the extending prime is needed there.

## Finite comparison and scope

For c=qσ(q^j), multiplying the signed recurrence by σ(q^j)
gives (c+1)D(W)=2W+σ(q^j)D(Wq). In the last extension with
Y=t^(b+1), t distinct from q, write W=C₂t^b q^j. Then
YF/(2W)<tE/C₂<1 by σ(q^j)<2q^j and the two-prime deletion
estimate in [chainaudit234](chainaudit234.md). Omitted copies
of t cost at least Y and may be restored after taking the strict
sublevel set. For [Chain234.exclude](Chain234.lean) the room
inequality follows in both cases by bounding

    ((c+1)hB+F)/(2W) < (3Q P Q³+2Q³)/(2C) < 1.

Here c+1≤3q^(j+1) and C>exp(.09P²). The finite lemmas take
their arithmetic hypotheses as inputs. The main theorem does
not certify representation of E below B, nor exclude weird
numbers in the stated range.
