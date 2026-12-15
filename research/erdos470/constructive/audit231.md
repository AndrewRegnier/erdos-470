# Run 231 — Written audit of the Run 230 excess and separation bounds

The [explicit excess theorem](run230.md), including its primitivity
conclusion, and the [finite separation theorem](cluster230.md) hold
under their stated hypotheses. This review takes the reciprocal-prime
estimate cited in [the threshold note](threshold230.md) and the
[Run 227 product bound](run227.md) as inputs. The review covers the
written arguments. The Lean build and search ledgers are outside its
scope.

## Block and propagation

With `E ≥ Q^(4/5)`, the fraction of `log Q` up through `E^.85`
is at least `.68`. This gives the second mass cutoff. The exclusion
of `[E^.45, 2E^.52]` ensures that a retained prime can occur in a
dyad only when its left endpoint satisfies `X ≤ E^.45` or
`X > E^.52`. Below the first qualifying dyad, all retained mass
belongs to dyads charged to the geometric error. This gives the
strict `.10` lower bound for support mass at and above `X`.

At the start of phase `g` the progression has at least `Rg`
increments of step `d`. A bin pair gains between `g` and `Rg`
increments, so each trade fits and `R` trades reach at least `2Rg`.
While `dRg < 2X`, the bucket count is at most `4X/R`. Here
`R ≥ X^.06`, so this is below `n/2` by the bound on `n` and
`log X ≥ 420`. The total commitment bound leaves more than half
the primes available for all the bin pairs, the extreme-pair trades
and the residue lift. In the extreme-pair step the gap is below
`X` and the current span is at least `2X`, so the trade again
fits. Each lifted endpoint loses at most the total committed mass.
Appending the unused primes preserves that bound and leaves the
stated consecutive interval.

For `X > E^.52` the prime interval contains `E`. Otherwise the
interval from the two disjoint copies has radius `B < E` and span
greater than both `4X²` and `2B`. In the branch `E ≤ exp(P)` the
reserved prime `b` guarantees properness of every added product
from the unreserved primes, and the degree bound makes the mass
at each degree pay for the next. In the branch `Q ≤ exp(P)` and
`E ≤ .04N`, the distinct exchange images lie strictly below `z`.
Each is either an initial digit or has already been processed.
The processed interval has span equal to its digit mass minus
`2B`, hence at least half its mass. When `N/z < X`, the earlier
complementary digits have mass greater than `.10N` while
`E+B < 2E ≤ .08N`. The same mass is available at exhaustion.
Either route represents `E` and complementation represents `N`.

## Primitivity

Every abundant divisor of a weird number is weird by scaling,
and a perfect divisor would also scale to a representation. Take a
minimal abundant divisor `M`. Each `M/p` with `p | M` is deficient,
and raising a prime exponent by one multiplies the index by at
most `1+1/p`. Thus `I(M) < 2(1+1/P)` for the original least prime
`P`. Under `Q ≤ exp(P)`, every divisor with least prime `P′` and
greatest prime `Q′` inherits `Q′ ≤ exp(P′)`. This gives the first
application of the small-relative-excess estimate, to `M`.

If `M < N`, choose `r | N/M` prime and write `M=r^a C` with
`r ∤ C` and `a ≥ 0`. The divisor `V=rM` is abundant and weird.
It satisfies `I(V) < 2(1+1/P)² < 2.04`, so the same estimate
applies to `V`. The geometric sum identity gives
`E(V)=rE(M)+σ(C) ≥ C` even when `a=0`. Euler saturation gives
`ω(M)>(P−1)log 2`, and `C` retains at least `ω(M)−1` distinct prime
factors. Hence `log C ≥ (ω(M)−1)log P > P ≥ log Q`, contradicting
`E(V) < Q^(4/5)`. Thus `N=M` and every proper divisor is deficient.

## Finite separation

The ordered shifts have gaps at least one, so the deviations
from the consecutive comparison points increase and sum to zero.
The supporting-line inequality therefore applies to both adjusted
convex functions. The pairwise variance formula with gaps at least
`2(l−i)−1` gives the stated uniform bound. For `j=3` the two
adjacent gaps total at least three, giving the variance excess
`8/3`, and when all three exponents are nonlinear both gaps
are at least two, giving `6`. In each case the curvature gain
after subtracting the finite-exponent corrections exceeds both
`j³/(100p³)` and `1/(2p³)`. The latter gives `E>m` since
`M ≥ mp³`.

When the actual mean exceeds the comparison mean, their difference
is at least `1/(2jD)` because their denominators divide `j` and
`2D`, respectively. The derivative therefore contributes more than
`.49/(Dp²)` to the deficit in the comparison product, exceeding
the positive correction bounded by `1.01/(6Dp²)`. This verifies
the stated negative alternative. For a proper initial cluster,
full-power minimality forces deficiency. Euler saturation then
requires the omitted primes to contribute reciprocal mass above
`1/(8Dp²)` to restore abundance. If those primes are above `Y`,
multiplying this mass bound by `Y` gives the stated count bound.

At a Run 227 failed prefix, `pB>H+1` and `H∼m` give
`k ≥ pD/(2m) ≫ D/B`. When `D/B` diverges, the product bound is
eventually smaller than `D³/(400m³)`, so neither alternative
of the separation theorem is possible for a narrow full tail.
This application is asymptotic and retains the failed-prefix
hypotheses. In the finite tiny-excess application, the least prime
of `N` is at most `m` when `m>1`. Therefore the assumed excess
below the least prime rules out `E>m`. For `m=1`, the odd spacing
bound `j≤1+w/2` and narrowness give reciprocal mass below `1/2`,
so Euler saturation rules out abundance. These applications retain
the finite theorem's `p ≥ 1000` and `j ≥ 3` hypotheses. The excess theorem gives
primitivity under `Q ≤ exp(P)`. The separate `E ≤ exp(P)` branch
gives the excess bound with arbitrary `Q`. Unrestricted Erdős
470(i) and the uniform-fourth-power rank conjecture remain open.
