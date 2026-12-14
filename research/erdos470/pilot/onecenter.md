# A single isolated scale and an exact deficiency return

Use the [two-window proof](resonance.md) with its assumptions and
notation. In particular this concerns multiples of the specified
[twelve-prime core](rank.md) with at most 0.9h distinct fresh bases,
and E is the excess of the first nondeficient full-power prefix By
after B. Put R=M−h, W=T−2A, g=h/2. We prove the following.

* Only the center Mz survives. In fact
  **|E/(Mz)−1| < 1.1·10^(−134)**.
* Every divisor of y above z exceeds Rz. Every one below z is less
  than hz/W, as before.
* Every prime of B/M exceeds M. The largest gap between consecutive
  proper-divisor subset sums of B is exactly its deficiency h.
* For p the smallest prime of z and u the full part of y below p,
  the prefix Bu has deficiency exactly h, including when u=1.

No claim is made that these necessary conditions suffice. This
ordinary proof uses [bridge](bridge.md), [second](second.md) and
the [first return estimate](firstreturn.md), in particular
M>4·10^88, B>M⁴ and h=4426397269208420140782.

## Eliminating the higher center

Write S for the sum of scales below z. Recall WS<hz, and the
initial interval [AS,(T−A)S] formed using proper B digits there.
In the large batch after M, let l be the smallest prime. In fact
proper B digits already cover [l+19,2M]. Indeed the first row of
the [batch construction](bridge.md) covers from l+19 through
2M−h−19 plus the largest batch prime, by the spread ≥h+38.
These are proper B weights, and l≤1.99M. Since WS≥z the translates
by these consecutive digits at scale z join. They include the entire
second window (its lower boundary exceeds AS+(l+19)z).
Consequently

    (T−A)S+Rz < E < AS+Mz.

If d|y and z<d≤Rz, the interval [AS,(T−A)S+Rz] can absorb the
proper M sums at d when 3d≤Rz, and otherwise just the weight d.
Either increases the upper endpoint by at least hz, impossible.
For clarity, if WS<3z, construct the initial interval through Rz
as in resonance, reserving scale d. At least 59 other unused single
weights fit, so the proof still works. The new weights at d are
disjoint by coprimality. This proves upper isolation, and implies
WS≥3z since otherwise 61 scales in [z,WS] would be required.

Now append B times every scale below z after joining the proper M
sums at z. Each weight is ≤BS<2hz and fits. Therefore

    Rz + (σ(B)−A)S < E < Mz + AS.                         (1)

## Where the scale starts

For the product u of the earlier full powers, consecutive divisors
have ratios at most .8B. Indeed a new prime r after a full prefix v
satisfies r<.8Bv by the remaining count <.4h and deficiency ≥h
at Bv. Each copied divisor list scaled by a power of r has the old
ratio bound. If its span does not overlap the next, the intervening
ratio is r/v, proving the induction. A singleton list is harmless.

If u>p, the two divisors of u bracketing p would give scales of y
bracketing z on multiplication by z/p. They have ratio at most .8B,
impossible by the two isolations since RW/h>.8B. Equality u=p is
impossible. Thus u<p. For each prime r dividing z and each d|u,
dz/r is a scale below z. These scales are distinct. Consequently

    S/z ≥ σ(u) Σ_{r|z prime} 1/r,    p>Wu/h.

Let s be the reciprocal sum of all primes of y/u. Any such prime
not dividing z exceeds Rp, by applying upper isolation to z r/p.
We have s<.4h/p and I(y/u)≤1/(1−s)≤1+s+2s². By abundance of By
and deficiency of Bu, writing Δ=2Bu−σ(Bu),

    Δ < σ(B) S/z + 2Bu(.4h/(Rp)+2s²)
      < σ(B) S/z + .81 h²/M.                              (2)

Indeed the error is at most .8h²/(.998R)+.64h⁴/(.998² B).
By (1), σ(B)S/z<h+2AS/z, where AS/z<2Mh/(.998B).
Therefore Δ<2h and Δ is a positive multiple of h, proving Δ=h.

Substituting into (1) gives

    −.81 h²/M − AS/z < E/z−M < AS/z.

This implies the stated relative bound. If l<M then l≤M−2 and
the earlier coverage from AS+(l+19)z alone might not suffice.
Instead translate the whole interval [AS,(T−A)S+Rz] by lz,
an unused weight. This contains E since l>.998M and AS/z<.01.
Thus l>M (M is composite). All later primes of B/M are larger.
No divisor of B below M uses them, so between R and M there is
an actual gap h. The earlier maximum gap bound proves equality.

## An exact test in the other direction

More generally suppose odd M|B with all primes of B/M above M,
gcd(M,B/M)=1, and both deficiencies equal h>0. Suppose y>1
is odd and coprime to B, z|y, and every scale above z exceeds Mz.
Then **any** positive excess E of By satisfying

    (M−h)z+σ(B)S < E < Mz

makes By weird. Indeed no larger scale can be used. The smaller
ones contribute at most σ(B)S, and at z only proper M divisors
can fit. This argument needs no prime-count hypothesis.

For example if h=2g divides 2M and y=qr for fresh odd primes
q<r with r>Mq, set z=q, U=B/g, a=M/g and d=q+1−U>0.
The strict test reduces exactly to

    (2U−a)q < 2d(r+1) < (2U−a)q+2d.

Thus the only possible r is floor((2U−a)q/(2d)), excluding exact
division. Since a and q are odd, exact division is impossible here.
In this sufficient test one may weaken r>Mq to r>E, since
r then cannot participate. No qualifying initial pair and completing
primes have been found.

## Exact necessity at the first scale

Return to the twelve-prime assumptions. If z is the least prime q
of y, the strict window is **necessary** without the A losses:

    Rq+σ(B) < E < Mq.

Indeed S=1 in (1). If E≥Mq then E−Mq is a nonnegative odd
multiple of g below A, because E/g is even and M/g is odd.
If E≤Rq+σ(B) then Rq+σ(B)−E is likewise a nonnegative odd
multiple of g below A. All such multiples are divisor sums of B.
In detail, through R−19 use the proper M interval, and R and M
are attained exactly. There is no odd multiple of g strictly
between R and M. From M+19 through M+R−19 add M to the same
interval. The endpoint M+R is even in units of g and the final
fringe through 2M is covered from l+19 by the batch interval.
Since g>19 this leaves no holes of the required parity. In the
first case add Mq. In the second take the complement in all B
digits and add q times every proper M divisor. Both contradict
weirdness.

In particular for y=qr with q<r distinct primes, z=q is forced.
Otherwise z=r gives u=q and deficiency h at Bq, requiring
q=2B/h=B/g, a composite since m/g is a proper nonunit divisor
(where m is the original core). Also d>0 by deficiency at Bq.
Thus for each q there is at most one r, given by the floor formula.
For r>E that strict window suffices. When r≤E, write f=E−r.
Then f<hq since r>Rq. The interval [A,T−A] at B joined to
proper M digits at scale q covers through T−A+Rq>hq,
as WS≥3q and S=1. Thus f<A is necessary. Here q>A,
so only B divisors can participate in f. The exact extra test
is whether f is missing from their sums. Indeed E<Mq<2r by
r>Rq, so the only usable multiple of r is r itself. The strict
window already rules out any representation omitting r. The
batch interval further leaves only f<l+19 to test.

[Arithmetic checks](onecenter.py) · [Output](onecenter.log).
The finite comparisons test integer inequalities and divisor
ordering, not the existence of a deficiency return.
