# Written review of Run 261

[Run 261](run261.md) passes written review subject to the recorded
computer checks. Its conclusion is that every odd weird number with
at most nine distinct prime factors is divisible by 3. The arbitrary
rank statement requires a specified divisor and a bound on the new
primes. Neither result resolves existence.

I checked the reductions, sources and outputs for these claims and
verified all 29 [manifest](run261.sha256) digests. I did not repeat the
searches or verify a Lean proof. The least-prime-3 samples are outside
this review. The C++ logs count input rows without identifying them,
so their use of the recorded seed file relies on the stated invocation.

## Support and intervals

The first six primes starting at 5 give saturated index 323323/165888
below 2. The [tree log](tree261.log) bounds even fourteen primes
starting at 7 below 2. For ranks seven through nine starting at 5,
pad shorter lists to nine and replace any suffix by the smallest
possible primes. Each operation increases or preserves the saturated
index. Thus [seed261.py](seed261.py) may stop at the first failing
choice and its length check guards table exhaustion. The independent
[combination loop](verify261.py) bounds the seventh prime using
the smallest first six and three consecutive final primes. Its table
reaches a failing triple. The four prefixes already above 2 at saturation
explain why a finite list of eighth primes based on support alone
would be insufficient.

The [seed file](seed261.log) contains 98 distinct increasing rows
with G=4 and maximum B=58. After the bitset stage the test x≤t−399
suffices to extend any verified interval with B≤200. The interval
merge separately checks coverage at 58, consecutive differences and
the width bounds. For any sorted digit list the maximum positive
difference of digit minus preceding total gives the largest spacing.
Each such gap survives later digits, and adjoining a translated copy
creates no larger gap. This justifies the deletion checks.

At fixed B, scaling proper divisors gives W(km)≥kW(m). For m=p^a c
of radical r, the proper digits of r/p scaled to c total more than
c/5. Remaining proper divisors of c are at most c/5, so adding them
cannot increase spacing. Hence the new block at mp, consisting of
proper c digits scaled by p^(a+1), has spacing at most
(m/r)p²G(r/p)≤W(m) and total greater than pm/5≥m. Its translates
join the central intervals and preserve the old spacing bound in
the two outer tails. The enlarged width admits the remaining digit m.
For a fresh q, the block at step j has spacing at most
4q^(j+1)≤W(mq^j) whenever 4q≤W(m), and total q^(j+1)R(m)>mq^j
even for q=3. This proves the induction for full prime powers.

## Signed bounds and two insertions

Fixing an open exponent replaces the factor p/(p−1) by its actual
index at the minimum. Raising its minimum changes the local sum h
to ph+1 and leaves the upper index unchanged. These branches partition
the box. A nondeficient minimum needs only its own test because the
next increase adds at least the divisor sum of all other blocks to
the excess, greater than 199. For positive g=2v−u every completion
on that support has deficiency at least gn/v.

[scope261.py](scope261.py) uses the strict cutoff gn>22v.
[floor261.py](floor261.py) uses gn>10v on final supports. Before
insertion, the minimum nq has excess s−Dq, giving the lower endpoint.
The upper index uq/(v(q−1)) must reach 2−10/(nq), implying
gnq≤2vn+10v(q−1)/q≤2vn+10v. Both integer roundings are safe.
The two logs list all 98 seed rows in order and reach DONE, with
29,735 prime trials in the latter. The [independent walk](verify261.log)
requires gn>22v before inserting or dismissing the pending base.
At a zero upper deficit after insertion or an otherwise unresolved
fully fixed deficient leaf it requires a composite last base. The sole
printed near equality has even base 5909760. This overcount therefore
also covers the prime cases.

With k pending primes and least q, abundance forces
1−k/q≤∏(1−1/p)<1−D/(2m). Thus 4q<8km/D for D positive.
The floors 23 and 11 at k=2 and 1 give 4q≤8m/11≤W(m).
A nondeficient earlier prefix has E≥200 and pays by the interval,
since R−E=m≥B. Its payment scales to every multiple. The same
interval pays E≥58 at rank nine.

## Low excess traversal

In [nine261.cpp](nine261.cpp) every divisor through 57 of the
minimum persists as a proper divisor. A 64-bit unsigned bitset suffices
since all shifts are positive and at most 57. The gcd of the minimum
and the fixed local sums' product divides every completion's excess.
Even and fourfold factors imply the masks for even E and E≡2 mod 4
respectively. Skipping a mask update on a raise only retains extra
possibilities. The endpoint recomputes actual holes.

With pending primes the same lower endpoint applies with 57 replacing
199. The product inequality using u/v gives gq<2kv, explaining the
strict upper rounding. If insertion is deferred, the split restores
the parent's block on return. At full support g≥0 rules out abundance.
The first insertion uses a guarded odd sieve and the second only
requires that every prime pass. The recorded bounds fit Ubuntu's
64-bit unsigned long, including p² in the sieve. The oversize branch
is unreachable at the logged peak.

[inverse261.cpp](inverse261.cpp) shares these operations. Its strong
prime tests use wide modular multiplication. Expanding the two local
geometric sums gives the stated determinant identity, whose product
at a deficient minimum is already below its value at E=57. The
single-power inversion tests exact divisibility, the lower bound and
pure powers for every surviving target. Both [direct](nine261.log)
and [variant](inverse261.log) logs contain rows 1 through 98 in order,
reach DONE and report zero hits. The latter also completes 88,362
inversion calls without the separate hit exit. This is a cross-check
with shared code, leaving the direct traversal central to the evidence.

## Arbitrary rank

The interval induction only needs coprimality for each new prime.
The seed powers need not be initial in numerical order. At a first
failure 4q>W(m) gives q>2m/11, hence D<11k by the product inequality
when D>0 and directly otherwise. For the older rows the [previous
review](audit261.md) gives the same width comparison at B=51.

For 3∤N and h=gcd(N,E), the integer lcm(r,h) divides N and has
gcd exactly h with E. Its divisors through E are proper in N.
[common261.py](common261.py) exhausts odd h dividing E prime to 3
and tests those digits once each. E=1 is always paid. The
[recorded pairs](common261.log) agree with the stated lists and the
additional restriction E≡2 mod 4 when 4 divides σ(N).

Finally a sufficiently large first new prime leaves a genuine gap
above σ(r). Divergence gives eventual abundance, and deleting the
largest prime maximizes the index among proper divisors of this
squarefree product. That deletion precedes first abundance and
cannot be perfect by divisibility of σ by 4. Thus primitivity alone
does not supply the jump condition or locate E in the gap.
