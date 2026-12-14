# Forced small prime powers in the divisor sum

Let N=wh be odd weird, w deficient and exactly the part at primes
below B. Write Y=B^(2w/σ(w)), e=σ(N)−2N, L=log(N/e) and assume
Y/B→∞. No size ceiling is imposed. These are asymptotic arguments
for review, using [tailpoint](tailpoint.md).

## A tradeoff for any fixed set of primes

For a nonempty fixed set of primes S, put V=Σ_{r in S} v_r(σ(N)).
On unit classes a modulo the product of S let c(a) be the first
positive j such that 1+a+...+a^j avoids all of S. Let C be the
geometric mean and D the maximum of c. Then

    L + (D−1) log(Y) V ≥ (C−o(1)) Y.

For example, for any single prime r, including 2, D=2 and
C=2^(1/(r−1)). Thus L≤1.1547Y forces simultaneously

    v₂(σ(N)) ≥ .845 Y/log Y,
    v₃(σ(N)) ≥ .259 Y/log Y,
    v₅(σ(N)) ≥ .034 Y/log Y.

For S={3,5,7}, C>2.1114 and D=6. In particular, when 105 divides
w and e=2 we recover the size obstruction, and when the three
valuations are small but e unbounded we obtain the same obstruction
on **N/e**. See the [class tables](valuationcost.log).

Proof. For general C use the proof of tailpoint with Q the first
power of two ≥exp(64(C+1)Y). All polynomial bounds there persist
with constants depending on S. The small-error cases give L>CY
since Q^(−1/16)≪exp(−3CY), and the remaining case supplies H
with log H≤L+110 log B and I(H)≥2w/σ(w)−B^110/H.

Use the [prime cost calculation](valuationcost.md) on H with
X=CY and λ=1/(X log X). Each occupied p with exponent below c(p)
consumes a unit of V because H consists of full prime powers.
For p≤2X allow a rebate λ(D−1)log(2X) per violation in the
positive-part inequality. Larger primes need no rebate, since
log(p/(p−1))≤λ log p there. The class calculation therefore gives

    log H+(D−1)log(2X)V ≥ (C−o(1))Y.

We may assume V=O(Y/log Y) or the conclusion holds directly.
This proves the tradeoff. The same proof applies to any product of
full tail powers with log H≫Y and I(H)≥2w/σ(w)−o(1/log B),
using log H in place of L.

## Growing primes near the minimum

Fix A>0. Assume Y/B≥2 and

    L ≤ Y−B + Y/(100 (log Y)^A).

Then for every prime r≤(log Y)^A, simultaneously,

    v_r(σ(N)) ≥ Y/(10(r−1) log Y).

Here we allow even bounded Y/B. Consequently for **fixed w**, if
e has no prime factor above (log Y)^A then e=2w. In particular
every other e has a prime factor above this threshold. This goes
beyond a bounded list of possible excesses.

Proof. Use tailpoint with δ=1. Then log H≤L+110 log B and
log I(H)≥log(log Y/log B)−O(B^110/H). Let u(p)=log(p/(p−1))
and λ=u(Y)/log Y. Compare H with the product of all primes
in [B,Y]. The sum of u(p) over this interval equals
log(log Y/log B)+O_A(log^(−A−3) Y), and the sum of log p is
Y−B+O_A(Y/log^(A+2) Y), by the prime number theorem with classical
remainder. Because u(p)−λ log p decreases and vanishes at Y,

    Σ_{B≤p≤Y, p∤H} (u(p)−λ log p)
      + λ Σ_{p|H} (v_p(H)−1) log p
    ≤ Σ_{B≤p≤Y} u(p) − log I(H)
      + λ (log H − Σ_{B≤p≤Y} log p).

Indeed occupied bases above Y contribute a nonpositive surplus and
saturation overestimates log I(H). The right side is at most
(.01+o(1))/log^(A+1) Y. In [Y/2,3Y/4] a missing prime costs at
least 1/(3Y), and a repeated prime costs at least 1/(2Y). Thus at
most .04 Y/log^(A+1) Y primes in this interval fail to occur exactly
once. By Siegel–Walfisz the class −1 modulo each r in the statement
contains at least .24 Y/((r−1)log Y) primes there, uniformly for
large Y. For every such prime occurring once, r divides p+1, a
factor of σ(N). Subtraction proves the bound. Finally, for fixed w,
all primes of 2w are eventually in range, and v_r(2N)=v_r(2w)
is bounded there. Subtracting 2N from σ(N) gives v_r(e)=v_r(2w)
for every prime in range, proving the assertion.

[Arithmetic controls](tailsigma.py) · [Output](tailsigma.log).
No effective starting threshold or Lean verification. Neither
the equation e=2w nor the possibility of large prime factors of e
is eliminated.
