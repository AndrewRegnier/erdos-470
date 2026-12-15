# Run 236 — Audit of propagation and absolute excess

**Pass** for [propagation](run235.md) and [absolute excess](excess235.md)
under their stated assumptions. This is a written check using the
[reciprocal-prime estimate](threshold230.md) and the
[Run 234 block audit](eightaudit235.md). I inspected the statements in
[Last235](Last235.lean) without rebuilding. Neither argument rules out
weird numbers with smaller excess.

## Shared constants and integer endpoints

Keep P fixed on passing to divisors. Put a=log P, T=P²/100000 and
X₀=P²/28. The Euler correction and the primes below X₀ leave the
[Run 232](bound232.md) lower bound M for abundant inputs. In fact
aM>1.6661−.0771>1.58 by the first term of the log series and
1/a+a/P+a/(P−1)<.0771. For the first rejection test, multiplication
of the two geometric sums by a gives decreasing terms proportional
to a exp(−2a/3) and a/(2a−log 28). At P=440000 they are below

    52/(1900·.206) < .133,     .00896/1.74 < .0052.

Here X₀^(1/3)>1900 and log X₀>1.74a. Thus the cost is below .14/a.

Since X can be nonintegral, use the following explicit integer radius
in both proofs. If c is the sum of smaller trade endpoints, W the
progression span and H the residue pool mass, every integer in
[c+H,c+W] is covered. Subtract a pool sum in the requisite residue
class, of size at most H. The total mass is 2c+W+H, so L=c+H is
already symmetric. Since H<2dX and W≥(2d+4)X, the span exceeds 4X.
Appending unused primes preserves L. With R=X/n₀ the trade budget
gives L<(26R²+4R)X<.42n₀X by R>31 and n₀≥63R². For
n₀=⌈3.99X^(2/3)⌉ these hypotheses and log X≤.47R follow as in
the block audit. The combined loss is below 1.26X³/R<X³.
The scaled and unscaled digits are distinct proper divisors.

After reserving b the count gives n≥3.99X^(2/3) and
n≥48+16T/log X. The [exchange argument](audit235.md) applies to
the entire unreserved set, including appended primes. Its mass factor
n²/(128X)≥3.99²·1900/128 exceeds 10, so relative span above .16
suffices. For z with v/z<X the distinct earlier digits v/s for
support primes s≥X contribute more than 8v/P whenever the retained
mass exceeds 8/P. Since z≤v/P and 2B<v/P this pays z. To instantiate
Last235.cover use ⌈X⌉ for the natural threshold, since v/z and all s
are integers. Last235.spacing requires a nonempty central interval,
supplied by the initial positive span.

## Propagation

For I(v)≥2−2.01/a the extra log cost times a is at most
1.005/(1−1.005/12.99)<1.1. Thus the initial tail exceeds .48/a
and the first qualifying tail exceeds .34/a>8/P, since P/a increases.
Removing one full prime power deletes at most one of the more than
.48X₀/a distinct tail primes. The remaining log size exceeds

    (.48·1.74/28)P²−2a > .029P².

This also holds with no deletion and implies 2Q³<v/P. Applying
coverage at N gives E<Q³ by complementation. For each p dividing N,
pD(N/p)=σ(N/p^k)−E>0 with k the full exponent, so every proper
divisor is deficient. For proper v in the stated wider range,
qD(v)=σ(v/q^j)+D(vq)≥exp(.029P²)−E for any allowed next prime q.
Hence G*(v)/D(v)<2 exp(4T−.029P²)<exp(−.028P²).

For a chain starting at I(m)≥2−2/a, monotonicity and 2a/P<.01
give I(C)>2−2.01/a for C=w/q^j. The proof even works directly from

    q^(j+1)G*(C)/w = qG*(C)/C < exp(4T−.029P²) < 1/4.

The old span exceeds w/2 because 2B<w/P. The scaled layer has
exactly the new proper digits of valuation j+1. Its total divided
by w is q(I(C)−1)>1, so after overlap the remaining digit w fits.
The old loss survives at every step, including repeated primes.
Deleting Q's full power leaves index above 2(1−1/Q), so the first
threshold prefix is proper. Its own largest prime bounds the starting
loss by q₀³. The [Run 215](descent215.md) prefix also meets both
requirements asymptotically by its index estimate and B≪q^(5/2).

## Absolute excess

Write e=log E≥100a log a>3300 under simultaneous failure. The extra
count test costs at most 18/e²+6/(e log 2)<9/e by the first term
plus the integral on a log grid of step log 2. The two range cuts
have lower log endpoints above .49e and .98e respectively, since
log 20+2 log e<.01e and log 100+4 log e<.02e at 3300 and thereafter.
If the upper tail starts beyond Q its cost is zero. Otherwise the
four reciprocal-prime endpoint errors cost at most
(.49^(−2)+.98^(−2))/e², and two lower endpoint primes cost at most
2 exp(−.49e), well within 12/e² together. The upper tail uses
log Q≤e/(1−1/(2a)), giving a term at most 1/(2a−1)<.53/a.
For the remaining terms,

    3/.49+4/.98 < 11,
    9+(log 80)/.49+(log 100)/.98+12/3300 < 24.

The function (11 log e+24)/e decreases. At the lower endpoint use
log(100a log a)≤3.2 log a, since 2.2t−log t>log 100 for
t=log a≥2.56 by monotonicity. This gives coefficient at most
.352+.24/2.56<.446. Thus .45/a remains after all cuts, and the
first surviving dyad has at least that much support from X onward.

For X>E^(1/3), l=log X>1100 and X>63l⁶ by monotonicity of
exp(l)/l⁶. Hence n₀=⌈X/l²⌉ fits after reserving b, with
l²/2≤R≤l², n₀≥63R² and l≤.47R. The block bound yields
L≤30Xl⁴≤.3E since l<e. For X≥2√E e the upper endpoint exceeds
.58X²/l²>2E. In the other surviving range X≤√E/(20e²),
B≤90X²l⁴≤.225E and B<X³ since X>90l⁴. Both scaled cases
have span above .16(1+b)n₀X>4X². The shared payments exhaust
the proper digits, with log N>.09P² from 1.58·1.74/28>.09.
Thus E is represented in every case, a contradiction.

The strict maximum bound gives E<Q even at log Q=100a log a.
For a≥110 and log Q≤P, [Run 231](threshold231.md) gives exponent
.8<1−1/(2a). Above that range (1−1/(2a))P>100a log a since
exp(a)/(a log a) increases there. This proves the second corollary.
