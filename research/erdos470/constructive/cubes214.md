# Run 214 — Simultaneous floor rigidity at superpolynomial relative precision

For every sufficiently large prime P there is a squarefree primitive
abundant odd N with least prime P, largest prime Q comparable to P²,
and excess E=σ(N)−2N satisfying

    0 < E/N = exp(−(1/(4 log 2)+o(1)) log Q log log Q).

All logarithms are natural. In particular **every** full prime deletion
C=N/p satisfies (p+2)E<2C and the simultaneous floor conclusions of
[Rigid213](Rigid213.lean). One also has E>Q. Thus the construction
keeps the relative error smaller than every fixed inverse power of Q
without meeting the absolute small-excess condition in [Run 213](dense213.md).
It gives pseudoperfect numbers by that theorem.

## A supply of prime cubes

Set X=P²/100, H=⌊√X⌋, L=log X and D=⌊log L/(2 log 2)⌋.
For each 1≤d≤D we need a stock of sets of primes of the form

    {u + ∑_{i∈I} h_i : I ⊆ {1,…,d}},

all 2^d elements distinct, lying in an interval of H consecutive integers
inside [X,2X]. All sets, even for different d, must be disjoint. We
can obtain at least X^(1−o(1)) sets for each d with all steps between
H exp(−O(√L log L)) and H. The following details require no theorem
on arithmetic progressions of primes.

Partition the integers in [X,2X] into bins of H consecutive integers,
discarding the last incomplete bin. By the prime number theorem the
full bins initially contain (1+o(1))X/L primes. For each d in turn
remove ⌊X/(8LD·2^d)⌋ disjoint cubes. At every stage at least X/(2L)
unused primes remain, so some bin contains at least H/(4L) of them.

To find a cube there, start with this set A of unused primes. At step
i, 0≤i<d, maintain at least α_i H possible base points in A, each
supporting the current i-dimensional cube inside the original unused
set, where α₀=1/(4L) and α_{i+1}=α_i²/8. We have
α_i=8(32L)^(−2^i)≥exp(−O(√L log L)). Choose a positive difference h
of two base points, requiring h≥α_i H/16 and excluding all differences
of the existing subset sums, at most 4^i forbidden values. At most
|A|(α_i H/16+4^i+1) unordered pairs are excluded, where A now denotes
the current base points. Since 4^i≤L and α_i H≫L, at least |A|²/8
pairs survive. There are at most H differences, so some allowed h
has at least α_{i+1}H pairs. Retain as new base points all lower
endpoints of pairs with that h. The two translated cubes do not
overlap because the forbidden differences were removed. Iteration
gives a full cube. Remove only its vertices from the original unused
set, and repeat. All bounds here are uniform for d≤D.

## Turning a cube into an index increment

Write f(t)=log(1+1/t), the log-index contribution from a squarefree
prime. On each cube choose exactly the vertices with odd |I|, or
exactly those with even |I|. Changing from odd to even increases
the log index by

    Δ = ∑_I (−1)^|I| f(u+∑_{i∈I} h_i)
      = ∫_{[0,h₁]×⋯×[0,h_d]} (−1)^d f^(d)(u+∑ t_i) dt.

Indeed f(x)=∫₀¹ (x+t)⁻¹dt, so the last integrand lies between
d!/(2X+1)^(d+1) and d!/X^(d+1). Consequently, uniformly for d≤D,

    Δ = X^(−1−d/2+o(1)),    ∑_{all d-cubes} Δ = X^(−d/2+o(1)).

The logarithmic errors from the steps total O(D√L log L)=o(L),
and log(D!)=o(L). At each stage the total available increment
therefore exceeds the largest preceding-stage increment by a factor
X^(1/2+o(1)).

## Choosing the crossing

Target log 2+τ with τ=X^(−D/2). Begin with all primes in [P,X),
and the odd vertices of all selected cubes. Even using every prime
through 2X the index is below 2 for large P. Conversely adding all
primes from above 2X through 100P² gives index greater than 2e^τ,
even ignoring every cube. Indeed the classical prime number theorem
with its usual zero-free-region error and partial summation give

    ∏_{P≤p≤y}(1+1/p) = log y/log P + o(1/log P)

for y a fixed positive multiple of P². The factor from [X,2X]
is 1+log 2/log X+o(1/log X). At y=2X the coefficient of 1/log P
in the first display is log(2/100)<0, and at y=100P² with [X,2X]
removed it is log 100−log 2>0.

Add the primes above 2X in increasing order until the next one
would overshoot the target. The remaining log deficit is O(1/X).
At stage d=1,…,D, switch the d-cubes in any order, stopping just
before the first increment that would exceed the remaining deficit.
The total available at each stage exceeds its initial deficit by
the preceding estimates. Thus the final deficit is at most
X^(−1−D/2+o(1))=o(τ). The resulting index is 2+2τ(1+o(1)).
Since Q is between X and 100P², this gives the stated asymptotic.

Finally each prime deletion drops the index by a factor at least
1+1/Q, so all proper divisors are deficient. The size test for every
p follows since E/N=o(Q⁻²). The number includes all primes from P
to X, so log N≫X and E>Q. This last observation explains why relative
precision and simultaneous rigidity alone cannot certify an odd weird
number or rule one out. An argument using the much smaller absolute
excess is still needed.
