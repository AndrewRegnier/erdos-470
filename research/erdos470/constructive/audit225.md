# Run 225 — Independent audit of the gap restart

**Verdict.** The [Run 224 gap trichotomy](run224.md) passes written
review. In fact it applies at the original offending digit b whenever
b>1, including a step of exactly one. This audit takes the published
analytic inputs and the earlier [edge estimate](audit221.md),
[covered-prefix descent](descent215.md) and [missing-target
bound](run214.md) as given. It does not formalize the asymptotics.

Let V be odd deficient of least prime P tending to infinity, and
minimal under divisibility for hG*(V)>D(V), with the same integer
2≤h≤P−1 used throughout the divisor lattice. Write n=ω(V),
Q=max supp(V), D(v)=2v−σ(v), I(v)=σ(v)/v and R(v)=σ(v)−v.
At an offending proper divisor b put g=b−∑_{d|V,d<b}d, so hg>D(V).
For squarefree V put β=161/80 and a=1.00001. Then n≫P^β and
at least one of the following holds.

1. n≫b^β, whence Q≫b^β log b.
2. min(log b,log Q)≫P^β log P.
3. log n>P^a/2 and min(log b,log Q)≥(1−o(1))P^a.

## Digits and a unit-step refinement

A prime V cannot violate the inequality since G*(V)=1 and D(V)=P−1.
Thus P is a proper digit and its step is P−1. It offends exactly
when D(V)<h(P−1). This means one **may choose** b=P and does not
require other witnesses to equal P. If b=1 offends, use P instead.

For b>1 and g≥2 take e=b−1. The total below b is too small to
attain e. When g=1 the same e is attained, but **e=b−3 is missing**.
Indeed every representation would use only digits below b, whose
total is b−1. The complementary digits among those below b would
sum to 2, impossible since just 1 lies below P. In both cases
e=b+O(1) tends to infinity, and e<b≤V/P. This avoids losing the
original scale of a large unit-step witness.

For each t^j exactly dividing V the hypotheses of
[Full221.deletion](Full221.lean) hold with C=V/t^j. In particular
h<t and every nonunit divisor of C exceeds h. Thus b<C and
D(V)/V<2/t^(j+1). Also D(V)<hg≤hb≤(P−1)b. In particular
I(V)=2−o(1) unconditionally. The digit inequality does not assume
that a deficient number is abundant or primitive abundant.

## Ambient rank and the low-index branch

For the ambient claim assume n≤P³. Descent on V itself gives a
near-perfect covered prefix with radius B≪n⁵. Propagate with this
radius until completion or failure. On completion the maximum
spacing is ≤B including the endpoint regions, so D(V)<hB. At
failure with current prefix m and next prime t≫m/B, saturation gives

    D(m)/m ≤ D(V)/V+2n/t < 2/t²+2n/t.

Indeed I(m)≥I(V)∏_{p|V/m}(1−1/p) since m contains full powers.
Thus D(m)≪nB and I(m)=2−o(1). Either way some near-perfect
squarefree prefix has log gcd(m,σ(m))=O(log P). The explicit
edge estimate gives n≫P^β. For n>P³ this is immediate.

Let M be the full part of V below log e, and δ=10^(−5).
If log I(M)<δ, the missing-target estimate bounds the reciprocal
mass on [log e,e] by o(1). The possible primes strictly between
e and b contribute O(1/b), even for the unit-step refinement.
Hence the part T supported at primes ≥b has log I(T)≥log 2−δ−o(1).
By multiplicativity gcd(T,σ(T)) divides D(V)<Pb≤b², so at most
one common prime is possible. Its incoming edge cost is O(1/b).
In the notation of [the audit](audit221.md), the omitted reciprocal
mass in [b,b^β] is therefore at least κ/(1+C)−o(1). The certified
surplus over log(β/2) is strictly above δ, leaving positive absolute
mass above b^β. This yields alternative 1, including the Q bound
by the prime number theorem.

## High-index branch

If log I(M)≥δ, use the first two prime crossings of log a and δ.
Their difference is fixed positive, and each prime contributes
O(1/P), so the crossings are distinct for large P. The
[restart proof](audit222.md) and [threshold argument](audit223.md)
give a prefix v with B≤log e, B=v^o(1), B≪n⁵ and
log I(v)≥log a−O(√(log P/P)). This implies
log v≥(1−o(1))P^a. Indeed saturation up to (1−ε)P^a for any
fixed 0<ε<1 gives log index at most
log a+log(1−ε)/(a log P)+o(1/log P), strictly too small.
The smallest primes maximize saturated index at fixed count,
and their log product is (1−ε+o(1))P^a. Let ε decrease to zero.

Propagation to V would cover e since e>B and e<V/P<R(V)−B.
The first failure m,t thus exists. Since e is missing also on m,
e>R(m)−B≫m. Failure gives Q≥t≫m/B. Consequently
min(log b,log Q)≥(1−o(1))P^a. This part works at arbitrary
exponents. If log n>P^a/2 we have alternative 3.

Otherwise nB/m=o(1) since B=m^o(1) and log m≥(1−o(1))P^a.
The saturation bound above gives I(m)=2−o(1) and
log gcd(m,σ(m))≤log D(m)≤6 log n+O(1)≪P^a. Common receivers
through P^a have reciprocal mass ≤log a+o(1), and those above
cost O(1/log P) by the log gcd bound. In the squarefree edge
inequality the debit after division by 1+C is therefore at most
C log a/(1+C)+o(1)<δ for sufficiently large P. The same strict
surplus yields ω(m)≫P^β, hence log m≫P^β log P. This gives
alternative 2. The proof does not infer exponential rank from a
large prime, and for b=P the restart hypothesis is unavailable.
