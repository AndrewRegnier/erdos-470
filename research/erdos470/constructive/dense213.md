# Run 213 — Forced windows from dense prime sets and exchanges

## Statement

Fix a deficient integer m≥1, S=σ(m), D=2m−S. For m>1 suppose
the maximum spacing G of the subset sums of proper divisors of m,
including both endpoints, is less than D. There is no spacing
requirement for m=1. Fix constants

    1 ≤ a < 2m/S,       aS/(2m) < γ < 1.

For all sufficiently large P, let T have least prime P and greatest
prime Q, arbitrary positive exponents and Q≤exp(P^a). Suppose
N=mT is abundant. Its proper-divisor sums contain

    [ Q^γ, σ(N)−N−Q^γ ] ∩ ℤ.

Consequently if N is weird then 0<E=σ(N)−2N<Q^γ. In particular
with **m=1** and Q≤exp(P), weirdness forces E<Q^(1/2+ε) for
every fixed ε>0 and large enough P. No fixed seed, prescribed
prime distribution, or primitivity is needed. For m=315 or 1155
the spacing is 2 and D=6. The asymptotic threshold may be large.

This is a written argument using the following external input.
Bringmann and Wellnitz, [On Near-Linear-Time Algorithms for Dense
Subset Sum](https://arxiv.org/html/2010.09096), Theorem 4.2 and
Definitions 3.1–3.2, imply that a set A of n distinct primes in
[X,2X) with n≥X/log² X has all subset sums in the sense of
covering every integer in [B,U−B], where U=∑A and
B=O(X log² X). Indeed their multiplicity is 1, their maximum is
below 2X, and n²/(2X)≫log(2n) for large X, giving the required
density. Each d>1 divides at most one element, so n−1 exceeds the
almost-divisor threshold Cα U/n²=O(X/n). Their radius, rounded
up, is Cλ max(A) U/n² up to rounding, hence O(X²/n).
All constants here are absolute. We also use Mertens' theorem
for the reciprocal sum of primes.

## Finding a block

Choose fixed b,β with aS/(2m)<b<γ and 0<β<1 sufficiently close
to 1 that c=log(2m/S)−log a+log b+log β>0.
Since P>m, the Euler product and abundance give

    ∑_{p|T, p prime} 1/p > log(2m/S)−O(1/P).

The total reciprocal mass on primes in [P,P^a) and (Q^b,Q]
is at most log a−log b+o(1), by Mertens, even if these intervals
overlap. Keep the remaining primes and partition into blocks
[Y,2Y) with Y=2^i P^a for integers i≥0. Call a block dense if
the number of kept primes is at least

    f(Y) = max(Y/log² Y, 16 P^a/log Y).

For any subset of the kept primes, the total reciprocal mass on
blocks containing fewer than f(Y) of that subset is at most

    ∑_{i≥0} f(2^i P^a)/(2^i P^a) = O(1/log P).

This follows from a convergent sum of inverse squared logarithms
and a geometric series. In particular a dense block exists. Take
the largest such block X. Discard also the primes above X^β.
Among kept primes these cost at most −log β+o(1) through 2X,
and o(1) beyond 2X by maximality. Thus the retained primes
p≤X^β have reciprocal mass at least c−o(1).

Use the dense subset sum theorem on the original primes of the
X block, before this last discard. Let U be their sum. The window
has width U−2B+1≫X²/log² X, and B=O(X log² X)<Q^γ.
Each prime here is a proper divisor of T. Also T grows faster
than every fixed power of X because it contains that entire block.

## Paying earlier digits

For every proper divisor z of T with z≥4X^(2β), we claim

    ∑_{w|T, w<z} w ≥ z.

Split the retained primes into those dividing z and those absent
from z. One class has reciprocal mass at least c/3 for large P.
By the subset version of the block estimate, the dense blocks of
that class alone carry at least c/4. In any such block Y write n
for its count in that class, so n≥f(Y), Y≤X^β.

For 2≤j≤n/8 we have

    binom(n,j) ≥ (n/j)^j,       (n/(2j))^j ≥ (n/4)^2 > 2Y.

The middle inequality follows since x log(n/(2x)) increases on
[2,n/8]. The last follows from n≥Y/log² Y. In the uses below,
j≤2+P^a/log Y≤n/8 by n≥16 P^a/log Y and n→∞.

* **Absent class.** Pick one dense block Y. Multiply prime factors
  of z with multiplicity up to the first product d≥4Y². This
  exists since z≥4X^(2β), and d<4Y²Q. Take j=floor(log d/log(2Y)).
  Then 2≤j≤2+P^a/log Y. Every product u of j distinct class primes
  in this block is below d, and their total exceeds
  (2Y)^(j+1)>d by the displayed inequalities. The distinct
  earlier divisors (z/d)u of T therefore sum to at least z.

* **Present class.** Choose a prime t dividing T/z. If any dense
  block Y of this class has Y≤t, take j=floor(log t/log Y)+1.
  Then 2≤j≤1+P^a/log Y and every j-fold product d of class primes
  in the block divides z and exceeds t. The distinct earlier
  divisors tz/d of T have total relative to z at least

      t binom(n,j)/(2Y)^j ≥ (n/(2j))^j / Y > 1.

  This is valid even if t divides z since tz divides T. Otherwise
  every dense block of the class is above t, so the earlier
  divisors tz/p for their class primes p have total relative
  weight at least tc/4>1 as t≥P.

## Completing the interval

Start with the dense prime window. In increasing order of proper
divisors z of T add all digits uz for u dividing m, skipping
the individual primes already used. The digits are distinct by
coprimality. Adding a digit no greater than the current interval
width preserves the radius B by overlap or adjacency. For
z<4X^(2β) this follows from the starting width, since m is fixed
and β<1. For larger z the total mass already processed is at least
Sz by the claim. Hence the width is at least Sz−2B+1. For m>1
this pays mz when z≥2B, while z<2B is already covered by the
starting width. For m=1 the claim with equality alone would
not pay the reserve 2B. In fact both cases above give at least
2z for large P, since (n/4)^2/Y tends uniformly to infinity
and so does tc/4. This pays z for z≥2B as required.

When m=1 this completes all proper divisors. For m>1 the remaining
digits are T times the proper divisors of m. The width available
is S(σ(T)−T)−2B+1>DT−2B+1≥GT by abundance and T≫B.
Translate by the scaled proper sums, whose successive differences
are at most GT. The resulting interval is the desired window.
Complementation shows that E≥Q^γ would give a representation
of N itself, since N≥Q^γ.

The theorem leaves smaller excesses and tails beyond the Q bound
open. It is asymptotic in the least tail prime. The exchange
argument is independent of parity and is not an odd-specific
nonexistence proof.

## A criterion without a size restriction

More generally, drop Q≤exp(P^a) and assume the primes p dividing T
with p≥log Q have reciprocal sum at least a fixed δ>0. For every
fixed exp(−δ)<γ<1 the same conclusion holds as P tends to infinity.
In the proof start the blocks at H=max(P,log Q), replace P^a in
f by H, and choose b<γ and β<1 close enough to γ and 1 respectively
that δ+log b+log β>0. There is no further lower-end discard cost.
The product exchanges only needed log Q≤H. Thus for a hypothetical
sequence of weird examples with P→∞ and E≥Q^(1−o(1)), the primes
at least log Q must carry o(1) reciprocal mass.
