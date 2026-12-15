# Run 222 — Review of the logarithmic restart and its use at failed jumps

**Verdict.** The [Run 221 restart](run221.md) passes written review.
The logarithmic radius and its propagation use no exponent restriction.
The high-rank alternative uses squarefreeness. Care is needed with
the starting index in [Run 217](run217.md). The following argument
supplies the needed near-perfect index precisely in its escape case.

Write I(v)=σ(v)/v, R(v)=σ(v)−v, D(v)=2v−σ(v), E=σ(N)−2N.
Take N primitive odd weird, least prime P tending to infinity, and
M the full part supported below log E. For any fixed 0<δ<log 2
with log I(M)≥δ there is a covered proper prefix with radius B≤log E.
All constants below may depend on δ.

## Checking the radius

The first primes z,y reaching cumulative log indices δ/2,δ satisfy
P≤z≤y<log E. Each full prime power contributes 1/p+O(1/p²),
uniformly, so both prefixes are proper and these crossings overshoot
by O(1/P). The [descent proof](descent215.md) starting at either
prefix loses O(√(log P/P)) in log index. This follows by summing
backward over successive squarings of the lower bound on the last
retained prime. Even an empty last move costs at most another
O(√(log P/P)), so termination at a nonempty prefix follows from
δ/2>0. Its radius is a subpower and is O(w^(5/2)) when starting
through prime w, by the selected block bound.

If z≤3 log y use w=z. The radius is o(y). Otherwise use w=y
and call the resulting prefix v and radius B₀. If B₀>y then
log B₀<3 log y<z. Since log I(v)≥δ−o(1) and the entire index
contribution below z is less than δ/2, the retained primes in [z,y]
have reciprocal mass at least δ/2−o(1). For **each** integer
y≤e≤B₀ they lie in [log e,e]. A missing e on v would contradict
[Run 214, (1)](run214.md) uniformly, as its upper bound tends to
zero even at y. The complementary proper sums against R(v) supply
the other endpoint interval. Taking B=min(y,B₀) leaves a subpower
radius. This proves the restart. The argument works at any smaller
cutoff supplying the same fixed log index. It does not presume that
log E is itself a missing integer.

When log I(M)<10^(-6) on squarefree inputs, set X=max(P,E). The part
T on primes >E has log index ≥log 2−10^(-6)−o(1) by Run 214 if E≥P,
and is N if E<P. A common prime of T and σ(T) divides E and exceeds
E, impossible. Thus the [Run 221 edge bound](audit221.md) applies
at X with zero common-prime cost. Its certified surplus above
log((161/80)/2) exceeds 10^(-5), so the lost 10^(-6) is harmless.
This verifies n≫X^(161/80) in the other branch.

## Checking the failure chain

Propagate with fixed B while pB≤R(m)−2B+1, adjoining the next full
prime power. The endpoint spacing is ≤B and pR(m)≥m eventually
since R(m)/m is bounded below. Full propagation would cover E as
E>B and N>B. At first failure with k remaining distinct primes,

    p ≫ m/B,    E>R(m)−B ≫ m,    0<D(m)<2mk/p ≪ kB.

The second inequality uses the covered interval of m and the last
uses geometric saturation of the remaining prime factors. In
particular B=m^o(1) and D=o(m) whenever k=o(m/B). Thus for
squarefree inputs the [one-prime exclusion](descent215.md) and
[Run 218 two-prime implication](run218.md) apply unchanged. The
prefix is composite since its index is bounded away from one,
so D≡2 modulo 4. The [short-tail argument](run220.md) applies
under k<P, forcing a violation of (P−1)G*≤D in a proper prefix.
Its minimal divisor obeys [Full221.deletion](Full221.lean) at
the original fixed h=P−1.

For unbounded k one cannot assume D=o(m) just from the restart.
However primitive deletion of the largest prime Q gives E/N<2/Q.
Consequently

    λ=(E/N)m²/(BD) ≪ m/D.

Along any sequence violating the uniform alternative of Run 217
one must have λ→∞ after taking a subsequence, hence D=o(m)
and H=R(m)−2B∼m. All starting estimates for its pooled and residue
proofs are now available. Therefore the same relative fringe and
escape bounds hold after restart, with constants depending on δ.

## A tail count from the mass deficit

Put Δ=log(2/I(M)). Since m≪E and E tends to infinity, m contains at
most one prime above E. Run 214 gives

    ∑_{q|N prime, q>E} 1/q ≥ Δ−O(1/log log E).

Indeed subtract the contribution of M and the primes in [log E,E]
from log I(N)>log 2, using the uniform index expansion above.
It follows that

    k+1 ≥ E(Δ−O(1/log log E)).

In particular k=O(E/log log E) forces 2−I(M)=O(1/log log E).
For Δ bounded below by a positive constant the tail has ≫E primes.
These conclusions leave the near-perfect low prefix possible.

This review concerns the restart and its interfaces. It does not
certify the two separate collision constructions in Run 221.
