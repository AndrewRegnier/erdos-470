# A square paired with a fourth or higher power at excess two

Let N=U p^h q² be odd, with p and q distinct primes, h≥4,
gcd(U,pq)=1, and σ(N)=2N+2. Then

    q ≤ 100 U^(7/5),      N ≤ 4000000 U^(41/7).

In particular, combining with the [cube case](cubeshift.md) and the
[other pairs](twopowers.md), every odd solution with exact powers
p^h and q^a for h≥3 and a≥2 satisfies

    N ≤ 4000000 (N/(p^h q^a))⁶.

There is no restriction on the other prime factors. The constants
are sufficient and can be worse than prior bounds for small U.
The proof is elementary, with symbolic checks and no Lean verification.

## First reductions

Set P=p^h, S=q²+q+1, s=σ(U), d=2U−s, E=dp−2U. The local E
is distinct from the excess. Use the positive integers L,F,J of
[twopowers](twopowers.md), which satisfy

    L=2U(p−1)−Eq,       Lq²=ps+J(q−1),       J≤3Uq²/P,
    LP=qs+F(p−1),       FS=2UP+2q,            P≤3Uq²,
    F=L(1+p+⋯+p^(h−1))−dq+2U.

Also 0<s<2U since every proper divisor is deficient. If P>4Uq,
then ps/q²>1/4 by the second identity. Hence q²<8Up, P<24U²p
and p≤3U^(2/3). This gives q²<24U^(5/3) and N<1728 U^(16/3),
sufficient. Assume P≤4Uq. If q≤100 U^(9/7), the result follows
from N≤4U²q³. We now work throughout with

    q>100 U^(9/7),    P≤4Uq,    η=U²p/q²<1/1000,

the last inequality following by taking fourth powers and p⁴≤P.

As in twopowers, q>10U gives E≥1 and q<2Up, hence p>50.
Since p⁴≤4Uq we have p<q/2. In particular

    E<2Up/q,      d<3U/p,      q²≤2UP+2q,      P>q²/(3U).
    F≤3UP/q²,     L≤4Uq/P<12U²/q,              Eq≥Up.

For the L bound, ps/q²<1/4 since P≤3Uq² and p³≤P.
Absorb this term into L/4 in the formula for Lq². The lower
bound on Eq follows from Eq=2U(p−1)−L and L<.12U.

## An integer that cannot be positive

Put Δ=dE−LF. Expanding dEq and using LP and FS gives

    qΔ = 2UE−dL + A − B,
    A = 2s[U(q+1)−q³/P]/S,       B=F²q(p−1)/P.

In particular q³/P≤2Uq+2q²/P<2U(q+3), so |A|≤5U²/q.
Also 0<B≤9U²Pp/q³≤36Uη. Consequently

    |A|+B<U/2,       Δ≤(2UE+5U²/q)/q ≤ 6η < 1.

Thus Δ≤0, and dL≥UE. By d<3U/p and L≤4Uq/P,

    UE≤dL<12U²q/(pP)<24U³/P,     P<24U².

If Δ<0 then dL≥q+2UE−U/2>q, giving pP<12U².
Consequently either h≥5 or Δ<0 implies p⁵≤24U². In both
cases q<2Up≤4U^(7/5) and N≤384U^(29/5), sufficient.

## Ruling out equality when h=4

Suppose h=4 and Δ=0. Here p²≤5U since P<24U². Set x=1/p.
The identity LF=dE gives

    d²/(2UF) = dL/(2UE) = 1+(A−B)/(2UE).

We have |A|/(2UE)≤5/(2p) by Eq≥Up. Likewise
B/(2UE)≤9P/(2q²)≤108U²/q²<.108/p. Thus the displayed
ratio lies between 1−3x and 1+3x.

On the other hand the exact expression for F gives

    F / (E²p²/(2U))
       = (2Up/(Eq))² (1+q/(UP)) / (1+1/q+1/q²).

This lies between 1−2x and 1+10x. Indeed
1−2x≤Eq/(2Up)≤1 by L<.12U, and q/(UP)<2x³.
Use (1+2x³)≤(1+10x)(1−2x)² for x≤1/50.
Finally 1≤dp/(2U)=1+E/(2U)≤1+x since p²≤5U<q.
Combining the three estimates gives

    1−5x ≤ (1−2x)/(1+3x) ≤ F²/E²
          ≤ (1+10x)(1+x)²/(1−3x) ≤ 1+25x.

Therefore |F−E|≤25E/p<50U/q<1. By integrality F=E and L=d.
The last formula of the first section now says

    2E=d(p³+p²+2p+1−q).

In particular d divides 2E and thus 4U. But gcd(d,U)=1 since
s divides σ(N)=2N+2 and U divides odd N. Hence d≤4, whereas
d>2U/p≥2p/5>4. This excludes the equality case.

## Checks and remaining cases

[shiftsquare.py](shiftsquare.py) checks the Δ identity with all
residual terms retained, the final divisibility rearrangement and
numerical margins by integer and rational arithmetic.
[Output](shiftsquare.log). The supporting identities are in
[twopowers.py](twopowers.py). This argument imposes a lower bound
on the factor left after deleting two powers. It allows larger
remaining factors and says nothing directly about candidates with
no pair of the specified multiplicities.
