# Run 228 — Written audit of the two Run 227 arguments

Both [the excess sieve](sieve227.md) and [the smooth-divisor
bound](smooth227.md) pass review. The estimates are asymptotic.
I use the Run 215 window lemma and the unrestricted large-factor
estimate in [Run 221](audit221.md) as inputs. No numerical search
or finite replay is part of this audit.

## Retaining exponents in the sieve

Let T be the first abundant prefix in increasing prime order,
appending whole prime powers of N. A representation for any
divisor scales to one for N using distinct proper divisors.
Thus T is weird and earlier prefixes are deficient. Deleting its
last prime power Q₀^a gives an index above 2(1−1/Q₀) by the
strict geometric-series bound. This is enough for the
[descent](descent215.md). In particular one need not minimize
over divisors that could lower an exponent. The descent gives a
prefix m with index 2−o(1) and proper window of radius B≪n⁵,
with B=o(m). If the excess of T is below B, use T. Otherwise
successful propagation to T would cover that excess, since the
proper total exceeds the excess by T. At first failure to add
p^a one has p≫m/B at the then current prefix m, whose proper
total is (1−o(1))m. Bounding the remaining index by the Euler
product gives

    0 < 2m−σ(m) < 2m ∑_{t|T/m prime} 1/t ≪ nB.

Only completed powers are retained. In either case the selected V
satisfies σ(V)|σ(N), and its gcd with σ(V) divides a nonzero
integer of absolute value O(n⁶). The tiny case V=N follows
directly from the excess bound. For n≤P^b with b fixed this
leaves O_b(1) common prime factors, each ≥P.

Write L=log(b/a), a=1.72. In the small-factor calculation for
a union of classes modulo f, each prime p coprime to f gives
dφ(f) reduced classes modulo fp. The weighted BV error is bounded
by O_f(log x) times the sum of maximal errors over moduli up to
f x^(1/2−ε), admissible for fixed ε. Brun–Titchmarsh on the rest
through x^β costs a factor d times the unrestricted coefficient
in the limit since log(x/p)≥(1−β)log x. A fixed p|f contributes
O_f(1/log P) after weighting. Thus the small-factor subtraction
is d(L/2+M)+o(1) after partition and passage to the limit.
The very large factor deduction remains unrestricted.

The reciprocal tail above P^b is o(1) since its first part up to
P^b log P costs O_b(log log P/log P), and the rest costs at most
1/log P. Hence missing reciprocal mass U≤log(b/2)+o(1). Outgoing
edges from missing primes cost at most U+o(1), incoming edges at
missing primes at most CU+o(1). For a present odd-exponent source
q, q+1 divides σ(q^a(q)), so present receivers belong to the
bounded common-prime set and cost o(1) in total. This proves the
claimed lower bound for present even-exponent reciprocal mass.
At b=2.001, d=1/2 the displayed roundings give a net margin above

    .15/4 − .025336/2 − .074·.153 − 6.7·.0005 > .010.

Here C<5.7 also follows by monotonicity in b from Run 221.
The source count is therefore ≫P^1.72. For cubefree inputs
each counted source in class 1 modulo 3 contributes a factor
3, with multiplicities adding irrespective of shared receivers.
For 3|E and P>3 this is impossible since σ(N)≡2N modulo 3.
At general exponents the allowed positive even residues are 0
and 4 modulo 6. The parity check in the cubefree case follows
from local indices −1 for class 1 and 1 for class 2 modulo 3.
For fixed r≡1 modulo 3 the two order-three classes force r
at exponent two. At b=2 the missing cost vanishes for each
fixed δ, and L/2>M, so choosing δ before increasing b works
even at small fixed positive density.

## Smooth mass without an exponent cap

Put X=P²/log P. Taking K so C/K<log(2)/4 leaves reciprocal
mass ≥log(2)/(2 log P) in J for large P. Thus at least
αX support primes lie there for α=log(2)/8. At most αX/2
have exponent greater than 2C/α. Choosing one prime divisor
of each remaining exponent plus one gives a common label d on
≥cX sources by finite pigeonhole. The constants may be chosen
uniformly over this finite list.

For ℓ in H put h_ℓ=(d−1)/(ℓ−1). The mean parameter λ is their
sum. Each hit on S consumes at least one valuation unit, and
1/ℓ≤h_ℓ, so the sum of Z over S is ≤λ|S|/2. For the ambient
prime interval, expansion gives

    ∑ (Z−λ)² = (Li(KP²)−Li(P²/4)) ∑ h_ℓ(1−h_ℓ) + o(X).

An endpoint convention changes this negligibly. The off-diagonal
CRT moduli occur twice, each with boundedly many classes, while
singleton errors have coefficient 1−2λ and the prime-count error
has coefficient λ². BV absorbs these logarithmic losses because
2γ<1. Its maximal-error bound allows H to depend on N. Cauchy
gives cλ²/4≪_C λ+o(1). Thus H costs bounded reciprocal mass.
The entire progression in [P^η,P^γ] has reciprocal mass
log(γ/η)/(d−1)+o(1), so fixed small η leaves ≥1 outside H.
These primes contribute at least cηP²/2 to log W. For the
square-root cutoff use any fixed smaller γ internally.

For the weighted extension put Y=P^b log³ P. At every x≥Y the
product moduli are admissible since 2γ<b/2. The cumulative BV
errors O(x/log^D x) integrate against dx/x² to o(1) for D>1,
including negligible boundary terms. The main variance is
O_A(λ) by Mertens. On the selected label set of reciprocal mass
ν bounded below, the hit sum with weights 1/q is ≤λ/log³ P.
Weighted Cauchy therefore gives νλ²/4≪_A λ+o(1) eventually.
The same progression argument yields ≫P^b log P. For polynomial
rank and bounded exponents the available mass is ≥log(2/b)−o(1)
when b<2. This calculation supplies no positive share at b>2.

## Scope of the examples

In both examples replacing the geometric factors by Euler factors
changes log index by O(1/P), so the stated positive second-order
term at endpoint 2P² suffices. In the sieve example each fourth
power in class 1 contributes −1 modulo 3 to the index, and a
sixth power contributes 1. The parity adjustment works. In the
smooth example the two exponent-one primes give N≡1 modulo 4
and exactly two factors of 2 in σ(N). Each other local sum is
odd and has prime factors ≥d>P⁴ by the order test, even with
support extended to P³. The two small local sums have all prime
factors below P since their halves are below P. This verifies
coprimality and log W=O(log P). Neither example meets the
tiny-excess equation. The smooth estimate for E=2 is a necessary
condition on N+1 and gives no contradiction by itself.
