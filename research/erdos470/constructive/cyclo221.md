# Run 221 — Primitive abundance at near-minimal rank without a single collision

The following obstruction concerns **arbitrary exponents**. Let P,Q
denote the extreme prime factors, write n=ω(N), I(N)=σ(N)/N and
E=σ(N)−2N. There are odd primitive abundant N with P tending to
infinity satisfying all of

    Q=P^(2+o(1)),   n=P^(2+o(1)),   gcd(N,σ(N))=1,
    log(E/N)=−(3/(10 log 2)+o(1)) log P log log P.

Both the odd-exponent and even-exponent prime sets have reciprocal
mass bounded below by absolute positive constants. All exponents
are either 1 or d−1 for a common prime d≍log log P. The simultaneous
floor tests in [Run 213](Rigid213.lean) hold at every prime, yet
E>Q. In fact these numbers are pseudoperfect by [Run 214](run214.md),
result 3, since the first dyad is dense and E exceeds every fixed power
of P. Thus even adding primitivity, simultaneous floors and the
displayed relative precision to a cyclotomic gcd argument cannot by
itself force n≫P^(2+c) for an absolute c>0. The small absolute
excess or small absolute deficiency of a prefix in [Run 220](run220.md)
is a crucial additional hypothesis. No counterexample to its proposed
arbitrary-exponent extension is constructed.

## Blocking every cyclotomic edge

Start with an integer parameter Y tending to infinity. Choose an odd
prime d between (log log Y)/100 and (log log Y)/50 by Bertrand.
Use only primes q≥Y with q≢1 mod d. The default exponent is d−1.
Every prime divisor p of

    σ(q^(d−1)) = Φ_d(q) = 1+q+⋯+q^(d−1)

is either d or 1 modulo d. Indeed q mod p is a unit of order dividing
d. Order one forces p=d and order d forces d|p−1. Neither type
is a permitted support prime. When every prime factor of q+1 is
strictly below Y we may instead use exponent one. This assignment
preserves gcd(N,σ(N))=1 for every subset of the permitted primes.
The index contribution from any permitted prime is log I(q^a)=
1/q+O(1/q²), uniformly for a≥1.

Put α=1−1/(d−1). By Siegel–Walfisz and partial summation the
permitted reciprocal mass from Y through Y^s for 1≤s≤3 is
α log s+o(1/log Y), uniformly. The same error scale suffices on
fixed-ratio subintervals there. The modulus d is smaller than
log Y, and the standard Siegel–Walfisz error with a fixed logarithmic
power saving of at least four suffices. In particular P, the first
permitted prime, is asymptotic to Y.

## Positive linear mass and a source of switches

Set X=Y^(6/5). On each dyad (x/2,x] contained in [Y^(11/10),2X],
there are ≫x/log x permitted primes q with q+1 supported below Y.
Indeed count prime divisors ℓ of q+1 in [x^0.25,x^0.35].
Bombieri–Vinogradov at x and x/2 gives the number of pairs as

    (Li(x)−Li(x/2)) ∑_{ℓ} 1/(ℓ−1) + o(x/log x)
        ∼ x log(0.35/0.25)/(2 log x).

Each q contributes at most four pairs. Excluding q≡1 mod d
loses only o(x/log x) primes by Siegel–Walfisz. Both ℓ and
(q+1)/ℓ≤(x+1)/x^0.25 are below Y. Summing disjoint dyads
through X gives positive absolute reciprocal mass, and we assign
all such q exponent one. In (X,2X] take just the selected switching
vertices below, each with exponent one. Outside these intervals
use the default even exponent. The interval [Y,Y^(11/10)) alone
supplies positive even-exponent mass.

## Choosing the crossing

Use the disjoint prime cubes of [Run 214](cubes214.md) on the
permitted linear primes in (X,2X]. The proof there uses only an
initial count ≫X/log X. For clarity, in its greedy removal step
replace the fixed fraction 1/8 by a sufficiently small fixed
fraction of the counting constant above. The initial bin density
is then c₀/log X for an absolute c₀>0. The successive density
bound ρ↦ρ²/8 and the estimates for steps and increments are
unchanged in their exponents. With

    J=⌊log log X/(2 log 2)⌋,    τ=X^(−J/2),

each j=1,…,J has X^(1−o(1)) disjoint cubes, and switching a
cube from its odd to even vertices increases log I by
X^(−1−j/2+o(1)) uniformly. These increments use only
log(1+1/q), exactly the function from Run 214.

Take every permitted prime below X and the odd vertices of every
cube. The index is below 2 since even saturation through 2X gives
6/5+o(1). Now append permitted primes above 2X, in order, up to
the last one before overshooting log 2+τ in log index. Such a
crossing exists by Y³, since even omitting (X,2X] entirely costs
O(1/log Y), and α log 3 tends to log 3. The remaining deficit
is O(1/X). For j=1,…,J make successive j-cube switches until
just before exceeding that deficit. The total supply at each stage
is X^(−j/2+o(1)), larger than the incoming deficit. The final
deficit is ≤X^(−1−J/2+o(1))=o(τ). Thus E/N=2τ(1+o(1)).
Since the cube interval costs O(1/log Y) in log index,

    α log(log Q/log Y) = log 2 + O(1/log Y).

This gives Q=P^(2+o(1)) and n=P^(2+o(1)) by the prime number
theorem for the permitted set. The stated coefficient of the
relative precision follows from log X∼(6/5) log P.

Any single prime deletion from an exact power q^a reduces the index
by the factor 1+q^(−a)/I(q^(a−1))≥1+Q^(−d)/2.
Since d≤(log log Y)/50 and Q≤Y³, we have τ=o(Q^(−d)).
This proves primitivity. Also (q+2)q^a E/N=o(1) for every q,
which gives the simultaneous floor hypotheses. The many primes
below X imply log N≫Y and hence E exceeds every fixed power of P.

## Scope of the obstruction

For exponent two alone the receiving primes of Φ₃(q) are 3 or
1 modulo 3. The above deletion would cost about half the available
prime mass. It cannot settle that fixed-exponent problem. The
direct progression argument for q²+q+1 would count prime inputs q
in the two order-three classes modulo each receiving prime p.
At q≤P² the target p≥P lies beyond the usual Bombieri–Vinogradov
range for q. For q+1 [Run 215](cubes215.md) overcomes that issue
by log-factor accounting and a cofactor sieve. Here Φ₃(q) has
size comparable to q², so the unpaid log mass may go to primes
larger than q and even outside the support. This is a limitation
of that argument, not a claim that the fixed-exponent case is
impossible. The construction above needs d growing and bypasses
any question about the size distribution of factors of Φ_d.

This is a written analytic construction using the stated classical
inputs and the Run 214 cube estimates. No numerical searches are
needed.
