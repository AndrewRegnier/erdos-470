# Two short windows for the excess after a return to deficiency

Assume the [second gap hypotheses](second.md) for the [twelve-prime
core](rank.md). In particular N is an odd weird multiple with at
most 0.9h distinct fresh primes, h=4426397269208420140782.
Take the deficient prefixes M and B in that proof, D_M=D_B=h,
and let B y be the first nondeficient prefix starting there,
adjoining remaining bases in order to their full powers in N.
Let E=σ(By)−2By. For primitive weird N we have By=N.

There must be a **proper** divisor z>1 of y, and j=1 or 2, with

    (jM−h)z + (T−A)S < E < jMz + A S,
    S = sum of the divisors of y strictly below z,
    T=B−h,   A=2M,   (T−2A)S < hz.

In particular |E/(jMz)−1| < h/M < 1.2·10^(−67) using
[the first return](firstreturn.md). The scale z is isolated from
below by a factor exceeding .998B/h. This includes arbitrary later
prime gaps and the single higher prime power case left out of
[relay](relay.md). The windows are necessary, not exclusions of
their interiors. We give an ordinary proof using the earlier core
results. No Lean verification is claimed.

## Why enough nearby scales exist

Use B>M⁴, M>4·10^88, W=T−2A>.998B. For each successive prime
p of y, let V be the product of the preceding full powers in y.
All such primes exceed 2B/h and fewer than .4h remain at B, as in
second.md. Whenever p>.33BV, there are at least 64 consecutive
remaining bases starting at p at most .9BV. Indeed BV is deficient
by the stopping rule, so its
deficiency is at least h. Abundance requires remaining reciprocal
sum >h/(2BV), whereas 64/.33+.4h/.9<h/2.

The selected prefix is weird, since any representation would scale to N.

Partition the bases into successive batches. Take one if p≤.33BV,
otherwise take 64 as above. At every batch boundary we claim that
for each real 1<x≤V the sum S(x) of divisors of V below x satisfies
either

    W S(x) ≥ 3x,

or at least 61 distinct divisors of V lie in [x,W S(x)].
This statement is vacuous at V=1. Let t be the new batch product.
For a threshold x up to Vt, if d<x≤Vd for any d|t, apply the
previous assertion to x/d and scale by d. The new lower sum is at
least d times the old one, as needed.

Otherwise take the least d|t with d≥x (it exists since x≤Vt and
the preceding case failed). Then every smaller batch divisor b
satisfies Vb<x. Thus the new S(x) includes at least Vd/r for
each distinct prime r dividing d. For a small singleton batch
this already gives W S(x)≥3x. For the 64-base batch, four or
more distinct factors suffice since 4·.998/.9>3.
Otherwise fix one r dividing d and replace one copy by any of the
at least 61 absent batch primes s. Each d s/r exceeds d/3.
If W S(x)<3x then every smaller batch divisor is below 3x/W,
so these replacements cannot be smaller than d. Each is at most
.9BVd/r ≤ W S(x), proving the claim. This allows repeated powers
both in d and in V.

## Locating the holes

For every divisor b of y use the proper B digits scaled by b.
These families are disjoint. Proper B sums cover [A,T−A], have
maximum gap at most h, and cover [0,R] with gaps at most 3 via the proper
M digits, where R=M−h. The translated copy M plus those digits is
also available in proper B since M is a proper divisor of B.
Here coverage with gaps means a list including both endpoints.

For any initial segment of scales of sum U, there is coverage of
[A U,(T−A)U]. Indeed at the next scale z the assertion above
gives WU≥z, so translates by consecutive scaled central digits
join. At the first scale this is just the B interval.
The final upper endpoint exceeds E. Indeed
I(y)≤1/(1−.4h²/(2B)) by the reciprocal bound, hence
E≤2B(σ(y)−y) < h² y < (T−A)σ(y).
Also E>T−A by the low excess check at B in second.md.

Choose the first z whose inclusion raises this upper endpoint to
at least E. Then E>(T−A)S and E<A(S+z), or E is represented.
If WS≥hz the entire proper B digit set at z joins, impossible.
If WS<3z, insert one weight b for each of the guaranteed scales
in [z,WS] except z. None was used earlier, and each fits. This
increases the length by at least 60z. Thus in either case the
proper M digits at z join, as does the separate translated copy
starting at Mz. We cover at least

    [AS,(T−A)S+Rz] and [AS+Mz,(T−A)S+(M+R)z].

The only remaining possibilities are the two windows claimed.
Since E<h² y and M−h>h² we have z<y.

## Further restrictions on the divisor

Since y/z has a prime factor greater than 2B/h, the window gives

    E/(By) < 3Mh/(2B²).

If all adjacent distinct prime factors of y have ratio at most
.998B/h, z must be an initial product of the ordered prime factors
of y counted with multiplicity. Indeed whenever consecutive bases
r<p have r still available in y/z and p dividing z, the divisor
zr/p is smaller than z but too close by isolation. Starting at the
largest base of z and descending forces each smaller base to be
used to its full exponent. Thus either there is a large prime gap
or only prefix products need be checked as window centers.

## Scope of the prefix argument

The excess and remaining factor in the theorem are those of the
first nondeficient full-power prefix starting at B. For a primitive
weird N this is N itself. For larger multiples the conclusion
applies to that divisor, not automatically to the final excess.


[Finite checks](resonance.py) · [Output](resonance.log).

The replay repeats the older core checks, exercises replacement
on products of up to three factors from a 64-prime batch (repetitions
allowed), and translates a model interval using actual divisor sums
truncated through 1500 for a smaller example. The small example uses
M=45 and seven further primes from 47 through 73. It illustrates
the two-window calculation only. It does not satisfy the required
deficiency equations. These controls do not exhaust the induction
or test existence in the surviving windows.
