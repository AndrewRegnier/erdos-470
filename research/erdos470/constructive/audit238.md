# Run 238 — Independent audit of Run 237

**Pass** for the [covered prefix](run237.md) and the two
[desert deductions](desert237.md). This is written review, including
inspection of the probe source, saved log and Lean statements. I ran
no computation or Lean build. I use the block and exchange estimates
of [Run 234](eight234.md), the [Run 236 audit](audit237.md) and
the analytic edge bounds of [Run 221](audit221.md).

Two scope conventions matter. Read the opening missing-sum test
for odd N throughout (at P=2, s=3 the value P+1 equals s).
In the insertion discussion the bounds involving 4B or 4kB use
a failed test at q. The reciprocal bound itself needs only abundance
of N and deficiency of w.

## Shifting the grid and retaining a prefix

For each application fix the grid Y·2^j, j≥0. At Y=q the prime q
belongs to the first cell, outside the base. At Y=y the base already
includes all primes through y, so count only the strict tail. Each
cut keeps whole powers through its threshold and deletes every prime
above it. Thus a discard can charge a truncated cell only for its
surviving primes, and after that discard the cell is empty forever.
Even at a terminal discard the reciprocal charges sum to at most
4Y^(−1/3)/(1−2^(−1/3)) < 19.4Y^(−1/3). The corrections are bounded
by summing 1/(n(n−1)) from ⌈Y⌉, so the total is below 20Y^(−1/3).

The retained block has h≥4X^(2/3) primes and all factors of v are
below 2X. For real X use the integer loss from the smaller endpoints
plus the actual residue pool mass, as in the earlier audit. Before
scaling that mass is ≤2dX, enough to cover all residues from the
new left endpoint. With L the scaled radius, v≥X^h gives
L<X³<v^.002 and log v≥hT>.029P². In increasing order of unused
digits the span stays above .16 of the mass already used. For
z≥4X² with v/z≥X the [pair and triple exchanges](couple233.md)
give more than 10z in distinct earlier digits. Even with repeated
factors the inserted product divides the complementary divisor,
and the removed one divides z, so cancellation preserves divisibility.
Images already in the seed count once. Smaller z fit by initial span.

At failure u=v/z<X, all h complements of block primes are earlier.
Consequently

    2X^(−1/3) ≤ A/v < 1/u + 2X³/v < 1/u + 1/X.

This implies u<√X and A/v<2/u. The loss in I is the reciprocal
mass of divisors disappearing in the cut, all above u. Their distinct
complements are in A. Since the new index is at least one, the
logarithmic loss is also below 2/u. The next retained block has
left endpoint at most u, so the next cut threshold is below √u.
Reading the cuts ≥Y backwards bounds their combined cost by
2∑_{j≥0}Y^(−2^j)≤2/(Y−1). This leaves the full partial cost below
21Y^(−1/3). Each such cut deletes the dense block.

For Y=y this budget is below 1/a, and
21y^(−1/3)+1/P<1/a already at P=440000 with both terms decreasing
after multiplication by a. Thus I(v)>2 exp(−21y^(−1/3))>H+2/P.
If I(m₀)<H, neither a return to m₀ nor a failure with u<y is
possible. In the latter case the divisors through u contribute at
most I(m₀), and u≥P bounds the remainder by A/v<2/P.

## Pooling after an insertion failure

When I(m₀)≥H, the earlier theorem applies to m₀ itself with its own
greatest prime ≤exp T. Then 3T<.002·.029P² pays the starting radius.
At any eligible w, R(w)−2B>w/2, so failure forces
q>w/(2B) with log q>.998·.029P²−log 2>.027P². Success extends
through every copy by the scaled payment in [Route237](Route237.lean).
The formal route requires a positive start and radius, initial
index ≥3/2 and fresh prime groups ≥3. Exclusion additionally uses
B≤N and E≥B.

With Y=q and the strict excess over the proposed tail budget,
multiplicativity gives log I(r)>2B/w throughout for v=wr. This
excludes return to w. At u<q, every proper divisor outside the
scaled set has complement divisible by a tail prime, including
when only part of a prime power is missing. Such digits total

    R(v)−rR(w) = σ(w)r(I(r)−1) > 2rB.

The dense block belongs wholly to r, so r≥X^h>2L. If already used
scaled digits have mass J, the current span is K+J−2L>rB+J.
For any integer target through the remaining scaled mass choose
the largest full scaled sum below or equal to it. The shortfall is
at most rB−1 by the endpoints and old window. Deleting the spent
digits from this representation adds at most J to the shortfall.
Thus the remaining sums, including both endpoints, have consecutive
gaps ≤rB+J. Translating the current interval uses disjoint digits
and reaches R(v)−L. This proves recovery even when the failed digit
alone would leave a gap.

A longest eligible prefix exists by finiteness. A recovery strictly
extends it, with the new index above H by monotonicity. Thus only
at a terminal failure is the budget guaranteed. A represented
divisor scales to N, ruling out perfection and forcing −D(w)<B
in the abundant case. In deficiency, D(w)/(2w)<log I(N/w)
by abundance. The power estimate follows from
(2+.002)/3<.668 and 42·2^(1/3)+4<60. Saturation at one prime
gives D(w)<2w/q for a crossing on any copy. For k tail primes
the product inequality gives D(w)<2wk/q. At 1155, σ=2304 and
379·6=2274, confirming the counterexample to coefficient one.

## Excess and the desert families

The probe processes pending least primes in increasing order, valid
since 1+1/P decreases. Each tail is tested after each prime, and
an unfinished tail aborts. The recorded 1035 pairs agree with
46 choose 2. At 15015 the excess is 32256−30030=2226. The separate
example 1155·383 has excess 2304−6·383=6 and deletion of the largest
prime leaves the greatest proper index, below two.

For the analytic dichotomy, the scale s tends to infinity even if
P stays fixed. Under both weak reverse inequalities, the reciprocal
tail above s^b costs at most 10⁻⁶. The missing mass U therefore
satisfies the stated bound since log I(W)>log 2−1/P. Every internal
receiver divides the positive E because the sender occurs exactly
once. Their product divides E, giving at most log E/log s distinct
receivers. The uniform incoming estimate in Run 221 charges these
at most (C+o(1))10⁻⁶. Absent senders and receivers cost at most
(1+C)U+o(1). Dividing by 1+C would give

    κ/(1+C)−log(b/2) ≤ 1/440000 + 2·10⁻⁶ + o(1),

contrary to the audited strict margin 10⁻⁵. No near-perfect index
or primitivity of W enters this use of the edge bounds.

In the first family the consecutive support through s^2.006
would supply log index log(2.006)+o(1)>log 2. Hence Q≤s^2.006,
and b−2.006=.0065 makes the rank alternative impossible eventually.
Then log E>10⁻⁶s log s>3 log Q. Here log s=T/3+o(1) by the prime
number theorem, so log Q<T eventually.

In the second family the audited expansion gives log(Q/Y) tending
to infinity, hence all primes of [Y,2Y] occur. For p<P²/28,
p≤(log Y)² eventually. Siegel–Walfisz gives a main term at least
Y/((log Y)² log(2Y)) in the progression −1 modulo p, uniformly
dominating the two endpoint errors O(Y/log⁵ Y). The primes r
so obtained can serve several p. Each distinct small p divides E,
so the prime number theorem gives log E≥(1/28+o(1))P²>3T.
The earlier crossing estimate gives log Q≤T. In both families
weirdness would force E<q₀³≤Q³ by Run 236, so abundance implies
semiperfection for sufficiently large P. These are asymptotic
conclusions with no effective threshold claimed.

Finally, E<s excludes any receiver in W, and squarefreeness gives
2^ω(N) dividing σ(N). For fixed deficient M the positive remainder
condition is equivalent to 0≤σ(M)−1−QD(M)≤s−2. When D(M)≥s
this forces the displayed floor, with primality, ordering and the
remainder still to be tested.
