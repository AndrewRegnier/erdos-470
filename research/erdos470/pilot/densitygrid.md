# Upper density below 0.0035% among odd integers

Write W(X) for the number of odd weird numbers through X. Subject
to the earlier [61-smooth exclusion](../smooth_odd.py), I obtain

    limsup W(X)/X ≤ 174810712778 / 10^16.

Thus the upper density among odd integers is at most
**0.00349621425556%**, down from [0.01250817870742%](densityrefine.md).
A single odd weird number would force positive lower density by the
[multiplier theorem](../density.md). This fixed upper bound leaves
that possibility open. It is neither a finite search cutoff nor an
estimate of the probability of solving the problem.

## Keep the distribution of the tail

Let the known part of a number contain all prime powers through q,
with index A<2. Abundance requires the sum of 1/p over distinct
remaining prime factors to be at least 1−A/2, since the product
of their (1−1/p) factors is at least one minus that sum.

Take G=250000, J=20833, scale D=10^16. Row q at position j between
0 and J bounds the conditional upper density for this sum to reach
j/G, in units of 1/D. At q=5000 use the ordered distinct-prime
moment of [the earlier proof](../progression_density.md), starting
at j/G and reducing the residual threshold by 1/5001 per factor.
The inverse-square sum uses upward rounding for each prime through
a million, then 1/1000000 for all remaining integers. Stopping when
the estimated charge drops below a unit and rounding up is safe.

Process primes p from 5000 down to just above 61. Given row R for
primes strictly above p, the new row has entries

    ceil(((p−1)R[j] + R[max(0, floor(j−G/p))])/p).

CRT gives conditional weight 1/p for p present regardless of its
exponent. When present it contributes 1/p once. Rounding down the
required residual weakens the condition. This induction works under
any fixed earlier valuation conditions with primes below p. The
terminal infinite-tail expectation is justified by truncation as
in the linked moment proof. Rows are decreasing in the weak sense.
Query at min(J,floor(G(1−A/2))) so capping also weakens the condition.

## Corrections using exact divisors

Integrate the row for q=61 over the odd 61-smooth parts by the
[previous box method](densityrefine.md), setting the integrand to
zero on nondeficient cores by the inherited exclusion. Straddling
boxes receive full upper charge. After 100000 splits the upper sum
is 1396566590188 units among all integers.

On 1074 distinct exact cores through one million use the smaller
of two conditional bounds. The first repeats the earlier single
prime split with the grid in place of its score. The second splits
to depth two. At any deficient core m of divisor sum s, exclude
consecutive next primes p when s−(2m−s)p is a subset sum of divisors
of m. This is the excess of mp. Those divisors are proper in mp,
so complementation represents mp and excludes every multiple.
Intervals are formed from {0} by adjoining a translated copy for
each distinct divisor. Stopping early retains only genuine sums.

After exclusions weight the survivors by the product of (p−1)/p.
For a further split on p, charge 1/p² in full for exponent at least
two, (p−1)/p² times the recursive bound at mp for exponent one
(full charge if nondeficient), and continue with (p−1)/p for
absence. At any point the grid can bound the unsplit remainder
using just the primes beyond the last decision. All work cutoffs
return valid upper bounds. The smallest of these bounds is valid.
Head charges round up. Savings from the original grid value at each
core are multiplied by its exact probability ∏_{p≤61}(1−1/p)/m
and rounded down separately. These savings can be subtracted from
the upper sum because the underlying exact events are disjoint.

The first calculation saves 1208042852203 units. Taking the better
bound per core saves 1221755877410 in total, yielding the claim.

## Reproduction and scope

Run each script with assertions enabled from this directory using
the project Python environment. The checks share traversal code.
They do not reprove the smooth exclusion or constitute Lean proofs.

* [densitygrid.py](densitygrid.py) with argument 1000000 · [log](densitygrid.log)
* [densitygridcheck.py](densitygridcheck.py) checks 13562934 recurrence
  entries, the terminal inequalities and 33056 bitset exclusions via
  intervals · [log](densitygridcheck.log)
* [densitybranch.py](densitybranch.py) · [log](densitybranch.log)
* [densitybranchcheck.py](densitybranchcheck.py) repeats the deeper
  calculation with a second interval implementation · [log](densitybranchcheck.log)
