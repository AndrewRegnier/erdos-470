# Recovering primes from both sides of a factorization

Let ρ=1.8019377358… be the root above 1 of
ρ³−ρ²−2ρ+1=0. Put L=log X, D=log L, T=log log D, using natural
logs and X sufficiently large. For any Y≥1 the number of abundant
n≤X without a perfect divisor and with σ(n)−2n≤Y is at most

    Y √X exp(−D (T−log T)/(2 log ρ) + O(D)).                     (1)

This raises the coefficient in [balancedrank](balancedrank.md)
from 0.72134… to **0.84909…**. In particular for odd solutions
of σ(n)=2n+2 the sum of exp(c D T)/√n, with D,T evaluated at n,
converges for every c<0.849094, omitting small n. This follows by
dyadic summation since D grows as the log of the dyadic index.

For the same odd solutions a stronger bound holds when the number
k of primes occurring to exponent exactly one is at most D/log 2:

    count ≤ √X exp(−(log X)^.15).                                (2)

More generally for fixed α≥0 and 0<β<1−α log ρ one can use k≤αD
and exponent β instead of .15. Even and higher odd exponents are
unrestricted. In (2) a bounded additive change in k is harmless.

Every odd excess-two solution is weird, since the complement of a
representation would sum to 2 using distinct odd divisors. Every
proper divisor is deficient: a perfect one gives a representation
by scaling, and an abundant one forces excess at least the odd
quotient ≥3 by scaling all its divisors. These arguments count
possible solutions and cannot rule out individual witnesses.
Ordinary analytic proof for review outside Lean.

## A restriction independent of the shifted-prime sieve

Work first on X/2<n≤X with every proper divisor deficient and
0<σ(n)−2n≤Y. Write n=H p₁⋯p_k with H the product of all full
powers of exponent ≥2 and the other primes in increasing order.
Assume k≤D². Let D⁴≤W=o(L). Except for

    O(Y √X exp(−W))                                             (3)

integers on the interval, we claim

    L ≪ W ρ^k.                                                  (4)

Constants are absolute. Use the following two facts from the
[congruence and prefix argument](multishift.md). First, for a
unitary divisor d, fixing d leaves ≤Y(1+X/d²) completions.
Second, in a dyadic bin B≤H<2B, a unitary divisor V containing
H and all primes below a linear prime p in [P,2P), with V in
[Z,2Z), has at most

    O(L^8 G₀ P^−.15 Z/√B)

possible values when P>L^200 and G=gcd(Hw,σ(Hw)) in [G₀,2G₀),
where w is the product of the linear primes below p and p is
omitted from V. This is estimate (3) there for the binary step
used below. It does not depend on the size of the crossing threshold.

For clarity, H≥√X costs O(Y X^.4 L²) as there. For H<√X and
B>exp(200W), cross √(XB)exp(−2W) in binary order on subsets
of the linear primes, always including H, smallest prime as low
bit. The threshold exceeds H since H<√X and W=o(L). At the first
crossing the preceding value V drops w and adds p, where
p/w≤2Hk/G by saturation at Hw. Thus

    V ≥ √(XB)exp(−2W) max(1/(2P),G/(4Bk)).

Counting V in a bin of scale Z trivially costs O(Z/√B) by the
powerful integer bound. Multiplying by the completion estimate,
the unit term costs O(Y√X exp(−2W)). For P≤exp(100W) the second
term costs O(Y√X exp(102W)/B). Otherwise use the stronger count
for this term, costing O(Y√X L^8 k exp(2W) P^−.15), with G₀
cancelled. Polynomially many bins in L are absorbed in (3).

Hence H≤2 exp(200W). Now cross √X, again retaining H on the
enumerated side. The preceding V and n/V are both within factors
exp(210W) of √X by the same step bound. Color the linear primes
according to these two sides. Each side is a unitary divisor.
No distributional assumption is made on the colors.

## What one side can recover

Write x_j=log p_j and S_i=∑_{j≤i} x_j with S₀=0. For j<k put

    g_j=min(x_j, x_{j+1}−x_j).

For either side C and every i<k, let J be the indices j≤i on
this side. For nonempty J put l=max J. Apart from an exceptional
set of size (3), simultaneously

    ∑_{j∈J} g_j ≤ ∑_{j<l, j∉J} x_j + 1000W.                    (5)

To see this, specify k, the colors, i, the side, and dyadic bins
for the p_j and for the chosen side d. This costs exp(O(D³)).
Write P_j for the lower endpoints and Z for the side endpoint.
If (5) fails, enumerate H (at most 2 exp(200W) possibilities)
and the missing earlier primes j<l outside J, at cost at most
∏_{j<l,j∉J}2P_j for the latter. Enumerate the part of d outside
H and J as a single integer at most 2Z/∏_{j∈J}P_j. If d does
not contain H, this just removes J from d.

Recover the selected primes in increasing order. At step j, the
full prefix A=H∏_{v<j}p_v is known. Every acceptable p_j satisfies

    2−2k/P_{j+1} ≤ I(A)(1+1/p_j) < 2,       I(A)=σ(A)/A.

This follows by deficiency of the proper prefix and saturation
of the remaining primes. On [P_j,2P_j) the derivative in absolute
value is ≥1/(4P_j²), leaving at most min(P_j,1+8kP_j²/P_{j+1})
integer choices. Relative to P_j this saves exp(g_j) up to an
O(k) factor, including the case of coincident bins. No guessing
of later primes is needed. Dyadic rounding and all these factors
cost exp(O(D³)). Thus the count of possible d in violating bins
is at most Z exp(−800W+O(D³)), using any violating representative
for the scale comparisons. Since Z and X/Z are O(√X exp(210W)),
the completion bound gives (3) after summation.

## Combining the two colors

At horizon i<k, apply (5) on both sides, treating an empty side
as zero. The charged primes are disjoint and all have index <i.
Consequently

    ∑_{j≤i} g_j ≤ S_{i−1}+2000W.

On the other hand x_j≤S_{j−1}+C for C=log(2kH) by integrality
of the prefix deficiency and saturation. Thus

    g_j ≥ x_{j+1}−S_{j−1}−C.

Indeed the second entry of the minimum satisfies this by the
bound on x_j, and the first by x_{j+1}≤S_j+C. Summing and using
x₁≤C gives

    S_{i+1} ≤ S_{i−1} + ∑_{j=0}^{i−1} S_j + O((i+1)W).          (6)

The two-step delay is essential. No term on the right includes
the prime at index i. For k=0 the small H case is empty.

The positive recurrence gives S_i≪Wρ^i. Explicitly take a fixed
K large enough and majorize by A W ρ^i − K W. The geometric part
satisfies (6) without the error since 1+ρ/(ρ−1)=ρ² and we can
extend the geometric sum backwards. The subtracted constants on
the right total (i+1)KW, absorbing the error and leaving ≥KW
to subtract on the left for i≥1. Choose A to handle i=0,1.
As log n=S_k+log H, this proves (4).

## Consequences

For (2) choose β' strictly between β and 1−α log ρ and take
W=L^β'. Then (4) is impossible. For the numerical version
1−log ρ/log 2>.15. Sum (3) above √X using the same argument
at each dyadic scale, since its log log varies by O(1). Below
√X apply the dyadic argument down to X^(1/3) as well, then
count the rest trivially. The slack β'−β absorbs constants.

For (1) take W=D⁴. The preliminary reductions and shifted-prime
sieve of [balancedrank](balancedrank.md) with a=T already remove
k≥20TD and H>2L^(200T) at cost Y√X exp(−TD+O(D)). They give
M(n)≤L^(1200T) outside the same cost, where M is the product
of selected small primes in the shifted linear factors there.
Among the remainder (4) gives k≥(D−O(log D))/log ρ. The second
balanced crossing in that proof therefore has a side containing
at least D/(2 log ρ)−O(log D) linear primes. Repeat its estimate
(6) with the same weight and log z=T−log T. This yields (1)
on primitive dyadic intervals. The earlier sum over dyadic intervals
and then over multiples of minimal abundant divisors is unchanged:
writing n=tv forces E(v)≤Y/t, so the weights t^(−3/2) sum.
The coefficient 1/(2 log ρ)<1 keeps the preliminary cost smaller.

[Finite controls](splitdecode.py) · [Results](splitdecode.log).
The checks cover the two-color arithmetic, actual prefix intervals,
and rational enclosures of the constants. They do not certify the
asymptotic dependencies or provide an effective starting X.
