# Run 235 — Sublinear excess for large Q inside the moderate range

Let N be weird, P its least prime, Q its greatest, a=log P,
T=P²/100000 and E=σ(N)−2N. Assume P≥440000 and log Q≤T.
For arbitrary exponents we obtain the explicit bound

    E < max(exp(100a log a), Q^(1−1/(2a))).

In particular E<Q when log Q≥100a log a. If P≥exp(110), then
**E<Q^(1−1/(2a)) throughout the moderate range**. Indeed if
log Q≤P use [Run 231](threshold231.md), and otherwise
(1−1/(2a))P>100a log a. This does not give a uniform power saving
as P tends to infinity. The proof below is new and awaits review.

## Retaining enough prime mass

Suppose both inequalities fail, so e=log E≥100a log a>3300 and
log Q≤e/(1−1/(2a)). Use the [Run 232](bound232.md) dyads
[X,2X) from X₀=P²/28. Their total support reciprocal mass is
greater than 1.58/a. First reject every dyad with fewer than

    4 X^(2/3) + 16T/log X

support primes. Their mass costs at most

    4 X₀^(−1/3)/(1−2^(−1/3)) + 32T/(X₀ log X₀) < .14/a.

Indeed after multiplication by a both terms decrease as in
[the numerical audit](audit233.md). At 440000 they are below
.133 and .0052 respectively.

For X>E^(1/3) require also at least 2X/(log X)² support primes.
This additional rejection costs at most

    18/e² + 6/(e log 2) < 9/e

by comparison of the dyadic sum with an integral. Finally reject
dyads whose left endpoint lies in either of the two ranges

    √E/(20 e²) < X < 2√E e,          X > E/(100 e⁴).

The lost primes lie in [√E/(20 e²),4√E e] or above E/(100 e⁴).
Here e denotes log E, including in the polynomial factors.
By [Rosser–Schoenfeld](threshold230.md), the two losses together cost
at most

    (log 80 + 3 log e)/(.49 e)
      − log(1−1/(2a)) + (log 100 + 4 log e)/(.98 e) + 12/e².

For the first interval its lower log endpoint exceeds .49e and
the log width is log 80+3 log e. For the second use the upper bound
on log Q and −log(1−x)≤x/(1−x). The endpoint errors, including
possible lower-end primes, fit in 12/e² since e>3300.
Adding 9/e, the displayed loss is below

    .53/a + (11 log e+24)/e < .99/a.

For the last inequality (11 log e+24)/e decreases, and
log(100a log a)≤3.2 log a for a≥log 440000
(by differentiation or dividing by log a). Thus the coefficient
from the second term is ≤.352+.24/log a<.446.

Choose the **first surviving dyad**. The support from X onward
has reciprocal mass greater than .45/a>8/P. Discards were of
whole dyads, so the chosen dyad still has both applicable counts.

## Window and the two scales

Reserve one prime b. For X≤E^(1/3) use the [audited block](eight234.md)
on n₀=⌈3.99X^(2/3)⌉ other primes. Its radius L is below .42 times
their mass and its span exceeds 2X. Append all remaining primes of
the dyad except b by overlap and call the resulting sum U.
Scaling a disjoint copy by b gives radius B=(1+b)L<X³≤E and span
above 4X² and .16 times the combined mass, as in that proof.

For X>E^(1/3) put l=log X and take n₀=⌈X/l²⌉ instead. The same
progression proof applies because R=X/n₀ satisfies l²/2≤R≤l²,
R>31, l≤.47R and n₀≥63R² (l>1100). Its explicit endpoint estimate
gives L≤(26R²+4R)X≤30X l⁴. Again append the remaining primes
except b. Since X≤E/(100 e⁴), we have L<E. If X≥2√E e then
U−L≥.58 X²/l²>E. The unscaled interval alone represents E.
Otherwise X≤√E/(20 e²). The scaled interval gives

    B=(1+b)L ≤ 90 X² l⁴ < E,

and has the same span guarantees as above since U≥n₀X.

In either scaled case let n be the number of all block primes except b.
Then n≥3.99X^(2/3) and n/16≥3+log Q/log X. The
[Run 232 exchanges](bound232.md) give earlier mass at least
z(n/8)²/(2X)>10z for z≥4X² with N/z≥X, since X₀^(1/3)>1900.
The .16 relative span pays these digits. For N/z<X use the last
digit argument of [Run 234](run234.md), with B<X³≤Q³ and
log N>.09P². This covers the whole proper interval. It contains E
since E≥B and N>B. Complementation contradicts weirdness.
