# Run 227 — Prime powers forced by the excess

Let N be odd abundant with least prime P tending to infinity,
n=ω(N) and E=σ(N)−2N. For every odd prime r<P dividing E,
r cannot divide σ(N). For each q^a exactly dividing N the exact
local test is

    q ≡ 1 mod r       requires r ∤ a+1,
    q ≢ 1 mod r       requires ord_r(q) ∤ a+1.

This follows by summing the geometric progression, multiplying by
q−1 only in the second case. These tests characterize avoidance
of r in σ(N), without asserting the full excess equation.

## A cubefree consequence, including large excesses

Every **cubefree odd weird N with 3 dividing E** satisfies

    n ≫ P^2.001.

This includes all cubefree solutions with 2≤E<P and 3|E, since
the only divisor below P is 1 and representing the excess is
equivalent by complementation to pseudoperfection. More generally,
for any fixed prime r≡1 modulo 3 dividing E, one gets
n≫_r P^(2+c_r) with some c_r>0. No bound on Q or E is needed
for weird inputs.

In fact if n≤P^2.001 for a cubefree odd weird number, then

    v₃(σ(N)) ≫ P^1.72.

For general exponents and 3|E at this rank, the escape requires
positive absolute reciprocal mass of primes q≡1 modulo 3 in
(P^1.72,P^2.001] with exponent at least four, congruent to 0
or 4 modulo 6. This assertion uses weirdness, automatic for
the tiny excess range.

### Reduction

At 3|E, primes q≡2 modulo 3 have even exponent, and those
congruent to 1 avoid a≡2 modulo 3. For cubefree N the former
therefore have exponent two and the latter exponent one.
There must be an odd number of the latter by reducing σ(N)/N
modulo 3. For general r≡1 modulo 3 use the two classes of
order three, which also exclude exponent two.

Suppose n≤P^b with b=2.001. Take V=N in the tiny case.
Otherwise use the first abundant full-power prefix and
[Run 221's structural reduction](audit221.md), preserving all
included exponents. More explicitly delete the last full power
of that prefix to start descent with index >2(1−1/Q₀), where
Q₀ is its largest prime. All proper prefixes are deficient since
perfect divisors and pseudoperfect abundant divisors would scale.
The descent needs only these prefix properties. Propagate full
powers until failure, or take the abundant prefix itself if its
excess is below the radius. The radius is O(n⁵) and at failure
D≪n times this radius. Thus in every case

    I(V)≥2−o(1),   log gcd(V,σ(V))=O(log P),   σ(V) | σ(N).

In particular no bounded-exponent hypothesis is needed here.

### Edges in a prescribed progression

Take a=1.72 and fix a union of reduced classes of fixed modulus
of prime density d. Use sources q in these classes in (P^a,P^b],
and receivers p|q+1 with max(P,√q)≤p≤q^(1−δ), with weight
log p/(q log q). By [the quantitative edge proof](audit221.md)
the total weight is at least

    κ_d − o(1),   κ_d = d(½ log(b/a) − M) − 8δ log(b/a)/(1−δ)²,
    M = 2∫_a^2 log(u/(2u−2)) du/u < 0.025336.

Indeed the main mass scales by d by Mertens in progressions.
For small p not dividing the fixed modulus f use CRT modulo fp
and Bombieri–Vinogradov up to x^(1/2−ε), then Brun–Titchmarsh
above it. The main and upper coefficients acquire the factor d
since φ(fp)=φ(f)(p−1) and log(x/(fp))=log(x/p)+O_f(1).
The finitely many p dividing f cost o(1), as do higher powers
by the unrestricted estimate. The very large factor subtraction
is left unrestricted. Incoming weight at p is ≤(C+o(1))/p with
C=2 log((1−a(1−δ)/b)/δ), and outgoing weight ≤(1+o(1))/q.

Let U be the reciprocal mass missing from V in [P,P^b] among
all primes. Since n≤P^b, the mass above P^b is o(1), by splitting
at P^b log P and using Mertens below that split. Thus U≤log(b/2)+o(1).
An edge with both endpoints present and odd source exponent forces
p|gcd(V,σ(V)), costing o(1) in total. Consequently the reciprocal
mass of present sources with **even** exponent is at least

    κ_d − (1+C) log(b/2) − o(1).

At d=1/2, δ=.009, b=2.001 this is positive. Indeed
.15<log(b/a)<.153, 8δ/(1−δ)²<.074, C<5.7, giving κ_d>.013
and (1+C)log(b/2)<.0034. Take the class 1 modulo 3. Every
cubefree even source contributes a factor 3 to σ(V), proving
the valuation assertion by counting sources. If 3|E, each even
source must instead have one of the higher exponents stated above.
For d=2/(r−1) first take δ sufficiently small for positivity at
b=2, then increase b slightly by continuity. Each even cubefree
source in the order-three classes contributes r, as required.

The argument also works with fixed exponent caps and several
excluded primes. It suffices that on one fixed reduced progression
the local tests together forbid every allowed positive even exponent.
For example if all odd primes through the cap plus one divide E,
use the class 1 modulo their product and any prime divisor of a+1
for each even a. The resulting power gain depends on the cap.

### Limit of the argument

At unrestricted exponents 3 alone allows exponent four on 1
modulo 3 and two on 2 modulo 3. Even global reduction modulo 3
and abundance can coexist at rank O(P²/log P). Take every prime
in [P,2P²] with those powers, changing one exponent four to six
if the number of fourth powers is even. The ratio σ(N)/N is
then −1 modulo 3, and Mertens gives log I(N)=log 2+
(log 2)/(2 log P)+O(1/log² P). This example has huge excess.
It shows why congruence and abundance alone do not prove the
arbitrary-exponent tiny-excess rank claim.

The [smooth-divisor argument](smooth227.md) supplies a different
constraint when log N≤CP², including for E=2. The [independent
replay](replay227.md) confirms the two arbitrary-exponent finite
exclusions. Neither settles arbitrary exponents asymptotically.
