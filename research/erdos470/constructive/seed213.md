# Run 213 — A robust seed from the first composite digit

Write R=σ(m)−m and D=m−R. Fix 0<η≤1/2 and 0<ε<1.
There is a constant c(η)>0 such that the following holds for all
sufficiently large least prime factors Y. The exponents in m can
be arbitrary positive integers. Assume

* every prime of m is ≤Y^(2−ε),
* at most c(η)Y/log Y primes in [Y,2.2Y] are missing from m,
* with U=1+∑_{p|m, p prime} p, d₀ the least composite divisor of m
  and L=⌈(3+η)Y⌉, one has U≥d₀+2L−1.

Then the proper divisor sums of m cover **[L,R−L]** with maximum
spacing **exactly Y−1** across the full set including 0 and R.
Also D>0, DR≥2m(Y−1), and PR≥m for every P≥Y. These are the
[bridge](Pairs212.lean) seed, reciprocal-budget and top-payment
inputs with G=Y−1. No gcd, common-divisor fringe certificate or
ordering of skipped primes is required. Tail-start, finishing and
actual-excess tests still have to be met.

The mass condition is sharp up to O(Y). If U≤d₀−2, the digit
U+1 lies strictly below every composite digit and is missing.
It is inside the proposed window since the local prime count alone
makes R exponentially large in Y. Consequently for m the product
of all primes from a prime Y through λY√log Y, with any fixed λ>0,
the window holds eventually for λ>√2 and fails for λ<√2.
Indeed d₀∼Y² and U∼λ²Y²/2 by the prime number theorem and partial
summation. The same transition holds for arbitrary positive powers
on this support. No boundary claim at λ=√2 is needed.

## Robust prime interval

For H=⌊5.8Y⌋, every odd t between L−1 and H has at least
c₁(η)Y²/log³ Y ordered representations by distinct primes in
[(1+η/10)Y,1.97Y], by the restricted ternary prime estimate in
[Run 212](dynamic212.md). We show that an arbitrary small constant
fraction of deletions still leaves a representation uniformly in t.

For a missing prime u in this interval the number of ordered
representations using u in a specified position is at most

    C Y/log² Y · f(t−u),     f(n)=∏_{l|n, l odd prime}(1+1/(l−2)).

This is the classical upper-bound sieve for the two primes v,n−v,
here n=t−u is even and comparable to Y. Equivalently sieve v≤2Y
against v(n−v) up to Y^(1/10). At odd primes dividing n one
residue is excluded instead of two, accounting for f. The
dimension-two upper sieve is uniform since the local counts are
≤2, the prime 2 excludes one residue, and the squarefree modulus
d has remainder bounded by 2^ω(d) from the residue classes.
One may use level Y^(1/2), with total remainder O(Y^(1/2) log Y).
Both represented primes exceed the sieving limit.

For fixed t we have ∑_{u prime in interval} f(t−u)² ≪ Y/log Y.
Indeed expand f² as ∑_{d|n} g(d) on odd squarefree d, with
g(l)=2/(l−2)+1/(l−2)² and g multiplicative. For d≤√Y coprime to
t, Brun–Titchmarsh gives O(Y/(φ(d) log Y)) primes in the required
class. When (d,t)>1 there are none since the primes exceed d.
The sum ∑ g(d)/φ(d) converges by the Euler product. For d>√Y
use O(Y/d) integers in the class since d≤6Y. Their total is
O(Y^(3/4)) by convergence of ∑ g(d)/√d. Thus Cauchy–Schwarz
bounds the lost representations in all three positions by

    O(√c(η) Y²/log³ Y).

Choose c sufficiently small. Adding digit 1 handles the even
targets, giving [L,H]. Append every remaining prime digit outside
the interval used for triples, in increasing order. The width is
initially >2.2Y. The retained primes in [2Y,2.2Y] contribute
≫Y²/log Y, enough to insert every later digit through Y^(2−ε).
The primes reserved for triples have total O(Y²/log Y)=o(U), so
the upper endpoint exceeds U/2. Reflection gives [L,U−L].

## Composite digits with multiplicity

Insert the composite proper divisors d in increasing order. For V
the earlier digit sum, the required inequality is d≤V−2L+1.
It holds at d₀ by hypothesis. Later V≥U+d₀≥2Y². Let A be the
prime factors of m in [Y,1.25Y], of cardinality ≫Y/log Y. A
prime in A is available if its exponent in d is below that in m.

* If fewer than half of A are available, choose a fixed prime w
  dividing m/d. Remove two distinct unavailable members of A
  from d and insert w. The results are distinct proper divisors
  smaller than d since w≤Y^(2−ε)<Y². There are ≫Y²/log² Y
  such digits, each ≥dY/(1.25Y)².
* Otherwise, if d has a factor prime t>1.3Y, replace that factor
  by any available member of A. The ≫Y/log Y distinct earlier
  digits are each ≥dY/Y^(2−ε).
* In the remaining case all factors are ≤1.3Y. With just two
  factors d≤1.69Y², already covered by V. With at least three,
  remove any fixed three factors counted with multiplicity and
  insert any two distinct available members of A. The results are
  smaller since (1.25Y)²<Y³. There are ≫Y²/log² Y distinct earlier
  digits, each ≥dY²/(1.3Y)³.

Each replacement case gives V/d tending uniformly to infinity,
hence the required inequality. This completes the window.

For the bottom spacing, use 0,1,Y and retained prime digits in
[1.5Y,1.6Y] and [2Y,2.1Y], followed by Y plus a retained prime in
[1.7Y,1.8Y], then L. Each interval contains primes by taking c
small enough. Consecutive gaps are ≤Y−1, attained between 1 and Y.
Reflection and the window finish the spacing assertion. Finally
σ(m)/m ≤ ∏_{Y≤p≤Y^(2−ε)}(1−1/p)⁻¹ = 2−ε+o(1) by Mertens.
Since R≥m/Y and m≥Y^|A|, both bridge inequalities follow.

This is an asymptotic written proof. It allows adversarial deletions
in the short initial interval and arbitrary supports farther out
subject to the mass and size conditions. Very sparse early supports
and actual small excesses remain open.
