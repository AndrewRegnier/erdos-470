# Two odd sequences at the quadratic scale

There are infinitely many odd primitive abundant N for which the
first divisor k with T_N(k)+1/k>2 satisfies

    lcm{d|N:d≤k}=N,     k=N^(1/2+o(1)),     σ(N)−2N ≍ √N.

Here T_N(t) is the sum of the reciprocals of divisors through t.
Each N is pseudoperfect. Alongside it we construct an odd deficient
N′ on the same core with 2N′−σ(N′)≍√N′, maximum proper-divisor
subset-sum gap exactly two and a divisor k′=N′^(1/2+o(1)) for which

    lcm{d|N′:d≤k′}=N′,    2−T_N′(k′)−1/k′ ≍ 1/√N′.

These are controls for [the barrier argument](barrier202.md).
The first family violates I(N)≤M at M=2 by order 1/√N. The
second has no nontrivial weak crossing. Neither disproves a
subquadratic bound for deficient strict-gap bases. All assertions
below are unconditional, using the cited prime distribution results.

## A growing odd core

Write I(C)=σ(C)/C, D=2C−σ(C), x=2C/D. Start with C=495, D=54.
For a new prime p>x+1, the update is

    C′=Cp,   D′=D(p+1−x),   y=2C′/D′=xp/(p+1−x).

For large x use primes with x+x^θ≤p≤x+2x^θ, θ=0.526.
Such intervals contain ≫x^θ/log x primes by Baker, Harman and
Pintz, *The difference between consecutive primes, II* (2001),
as summarized in [Alweiss and Luo, introduction, p. 2](https://arxiv.org/pdf/1707.05437).
Even a fixed additional logarithmic loss is harmless here.
For the finite start choose p=23 and thereafter before the
asymptotic range use a prime in (x+1,1.2(x+1)) by [Nagura's theorem](https://doi.org/10.3792/pja/1195570997)
for x+1≥25. Thus y>p and x grows without bound. All appended
primes are fresh, p≤2x, D increases and D/C decreases.

For the large steps, write α=2−θ=1.474. We have y≍x^α and

    log C/log x → 1/(α−1).

Indeed the next ratio is the current ratio plus one and o(1),
divided by α+o(1). This gives a bounded contracting recurrence.
Each fixed core C at a late stage admits many choices for a
last such p. We now choose that p together with primes on both
sides of the next pole.

## Finding both primes

For each candidate p set Y=x^α, L=y/√D′. Uniformly in p,

    log_x D′ = 1/(α−1) + 1−α + o(1),
    log_Y L = 1 − [1/(α−1)+1−α]/(2α) + o(1) > 0.44

eventually. We claim one can simultaneously find primes

    A in (y−2L,y−L),       B in (y+L,y+2L).

The centers y−1.5L and y+1.5L, separately as p varies, have
spacing ≫x^0.948. Indeed |dy/dp|=x(x−1)/(p+1−x)²≍x^0.948
and |dL/dp|=O(|dy/dp|/√D′). A failed interval puts its center
in a consecutive prime gap of length at least Y^0.44
at height ≍Y. By
[Stadlmann, Theorem 1](https://arxiv.org/pdf/2212.10867),
the sum of squared gap lengths up to this height is O(Y^1.231).
So at most O(Y^0.351) such gaps exist, of total length O(Y^0.791).
For either list of centers the number of failures is at most

    O(Y^0.351 + Y^0.791/x^0.948)
       = O(x^0.517374 + x^0.217934).

This is o(x^θ/log x). The union of the two failure sets therefore
does not exhaust the choices. Both primes are much larger than p.
No assumption on random primes or Cramér's conjecture enters here.

Set N=C′A and N′=C′B. Then

    E=σ(N)−2N=D′(y−1−A) ≍ y√D′ ≍ √N,
    2N′−σ(N′)=D′(B+1−y) ≍ √N′.

In particular E=o(C′) and D′=o(√N), since L tends to infinity.
For any full prime power Q in N, σ(N/Q)≥N/Q≥C′>E eventually.
The identity E=t(σ(N/t)−2N/t)+σ(N/Q), t the prime below Q,
proves every proper divisor deficient.

## Why the excess is attained

The proper divisors of 495 have maximum subset-sum gap 2 and
their sums cover [23,441−23]. Both are checked by the short
bitset in [control202.py](control202.py). For the gap, one may
also take the maximum digit minus all preceding digits in sorted
order. Write R=C−D. The proper digits of Cp consist of proper
C-digits, the digit C and p times the proper C-digits.

Translate [23,R−23] by p times every proper-digit sum of C.
The translates join because 2p≤R−45, giving
[23,(p+1)R−23]. Including C extends the interval to within
23 of the new total since C≤(p+1)R−45. Also the full sumsets
in this argument have gap at most two, since each translation
step is at most the span already covered. The lower bound two
persists at the digits 1,3. These inequalities hold at 495 and
thereafter by D≥54, D/C≤54/495, p≤4C/D and p≥3. They also
hold for the final primes A,B relative to C′. Thus E belongs
to the proper-digit sums of C′ for large indices. Complementing
in the proper divisors of N represents N. For N′ the only step
above two is at N′ itself.

## Locating the first crossing

The greatest step on all C′-digits is D′. Thus H_N(t)=T_N(t)+1/t
does not exceed two at any divisor t<A. For t≥A put v=N/t≤C′.
The unscaled C′-digits below v have sum at least v−D′. The
A-scaled digits below v have sum at least v−2A, since v/A
is below the largest proper C′-divisor for large indices.
These bounds follow by taking the next digit at or above the
requested real argument. Therefore the step at v is at most
D′+2A−v. A crossing requires step greater than −E, giving
v<E+D′+2A=O(√N). Here A=o(√N). This gives k≫√N.

Conversely at a real X=2τ(N)N/E the reciprocal tail is ≤τ(N)/X,
where τ counts divisors. Thus T_N(X)>2 and k≤X=N^(1/2+o(1))
by the classical divisor bound. The full powers are all at most
A≤k, so the lcm is N.

For N′ let k′ be the last divisor through X′=2τ(N′)√N′.
The tail is at most 1/(2√N′). Consecutive divisor ratios are
at most three in this construction. The initial list has that
property, and multiplying by a fresh prime ≤2 times the old
product merges the list and a scaled copy, preserving the bound.
Hence k′≥X′/3, so k′ exceeds every full prime power eventually.
The slack is D(N′)/N′ plus the tail minus 1/k′, of order 1/√N′
since τ(N′) tends to infinity.

## Finite checks

[twins202.py](twins202.py) generates finite examples and checks
their exact steps, first crossings, primitive deletions and explicit
representations of the excess. The [saved prime lists](twins202.json)
can be replayed with Python 3 and python-flint 0.9.0. The generator
uses integer roundings and takes next primes, so some small inputs
need not satisfy the asymptotic short-interval choices. The claims
in the finite output are checked directly on each retained example.
They do not depend on the analytic estimates. The separate
[control run](control202.raw) uses a different prime selection,
with larger excess. Neither list is evidence of a weird witness.
