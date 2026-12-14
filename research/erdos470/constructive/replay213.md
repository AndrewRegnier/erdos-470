# Independent replay of the 315 seven-prime fringe

[Run 212](run212.md) used saturation with repeated primes to bound prefixes,
then an interval for the final prime and a recursive split by smallest next
prime power. [This implementation](replay213.py) independently enumerates the
same integer question, with trial division, distinct-prime majorants, a reverse
scan and a simultaneous exponent-height traversal. Run with Python 3 and
assertions enabled. It uses no previous data files.

Consider n=315T, with T supported on exactly seven primes larger than 624.
Put Q=max supp(T), E=σ(n)−2n. The target set is 0<E≤309Q+3.
All arithmetic is exact. Raising a positive exponent of p multiplies
the index by more than 1 and n by p, so an already positive excess
strictly increases.

For any given support the index divided by two is strictly below
(624/630)∏ p/(p−1). Taking the six smallest allowed primes and replacing
the last factor by 4000/3999 gives an upper bound below one when Q≥4000.
Trial division thus suffices on [625,3999]. For each prefix we majorize
the remaining factors by those of the next consecutive primes in this
finite list. If that fails, increasing the next prime can only worsen
the bound. For the remaining prefix of length six, scan possible Q in
descending order. With n₀ equal to 315 times the product of the first
six tail primes and s=σ(n₀), the affine
quantity s−3+(s−2n₀−309)Q must be nonpositive by monotonicity of positive
excess. Since s>3 this test fails at all smaller Q once it fails.
Discard individual supports whose saturated index is too small.

At height h the live exponents range independently from h to infinity.
Record the floor divisor sum and twice the floor number, and the upper
index divided by two u/v obtained by saturating live powers. Split the
live primes in increasing order into those fixed at h and those
continuing to h+1. Fixing a prime leaves the lower corner intact and
multiplies the upper index by 1−1/p^(h+1). Continuing leaves the upper
index unchanged and multiplies the divisor sum by
σ(p^(h+1))/σ(p^h), and the number by p. Reject whenever the upper
index divided by two is at most one. At each abundant lower corner
check the excess against the target and prune if larger. The live set
cannot become empty in a surviving box, since a single point cannot
simultaneously be nonabundant and have upper index above two. An
infinite branch would eventually have a fixed nonempty live set.
Its lower index converges to its strictly abundant upper limit,
contradicting the lower-corner test. There is no exponent cutoff.

The two forced-positive controls use 315·103 and 315·127²·587,
with the artificial upper threshold set to each actual excess.
The second is detected by the exponent split. These controls are
outside the search support conditions.

[Serial desktop WSL output](replay213.log) records 440,512 prefixes
and **822,770 candidate supports**, matching the original support count.
There were 822,770, 75,209, 1,247 and 7 calls to the exponent-level
routine at heights one through four, respectively, and none higher.
These counts refer to grouped calls, not to the primary implementation's
individual binary nodes. The replay completed in 72.16 CPU seconds,
finding no target excess. Thus the 315 fringe calculation has two
implementations. The separate 1155 result has not been replayed here.
