# A sieve for all exponents at every fixed Pell quotient

Fix any positive j≡3 mod 24. Consider all integer solutions with y>0 of

    X²−8j y² = −(j−1)(3j+1) = N.

For a single y write π_y(x) for the number of distinct prime divisors
of y at most x. There is a constant A depending only on j such that
uniformly in the solution, for x sufficiently large in terms of j,

    π_y(x) ≤ A x / (log x log log x).                              (1)

There is no bound on the index, rank or exponents. Under GRH for the
Dedekind zeta functions described below the denominator can be replaced
by (log x)². The counts are per solution. Taking the union over y
before counting would invalidate this argument.

## Application to odd weird numbers

Suppose n=pm is odd of excess two with prime p>m>1, and q² exactly
divides m. In the [quotient reduction](pellthree.md), m=q²y²,
X=2jq+j+1, and

    I(y²) = σ(y²)/y² = 2(jq²+q−1)/(j(q²+q+1)+q) → 2

as q increases. Fix w with I(w²)<2, including w=1. Suppose y=w v,
v>1, with all prime factors of v at least B, where B grows past w.
For some c=c(j,w)>0 and all sufficiently large B,

    log y > exp((log B)^(1+c)).                                    (2)

This exceeds B to every fixed power, strengthening the size conclusion
of [the inert-prime argument](inertprefix.md) in this fixed-quotient
setting. Under the stated GRH there is a bound on B depending only on
j,w. In particular then the smallest prime of y>1 is bounded for each
fixed j. This does not exclude a solution with small prime factors.

Indeed q tends to infinity with y by the norm equation. Thus
log I(v²) eventually exceeds H=log(2/I(w²))/2>0. Each distinct
prime r contributes at most 1/(r−1). Put T=exp((log B)^(1+c)).
By partial summation, (1) bounds the sum for B≤r≤T by

    A ∫_B^T dt/(t log t log log t) + o(1) = A log(1+c)+o(1).

The endpoint term is o(1), as is replacing 1/(r−1) by 1/r.
If log y≤T, the remaining primes contribute at most
T/((T−1)log T). Taking c=H/(2A) proves (2). Under GRH the same
integral with denominator t(log t)², extended to infinity, is 1/log B
before multiplying by A. No estimate on log y is then needed.

## Why the constants can be uniform in y

Let K=ℚ(√(8j)), α=X+y√(8j), δ=α/bar(α). The quadratic field is
real and ramified at 2 since j is odd. The odd numbers (j−1)/2 and
(3j+1)/2 are coprime, and the latter is 5 mod 12, hence nonsquare.
Choose a prime t of odd valuation in the latter and set h=v_t(N).
Then t∤8j. Since t is unramified
and h is odd, t splits in K. At either prime over t, the valuation
of δ is a nonzero difference of two nonnegative integers summing to h.
Its absolute value is at most h. Write b for this absolute value and put
P=rad(2tb), where rad denotes the product of distinct prime factors. For j=3 one can use P=10.

For each squarefree d coprime to P put

    F_d = K(ζ_d, u),   u^d=δ.

K and the odd cyclotomic field are disjoint by ramification at 2.
The valuation at t is unchanged on adjoining ζ_d and is coprime to d.
Adjoining u therefore requires ramification index divisible by d,
so [F_d:ℚ]=2φ(d)d. The field is Galois since conjugation in K
inverts δ. All rational ramification is supported on primes dividing
2jNd. Away from these δ is a local unit and the root polynomial
has unit discriminant. In particular the size of α is irrelevant.
For degree n_d and absolute discriminant D_d we have

    log D_d ≤ n_d (log rad(|2jNd|) + log n_d) = O_j(d² log(2d)).

This uses the standard local different bound e−1+e v_r(e) at a
rational prime r, with ramification index e dividing the Galois degree.

## The excluded Frobenius classes

At r∤2jNd let s=±1 indicate splitting or inertia in K respectively.
If r|y then δ reduces to 1 at every prime above r. For each odd
prime ℓ∤P exclude the event

    r≡s mod ℓ  and  δ^((r−s)/ℓ) ≠ 1 modulo a prime over r.

Conjugating only inverts the test. For d as above encode a Frobenius
element by its action on K (sign s), ζ_d ↦ ζ_d^k, u ↦ ζ_d^a u^s.
All triples with k a unit and a arbitrary modulo d occur in the group
by the degree calculation. Simultaneous exclusion at every ℓ|d
requires k=s modulo d. Then u^(r−s) reduces to ζ_d^a and
δ^((r−s)/ℓ) reduces to ζ_d^(ad/ℓ). Thus exactly gcd(a,d)=1 is
required. The event is invariant under conjugation (the residue test
is independent of the chosen prime). Its proportion is exactly

    2φ(d)/(2φ(d)d) = 1/d.                                          (3)

The field changes with y. The ramification and degree estimates are
why a uniform count is possible.

## Analytic inputs and sieve level

Use the classical effective Chebotarev estimates as stated in
[Thorner and Zaman, (1.2) and (1.3)](https://arxiv.org/pdf/1803.02823v3).
Set z=(log x)^(1/16). For d≤z² the degree is O((log x)^(1/4))
and n_d(log D_d)²+n_d(log n_d)²=o_j(log x). The exponential error
is smaller than x/(log x)^M for every fixed M. For clarity about
the possible exceptional zero, use Stark's quadratic subfield theorem
for normal extensions (Stark, *Some effective cases of the Brauer–Siegel
theorem*, 1974). A real zero closer than 1/(4 log D_d) to one comes
from a quadratic subfield. A zero farther away already gives a negligible
term since log x/log D_d grows faster than (log x)^(1/2).
Every quadratic subfield has conductor at most 8 rad(|2jNd|),
so Siegel's lower bound for the distance of a real Dirichlet zero
from one gives 1−β ≫_j (2d)^(−1/2), ineffectively, for the closer
case. Thus Li(x^β) is negligible too. This yields, uniformly, a
simultaneous exclusion count Li(x)/d+O_j(x/(log x)^4) by (3).
Discard r≤z and primes dividing 2jN first, costing O_j(z+1)
per count, absorbed in the error.

Alternatively under GRH take z=x^(1/16). Now (1.3) gives absolute
error O_j(√x d² log x) per count after summing conjugacy classes.
The stated range in (1.3) holds since d≤x^(1/8).

Use the [Selberg square](../split_tail_sieve.md) with event
densities g(d)=1/d on squarefree integers coprime to P. Intersections
correspond to least common multiples by the residue test. Its weights
are bounded by one, supported on d≤z. The main term is Li(x)/G(z),
where

    G(z)=∑_{d≤z, squarefree, (d,P)=1} 1/φ(d)
        ≥ ∑_{n≤z, (n,P)=1} 1/n ≥ (φ(P)/P) log z.

Group the latter sum by the radical of n and extend each geometric
series to infinity. For the last inequality, split the full harmonic
sum at z by the part supported on primes of P and extend that part
to the full Euler product P/φ(P). The z² pairs cost o_j(x/(log x)²) in either
case (under GRH at most O_j(√x z⁶ log x)). Restore the discarded
prime divisors at cost O_j(z+1). Thus A=20P/φ(P) works eventually
in both estimates. The unconditional onset is ineffective.

## Allowing the quotient to grow

Fix C>0. Unconditionally let j≤(log B)^C while under the stated GRH
allow j≤B^C. The bounds hold uniformly for x≥B with the displayed
A=20P/φ(P), which may now depend on the solution. Indeed the log
discriminant bound becomes O_C(d² log log x) at the unconditional
level, and O_C(d² log x) at the GRH level. The discarded primes
of 2jN cost O_C(log x). Unconditionally the quadratic conductor is
O_C((log x)^(3C+1)), so use Siegel with exponent 1/(6C+2) to get
1−β ≫_C (log x)^(−1/2). All error estimates still suffice and the
lower bound for G has no P-dependent remainder.

Since t≥5 and 1≤b≤h≤log(3j+1)/log 2, we have

    P/φ(P) ≤ 3 b/φ(b) ≤ 6(1+log b).

Indeed the last Euler product for b/φ(b) is at most ζ(2) times
the sum of reciprocals of the squarefree divisors of b. Consequently
under GRH the reciprocal tail is O_C((1+log log B)/log B)=o(1).
This still bounds B for fixed w, now uniformly for j≤B^C.
To see this, suppose B tends to infinity along solutions. If q is
unbounded pass to a subsequence with q tending to infinity, giving
the same lower bound H as before. Otherwise pass to a constant q.
Then q²w² is a fixed divisor of the deficient number m, so
I(q²w²)≤I(m)<2. Yet I(v²) tends to one by the tail bound, and
I(m)=I(q²w²)I(v²)=2−1/m tends to two, a contradiction.

Unconditionally in the range j≤(log B)^C take

    A₀=120(1+log(log(3(log B)^C+1)/log 2)),    c=H/(2A₀).

The same proof of (2) works with this variable c. The endpoint errors
remain o(1), and q still grows uniformly since y≥B and
2y²=j(q²+q+1)+q. In particular for **every fixed C,R>0**,

    j≤(log B)^C  implies  log y > B^R

eventually for each fixed deficient w². Indeed c log log B tends
to infinity. If (3j+1)/2 has a prime factor occurring just once,
use it for t. Then b=1 and A≤60, so c=H/120 works independently
of j even in this growing range. These are size restrictions on
solutions and give no effective search cutoff.

[Finite controls](normorbit.py) · [output](normorbit.log).
Run `python3 -B normorbit.py`. The tests check modular implications,
group counts and norm hypotheses on examples. They do not verify
the analytic theorems or prove (1) by computation. Ordinary proof
for review, outside Lean.
