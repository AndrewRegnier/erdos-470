# Run 223 — Large linear parts can hide every small character obstruction

Write V=L s², with L and s coprime squarefree, and F=σ(V)−2V.
The character relevant to a receiver ℓ is attached to −2FL, since
(2Ls)²≡−2FL modulo every divisor ℓ of σ(V). Dropping L can give
incorrect signs even on actual deficient and abundant crossings.

## An unconditional obstruction to local tests

For every sufficiently large prime P and **any** integer M divisible
by every prime below P, with no prime factor ≥P, there is an odd
cubefree primitive abundant V of least prime P such that

    gcd(V,σ(V))=1,    F≡2 mod M,    F>Q=max{q prime dividing V}.

Both exponent classes have reciprocal mass bounded below by positive
absolute constants. L can be forced larger than any prescribed bound.
Every odd prime ℓ<P divides σ(V), and **even replacing F by 2**,
the residue −4L is a nonzero square at every such ℓ. M may include
arbitrarily high powers of 2. There is no bound of order P^(2+o(1))
on the rank of this construction. It does not realize F=2 or settle
weirdness.

Take s to be P times all primes q in (P,P^1.05] that are 2 modulo
3 and satisfy P∤Φ₃(q). The last exclusion loses o(1) reciprocal
mass since there are at most two residue classes modulo P.
The reciprocal mass tends to (log 1.05)/2 by Mertens in progressions.
There is no common prime of s and σ(s²), since every prime divisor
of Φ₃(q) is 3 or 1 modulo 3. Append two distinct increasing linear
primes q₁,q₂ with

    q₁≡−1 mod M,    q₂≡s^(−2) mod M.

At each step choose the new prime larger than all earlier σ factors
and 3P^2.1, avoiding −1 modulo all earlier support primes. This is
possible by CRT and Dirichlet since these primes are coprime to M.
The common divisor stays one. The index is still bounded away from
two. Every further linear prime will be 1 modulo M, hence V≡−1 mod M
and M divides σ(V) from now on.

Here is a way to reach abundance without any subsequent common-prime
collision. At a fixed deficient prefix let A be the set of all prior
support primes. Among reduced classes modulo M times the product of A,
require q≡1 modulo M and q≢−1 modulo each p∈A. The permitted fraction
is

    ρ = (1/φ(M)) ∏_{p∈A}(1−1/(p−1)) ≫ 1/φ(M).

Indeed ∑_{p∈A}1/p≤log 2+O(1/P) by deficiency. Freeze this modulus.
Choose x arbitrarily large relative to the prefix and use dyads
(y/2,y] in [x,x^1.1]. In each dyad there are ≫ρ y/log y permitted
primes q for which every prime divisor of q+1 is below x. To verify
this, count prime divisors j in [y^0.2,y^0.3] of q+1. For large x
these are coprime to the frozen modulus. Bombieri–Vinogradov at y
and y/2 for moduli j times that modulus gives the pair count

    (ρ log(0.3/0.2)+o(1)) (Li(y)−Li(y/2)).

The number of frozen classes is fixed before x tends to infinity,
so the error can be made small relative to ρ. Each q accounts for
at most five pairs. Both j and (q+1)/j are below x. This proves
the assertion with an absolute implied constant. Consequently the
batch has no internal collisions, and taking x larger than earlier
σ factors ensures no backward ones. The full batch has reciprocal
mass ≫ρ by summing the disjoint dyads.

Keep every second prime in the sorted batch, stopping at first
abundance. Halving costs at most half the reciprocal mass plus
O(1/x), by the alternating sum bound. Repeat with fresh batches
if necessary. Each completed batch increases log index by at least
a fixed positive multiple of 1/φ(M), so the process stops after
finitely many batches. No intermediate prefix can be perfect by
the gcd condition. In each batch x may be chosen so large relative
to the initial index deficit that at least four primes are necessary
to cross. Replace the crossing prime q by its immediately preceding
skipped prime Q. It exceeds the previous retained prime. For the
prefix C immediately before crossing, the new excess is

    F=σ(C)−QD(C)> (q−Q)D(C) ≥ 2D(C).

If F<σ(C)/2 then D(C)>σ(C)/(2Q), so F>σ(C)/Q>Q since C≥x³
and Q≤x^1.1. Otherwise F>Q directly. Deleting Q maximizes the
remaining index since all earlier linear primes are smaller and
deleting one copy of a squared prime p changes the index by the
factor 1+1/(p²+p)>1+1/Q. Thus the result is primitive.
Its linear reciprocal mass is log 2−(log 1.05)/2+o(1) by first
crossing and the uniform prime-power index expansion. Lastly,
−4L≡(2/s)² modulo M by V≡−1. This proves all assertions.

## Finite tests

[Script](mixed223.py) and [serial desktop WSL output](mixed223.log)
use only standard Python 3. Run with assertions enabled. The two
tests are separate from the preceding construction.

* In the first, choose columns for primes q≥P, q<8P with q+1
  supported strictly below P. The rows are the Legendre sign at
  every odd prime below P and the two coordinates of the unit group
  modulo 8. The filter checks small cofactors up to 8 since any prime
  factor ≥P has such a cofactor. The prime list slice contains all
  possible receivers as each is at most 4P. Binary elimination gives
  full row rank for P=31,61,101,211,307,401, using primes only up to
  3.13P. Solving for the sign vector of −1 gives L≡7 modulo 8 and
  −4L a square at all odd primes below P. For P=401 the rank is 79
  with 81 columns and the solution uses 39 primes. This imposes no
  exact σ identity.
* In the second, append q with exponent one if possible and otherwise
  two, always keeping gcd(V,σ(V))=1. Record both sides of the first
  abundant crossing. At P=401 the abundant example has 19,868 linear
  and 15,326 squared primes. At 37 of the 77 small odd receivers
  dividing σ(V), −2F is a nonsquare. Multiplying by L corrects every
  sign. The absolute excess has 887,441 bits. These examples do not
  satisfy a small-absolute-excess condition. For a polynomially small
  nonzero F only primes dividing F can cancel from the odd squarefree
  part L of the conductor, so the conductor is at least L/gcd(L,F).

The finite tests have one implementation. The analytic construction
is a written argument awaiting independent review.
