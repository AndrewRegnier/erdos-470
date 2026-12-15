# Run 237 — Independent audit of Run 236

**Pass** for [Run 236](run236.md), the [band tests](bands236.md)
and the [support examples](early236.md). This is a written review.
I used the [reciprocal-prime estimate](threshold230.md), the
[exchange check](audit235.md) and the [Run 235 audit](audit236.md).
I did not run computations or rebuild Lean.

## The larger ceiling and the first prefix

Keep P and a fixed even on removing P. The index loss at 2−2.01/a
costs at most 1.005/(1−1.005/12.99)<1.1 after multiplication by a.
The resulting tail coefficient above or at X₀ exceeds
log(28)/2−.0771−1.1>.48. Removing a full power loses at most
one tail prime, leaving log size greater than
(.48·1.74/28)P²−2a>.029P². At U=P²/2000 the two rejection
coefficients sum to less than .133+.448/1.74<.391. The remainder
.089/a exceeds 8/P by monotonicity of P/a. The reserved prime
costs one count, absorbed by .01X^(2/3)>49, so both the block
count and the exchange degree bound hold. For a real left endpoint
X use the integer radius c plus the residue pool mass as in the
Run 235 audit. For v/z<X the complements v/s with s≥X are
strictly earlier, and 3U+log(2P)<.029P² gives 2B<v/P.

Writing w=Cq^j, the inequality 2a/P<.01 places C in this coverage
range whenever I(w)≥H. The scaled gap divided by w is bounded by
exp(4U−.029P²)<1/4, the old span exceeds w/2 even at B=exp(3U),
and q(I(C)−1)>1 pays the old top. This includes j=0 and insertions
in arbitrary order. Removing the entire greatest prime power from N
leaves index above 2(1−1/Q)>H, so the crossing prefix is proper.
Its radius is below q₀³. At N, R(N)=N+E and N>B, so coverage forces
E<B. For each full prime power the identity qD(N/q)=σ(C)−E
uses the cofactor of that entire power. Here (q+2)E<2 exp(4U)<2C,
giving both positive deficiency and the hypothesis of
[Rigid213.rigid](Rigid213.lean). Index monotonicity gives primitivity.

## Targeting E on the prefix

At Z=P²/512 the initial coefficient exceeds
log(512)/2−.0771−1.1>1.94. At the minimum P, Z>720³ and
log Z>1.51a. The first cost is below
52/(720·.206)+.16384/1.51<.46 since a/P^(2/3) decreases and
a/log Z decreases. The remaining cuts in the Run 235 audit use
only e=log E≥100a log a and log q₀≤e/(1−1/(2a)) for the upper
endpoint. Their coefficient is below .53+.446<.99, leaving
more than .49/a. Equality at X=E^(1/3) belongs to the small
block case. The open middle cut leaves both boundary points
usable, and the dense upper cutoff gives L≤.3E. In the lower
dense range B≤.225E and X>90(log X)^4. The scaled cases have
B<X³≤q₀³ and exchange factor at least 3.99²·720/128>10.
The log size of m pays the final digits. The unscaled case
represents E by proper divisors of m, hence of N, regardless of
the sign of D(m). In the scaled cases propagate to N before
testing E. Equality log q₀=100a log a gives E<q₀ by strictness.

For a≥110, log q₀≤P and E≥q₀^.8 give e≥.8a. The
[Run 231](threshold231.md) retained mass is greater than
log 2−1/(P−1)−.0394−.3977−.1943−.0343−1.1/a>.017.
Its dyads use retained primes. After reserving one, the bounds
n≥.99X^.94 and n≥40P/log X−1 give n/16≥3+P/log X
by splitting at P/log X=5. For X≤E^.435, the radius
450X^2.12 bounds B from above and is below both X³ and E.
For m/z<X the earlier complements give >.017m, enough since
z≤m/P and 2B<m/P. Thus no assumption E≤.01m is needed.
The other range directly represents E. This proves the stronger
.8 exponent here. For log q₀>P the desired power dominates
exp(100a log a) since exp(a)/(a log a) increases for a≥110.

## Arbitrary greatest prime

For fresh q the successive test gives the overlap inequality for
every copy directly. In fact for j≥0,

    q^(j+1)B ≤ q^j R(w) − q^j(2B−1)
             ≤ R(wq^j) − (2B−1).

Here B≥1 and R(wq^j)≥q^j R(w). The scaled digits use the same
base w through the group. The condition qR(w)>w scales by q^j
as well. This also proves the iteration for the deficient band
seeds below. Beyond m₀ the high index and 2B<w/P imply
R(w)−2B>w/2. A first failure requires q>w/(2B), whose logarithm
exceeds (.029−3/100000)P²−log 2>.027P². Each target radius
obeys this same size bound, though beyond the guarantee its own
test must pass. If w is already abundant, a successful fresh step
would give excess qE(w)+σ(w)>B and a semiperfect divisor of N.
There is no unconditional conclusion at an arbitrary failed step.

## Band seeds and examples

For n=⌈6P^(2/3)⌉, R=P/n, the bound n≥216R² follows by cubing.
The estimate log P≤1.04R follows from P^(1/3)>76 at 440000
and monotonicity of (log P)/P^(1/3). With R>12 the trade count
divided by R² is bounded by

    8.32+4/.49+(8+1.04+4/.49)/12+3/144 < 19.

This spends fewer than 38R² primes before the pool of at most
2R, leaving the required reserve. The integer loss satisfies
L/(nP)<(38+4/12)/216<.18. Thus L<P² and span exceeds .64
of the mass. Scaling by the extra prime gives B<P³. Alternatively
each second-band prime fits immediately and the added mass is at
least 5P². All unused z≥4P² have m/z≥P, so the exchanges cover
them with factor n²/(128P)≥36P^(1/3)/128>20, including repeated
factors. The seed satisfies qR(w)/w≥n/2 throughout. Since
Q+2≤2Q, the sufficient cap follows from m≥P^n and
n−5P^(2/3)≥6 in the first range, or m≥P^(3P/2) in the second.

In both squarefree examples deletion of the greatest prime gives
the maximal proper index, with equality to two excluded by parity
of the divisor sum modulo four for at least two primes. In the
first example the gap up to s excludes every smaller nonnegative
radius, including P+1. In the second, the pre-tail log index is
log 2−c/a+O(a^−2), c=log(28)/2>1. Thus the two tail log-index
increments are c/a and (c−1)/a up to O(a^−2), giving the stated
ratios after exponentiation. In particular Q/Y tends to infinity.
The first complete grid dyad above Y lies below Q and has reciprocal
mass asymptotic to log 2/log X, enough for both count terms.
The examples establish limitations on coverage, with no assertion
of weirdness. Finally the dense sufficient test has X<X₀, so
the global complementary digits remain earlier, and the coefficient
90(3/2)^4/30²<1 gives the strict cubic loss.
