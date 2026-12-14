# Fewer than 3.394 per million odd integers in upper density

Write W for the odd weird integers. Using [Fang's computational
exclusion through 10²¹](https://arxiv.org/abs/2207.12906),

    upper density of W among all positive integers
      ≤ 16969825008496156072 / 10²⁵.

The corresponding upper density among odd integers is below
0.0003394%, improving the [previous estimate](densityrefine.md)
by a factor of over 36. This is an upper bound, compatible with
zero. It says nothing about the frequency up to a specified finite
cutoff. It uses Fang's result as published, without independently
replaying it. The argument and calculation are outside Lean.

## Passing from small divisors to an unrestricted density bound

Let A(X) be the odd abundant integers all of whose divisors ≤X are
deficient. A perfect or pseudoperfect divisor gives a representation
by scaling. Thus W is contained in A(10²¹). The program bounds A(X)
itself and uses no smooth exclusion or assumptions about the number
of prime factors. In particular the cutoff of one million for a prime
table does not restrict the primes in the result.

For a fixed finite set of primes use the independent valuation law
Pr(ν_p≥j)=p^(−j) by CRT. A branch carries an upper bound w on
its density, in units of 10⁻²⁵. The initial weight is one half.
Here and below, a prefix m is the part whose prime valuations have
already been fixed and s=σ(m). All primes still to come are fresh.

If a prefix index is bounded by s/m<2 and further prime bases are
at least p, abundance needs their reciprocal sum to exceed
δ=1−s/(2m), by saturation and the product inequality. For each
j with positive denominators the fraction is at most

    ∏_{0≤i<j} μ/(δ−i/p),     μ ≥ ∑_{r prime ≥p} 1/r².

Indeed at each extension of an ordered tuple of distinct dividing
primes the remaining reciprocal mass exceeds δ−i/p. The expected
total of the reciprocal products at length j is ≤μ^j. Infinite
tails are justified by counting multiples, as in
[ordered moments](../progression_density.md). The same argument
allows any subset of future primes at least p. The function score
uses at most 24 improving factors, with upward rounding at each
step. For indices ≥2 charge the entire branch.

## Exact prefix and grouped next-prime steps

At a deficient prefix m no fresh prime through

    min(floor(X/m), floor(s/(2m−s)))

can occur, since its product with m would be a nondeficient
divisor through X. Advance over such table primes and charge their
absence. An ordinary node partitions by whether the next prime
is in a block from the first available prime through twice that
prime (clipped at the table end), or occurs later. The latter
case includes no further primes. A group node splits the block
in two, requiring absence of the left half for the right child.
The node weight before a group describes only conditions before
its left edge, so this absence factor enters exactly once.

For a group with endpoint primes a,b, an upper mass for a first
prime p in the group is the incoming weight times ∑1/p there.
For p to exponent ≥2 use the same mass divided by a. The index
through p is bounded by (s/m)a/(a−1) for all exponents and
(s/m)(a+1)/a at exponent one. The subsequent primes exceed a.
When s(b+1)<2mb they must also exceed

    min(floor(X/(mb)), floor(s(b+1)/(2mb−s(b+1)))).

Indeed, for such a subsequent r below or at this cutoff, mpr≤X
and its index is at least (s/m)(1+1/b)(1+1/r)≥2. This
exclusion is used only to raise the moment threshold. Its absence
probability is conservatively bounded by one. Apply the score at
each possible p using the common upper index and threshold, then
sum using the group mass. Take the smaller of the all-exponent
bound and the sum of separate exponent-one and higher bounds.
These bounds only price an unexpanded group. Descendants always
start from its incoming weight, never a moment-conditioned law.

At a singleton, start with weight w/p and y=mp, z=s(p+1).
At each power, exact valuation takes fraction (p−1)/p and the
remaining fraction 1/p updates y to py and z to pz+s. If
z≥2y and y≤X the entire remaining branch is impossible. Otherwise
on stopping early, the saturated index (s/m)p/(p−1) and moment
bound on primes above p cover every remaining valuation.

All weights are rounded up. At table prime p the stored survival
products obey C[i+1]=ceil(C[i](p−1)/p). Thus C[j]/C[i] bounds
the product for any skipped segment from above by multiplication
of the step inequalities. Group reciprocal sums and inverse-square
sums use individually rounded terms. The sentinel 1000001 has
inverse-square budget 1/1000000 by the integral test. Small nodes
are charged at their full current bound. At each expansion replace
the node cost by its children's bounds, which need not improve at
every step. The final integer is checked against the sum of frozen
charges and every open node in the heap.

## Reproduction and scope

From this directory with Python 3 and assertions enabled run

    python3 -B firstmass.py 1000000000000000000000 2000000
    python3 -B firstaudit.py

[Result](firstmass.log) · [Controls](firstaudit.log).
The controls check the full prime table by a linear sieve, the
rounding directions at 78,497 odd primes, 1,080 rational moment
comparisons, and five smaller X against explicit lower bounds on
A(X) obtained by enumerating finite valuation patterns. They do not
independently certify the entire two-million-step traversal.

Although A(X) shrinks as X grows, using larger X for W requires
new exclusions of potential weird divisors. Taking X to infinity
in this inclusion without such input would assume the result.
