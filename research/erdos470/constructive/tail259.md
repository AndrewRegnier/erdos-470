# Run 259 — An explicit infinite bound and a limitation of the sieve

For 2σ(z²)=3(z²+1) with z squarefree and P(z)≥7, the result is
**inconclusive**. The upper bound below is 0.772665 for the tail
alone. Together with the finite bound 0.398168 this gives 1.170833,
exceeding log(3/2) by about 0.765368. These numbers bound the
certificate, not the actual mass. Even optimizing the sieve levels
separately in the dyadic estimate below cannot fit the remaining
budget of about 0.0072972.

For g=5 the square equation 3σ(z²)=5(z²+1) is impossible by
parity. For g=7 the equation 4σ(z²)=7(z²+1) fails modulo 4
because z is odd.

## Setup

Use [Run 258](run258.md) only for the necessary support conditions
and its [finite bound](verify-258.log). There is one exceptional prime
at least 73. Ordinary primes p are 11 mod 12. They avoid both roots
of p²+p+1 modulo each prime r≡7 mod 12. The contribution to
log I(z²) of the exceptional prime and ordinary p with p−1≤Y,
Y=214748364800000000, is below 0.398168. The earlier bound above
1.56·10¹⁵ primes was conditional on the common 3-power indices,
which include cubefree squares. It did not apply to general squares.

For r≥5 prime put w(r)=3 at r≡7 mod 12 and 1 otherwise.
Let G(Q) be the sum over squarefree d≤Q coprime to 6 of the
products of w(r)/(r−w(r)) over r|d, including 1 at d=1.

## A uniform Euler product estimate

Put h(d)=∏_{r|d}2/(r−3) for squarefree d supported on primes
7 mod 12, zero otherwise. Write H(s)=Σ h(d)d^(−s). We use

    0.692 < √s H(s) < 0.788       (0<s≤81/512),
                     < 0.743       (0<s≤20/512).

Here are the details of the [rational calculation](euler259.py)
and [bounds in millionths](euler259.log). With t=r^(−1−s),
use the zeta and L functions at 1+s omitting 2 and 3. The three
real characters on the units modulo 12 have positive classes
{1,7}, {1,5}, {1,11}, respectively. Euler factors give

    H(s) = √(ζ₆ L₃/(L₄ L₁₂)) ∏_{r≡7 mod 12} C_r(t),
    C_r(t) = (1+2rt/(r−3))(1−t)/(1+t).

Indeed the square root contributes (1+t)/(1−t) at those primes
and 1 elsewhere. C_r increases from 1 to 1+4/((r−3)(r+1))
on [0,1/r], by differentiation. The log of the product after
199 is bounded by 4/208²+4/(12·208)<0.00171, summing over
211+12j. For its square use exp(0.00342)≤1/(1−0.00342).

On each grid cell [i/512,(i+1)/512] bound each power by
its endpoint values. Nine outward-rounded square roots of
1/n at scale 2⁷² followed by outward-rounded multiplication
enclose n^(−i/512). For sζ, sum through N=1200 and bound the
scaled tail between (N+1)^(−s) and N^(−s) by integration,
then remove the two Euler factors. Each L tail is bounded
by 2/N by partial summation since N is a full period boundary
and all subsequent character partial sums have magnitude ≤2.
All intervals are rational, including the limiting cell at zero.
No exceptional-zero estimate or implicit constant enters.

## Lower bound for the sieve denominator

For L=log Q≥17,

    G(Q) ≥ Σ_{dn≤Q, (n,6)=1} h(d)/n
         ≥ (1/3) Σ_d h(d) (L−log d)₊
         > 0.113 L^(3/2).

For the first inequality group by rad(dn) and remove the product
cutoff inside each group. At a prime with w=3 the local mass
is 1/(r−1)+2r/((r−3)(r−1))=3/(r−3), and elsewhere it is
1/(r−1). For the second, the harmonic sum over n≤y coprime to
6 is at least (log y)/3. For y≤3 use the first term. Above 3
use partial summation with the count ≥1 through 3 and ≥u/3−2/3
afterwards, by the six residue classes.

For u≥0 the function

    (exp(−5u/2)−exp(−2)exp(−u/2))/(1−exp(−2))

lies below (1−u)₊. It is convex on [0,1] with the same endpoints,
and nonpositive beyond 1. Take u=log d/L. The coefficient of
L^(3/2) is at least

    (0.692/√2.5 − exp(−2)·0.743·√2)/(3(1−exp(−2))) > 0.113.

The two grid ranges apply since 2.5/17<81/512 and 0.5/17<20/512.

## Summing the infinite tail

For x=Y·2^j, x<u≤2x, apply the additive large sieve as in
Run 258 to x<p−1≤u only. This reset matters since the
sieve level eventually exceeds the original cutoff. For Q≤x
all counted primes exceed Q. In the variable (p+1)/12 the
length is at most (u−x)/12+2, hence the count is bounded by

    ((u−x)/12+2+Q²)/G(Q).

Partial summation on the block bounds Σ 1/(p−1) by

    (log(2)/12+(Q²+2)/x)/G(Q).                               (1)

Use Q=floor(√x/16) so log Q≥(log x)/2−log 17≥17+j log(2)/2.
As log I(p²)<1/(p−1), summing the decreasing majorant by the
first term plus its integral gives

    ((0.694/12+1/256+2/Y)/0.113) ·
    (17^(−3/2)+4/(0.693√17)) < 0.772665.

## Why changing Q alone cannot close the gap

The following lower bound concerns the **upper-bound expression
(1)**, never the actual prime sum. For L=max(16,log Q) and
s=1/L, Rankin's bound gives G(Q)≤e F(s), where

    F(s)=∏_{r≥5 prime} (1+w(r)r^(−s)/(r−w(r))).

The local ratio F/(ζ₆ H) is bounded by 1+3/(4r(r−3)).
At w=1 its increment is t(1−rt)/(r−1). At w=3 the increment
is 3t(1−rt)/(r−3+2rt). Thus the product of ratios is below
1.312 by summing 3/(4n(n−3)) over all integers n≥5.
The two progressions coprime to 6 give ζ₆≤1.2+1/(3s)
by the first terms and integrals. Consequently

    G(Q) ≤ e · 1.312 · (1/3+1.2/16) · 0.788 · L^(3/2)
         < 1.2 L^(3/2).

If Q≤√x then L≤(log x)/2. If Q>√x use the Q²/x term
and monotonicity of Q²/(log Q)^(3/2). Either way (1) is at
least (log 2)/(14.4·((log x)/2)^(3/2)). Its sum is at least
the integral 2^(5/2)/(14.4√log Y)>0.062. Combined with
the existing finite charge 0.398168, even that floor exceeds
log(3/2). This does not preclude a sharper finite computation,
a different sieve or joint use of the prime factors.

For example, fixing u=z/p gives Φ₃(p) dividing u²+p for
ordinary p by multiplying z²+1 by p and using p³≡1.
Hence Φ₃(p) divides u⁴−u²+1. The forbidden residue classes
this supplies depend on u, so one cannot add them as a
uniform exclusion for all ordinary primes in the sum above.
