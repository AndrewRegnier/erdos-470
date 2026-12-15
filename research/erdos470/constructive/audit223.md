# Run 223 — Tail-count audit and a squarefree alternative without primitivity

Write P,Q for the least and greatest prime factors of N, n=ω(N),
E=σ(N)−2N, I(v)=σ(v)/v, D(v)=2v−σ(v) and R(v)=σ(v)−v.
All limits are as P tends to infinity. This is a written review of
[Run 222](run222.md) and a further deduction using its reviewed inputs.

## Review of the old-fringe counts

The counts pass under the stated assumptions. Let N be primitive
odd weird. Write M for the full part below log E. Fix
0<δ<log 2 with log I(M)≥δ. At the first failure of the
[restarted window](audit222.md) let m be the current prefix and
k the number of remaining distinct primes. Then m≪δ E, so
ω(m)≤log m/log P=Oδ(log E). The original [Run 215](descent215.md)
stopping block of h primes in [Y,2Y) satisfies h≫√(Y log Y) and
B_old≪Y³/h≪h⁵. Neither block containment nor equality of the
two windows is needed. If E<B_old then

    k=n−ω(m) ≥ h−Oδ(log E) ≫ E^(1/5).

In fact Y≥h, so h²≫Y log h and B_old≪h⁵/(log h)³.
Hence k≫E^(1/5)(log E)^(3/5). Also the full geometric
saturation on [P,log E) and Mertens with the classical prime
number theorem error give

    δ ≤ log(log log E/log P)+o(1/log P).

This yields log E≥(1−o(1))P^exp(δ) and
log k≥(1/5−o(1))P^exp(δ). Neither estimate assumes squarefreeness.

If Δ=log(2/I(M)) is bounded below by a positive constant, then
[the missing-target estimate](run214.md) shows that the primes
above E carry reciprocal mass ≥Δ−o(1). At most one is in m.
For any fixed sufficiently small ε>0, k≤E^(exp(Δ)−ε) would
make the mass beyond E^(exp(Δ)−ε/2) negligible. Mertens between
E and that endpoint gives ≤log(exp(Δ)−ε/2)+o(1), strictly
too small since exp(Δ)≤2. This verifies the additional tail bound.

In the squarefree escape case of [Run 217](run217.md) the
[restart audit](audit222.md) supplies D(m)≤100(1+log k).
Here m is composite and D(m)≡2 modulo 4, so D=1 is impossible.
If log k≤P³ then D(m)≪P³. The retained descent block makes
m larger than every fixed power of P, so I(m)=2−o(1) and
log gcd(m,σ(m))=O(log P). [The explicit rank proof](audit221.md)
now gives log m≫P^(161/80) log P. Since m≪δ E and
k≫E^(1/5), the same bound holds for log k. If log k>P³
it holds immediately. This last claim pertains to the stated
escape case, not to all large tails.

## New alternative for the original squarefree input

Set b=161/80, δ=10^(-5), a=1+δ, X=max(P,E). For every odd
squarefree weird N, without primitivity, one has n≫P^b by
[Run 221](audit221.md). In addition, at least one of these holds.

1. n≫X^b, whence Q≫X^b log X.
2. min(log E,log Q)≫P^b log P.
3. log n>P^a/2 and min(log E,log Q)≥(1−o(1))P^a.

The third possibility in particular implies the weaker exponent
1.000004. The bounds use the actual E and Q of N. They do not
substitute the excess of a smaller abundant divisor.

**Low index.** If log I(M)<δ, the part T on primes above E has
log I(T)≥log 2−δ−o(1) by [Run 214](run214.md) when E≥P.
For E<P take T=N. In both cases gcd(T,σ(T))=1, since any
common prime divides E and exceeds it. The [edge proof](audit221.md)
at X gives omitted reciprocal mass at least κ/(1+C)−o(1) in
[X,X^b]. The strict certified surplus
κ/(1+C)−log(b/2)>10^(-5) absorbs δ, giving positive mass
above X^b and assertion 1.

**High index.** Otherwise choose the first prime crossings z,y
of cumulative log index log a and δ respectively. Their thresholds
have a fixed positive difference δ−log(1+δ), so z<y<log E
eventually. Both occur strictly before the first abundant prefix A.
Apply the [restart proof](audit222.md) with log a in place of
δ/2. If z≤3 log y descend from z, otherwise descend from y.
In the latter case the retained mass in [z,y] is at least
δ−log a−o(1), still sufficient to fill down to y. This gives a
proper prefix v of A with

    log I(v)≥log a−O(√(log P/P)),   B≤log E,   B=v^o(1),   B≪n⁵.

The radius bound by n⁵ follows from the same block estimate as
above. One also has log v≥(1−o(1))P^a. Indeed for any fixed
0<ε<1, saturation up to W=(1−ε)P^a gives at most

    log(log W/log P)+o(1/log P)
       = log a + log(1−ε)/(a log P)+o(1/log P).

Thus v has more prime factors than the number of primes in [P,W],
since the smallest available primes maximize the saturation for
a given count. Their log product is (1+o(1))W by the prime number
theorem. Let ε decrease to zero.

Every abundant divisor of N is weird by scaling, and no divisor
is perfect. Propagate the covered interval with radius B until
the first failure, using the next prime t whenever tB≤R(m)−2B+1.
This step requires only the covered interval and tR(m)≥m, since
the translates by scaled proper sums overlap and then the top
digit m fits. The index lower bound ensures the second inequality.
If A=N, completion would cover E≥B. If A<N and the insertion
into A succeeds, the next insertion into Aq must fail. Indeed

    E(Aq)=q E(A)+σ(A)>A>B

for the next prime q, and the resulting interval would represent
E(Aq), contradicting weirdness of Aq. Consequently a failure
occurs at some m≤A, with next prime t and

    Q≥t≫m/B,   E>R(m)−B≫m,   0<|D(m)|≪nB.

For the E bound use the m-window itself, since every proper
m-digit is a proper N-digit. For m<A use geometric saturation
to get D(m)<2mn/t. For m=A the window and weirdness of A imply
0<E(A)<B. This signed case is why an unqualified application of
primitive deletion to N would be unnecessary and unjustified.

Thus min(log E,log Q)≥(1−o(1))P^a. If log n>P^a/2 we have
assertion 3. Otherwise nB/m=o(1) by B=m^o(1) and the lower
bound on log m. Therefore I(m)=2+o(1), and

    log gcd(m,σ(m)) ≤ log |D(m)| ≤ 6 log n+O(1) ≪ P^a.

In [the edge proof](audit221.md) common receivers now have total
reciprocal mass at most log a+o(1). Those through P^a cost at most
log a+o(1) by Mertens, and larger ones cost O(1/log P) by the
last gcd bound. Thus the omitted mass U in [P,P^b] obeys

    κ ≤ (1+C)U + C log a + o(1).

Because log a<δ and the certified surplus exceeds δ, positive
absolute reciprocal mass must remain above P^b in m. Hence
log m≫P^b log P, proving assertion 2.

This alternative leaves large-excess examples open. In particular,
the reviewed lower bound on the restarted k above concerns the old
primitive fringe. It cannot be transferred by scaling excesses.
