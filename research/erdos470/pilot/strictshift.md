# Excluding a square paired with a large higher power at excess two

Suppose N=U p^h q² is odd, σ(N)=2N+2, p,q distinct primes and gcd(U,pq)=1. Then

    h≥5  implies  q ≤ 100 U^(4/3),
    h=3  implies  q ≤ 55 U^(7/5).

In particular, if N=p^h m² has prime squarefree part p, p∤m and h odd, then **every** exact power q^j in m satisfies

    q^j < 4 m^(8/11)     for h≥5,
    q^j < 3 m^(14/19)    for h=3,
    q^j < (5/2) m^(66/95) for h=1.

These are individual exclusions without any rank, size, dominance or deficiency cutoff. They leave smaller factors open. The last line is [powercuts](powercuts.md). For h≥3 and j≥2 use [twopowers](twopowers.md), giving q^j<2 m^(8/11). For j=1 substitute U=(m/q)² in the new bounds and use 100³<4¹¹ and 55⁵<3¹⁹. Thus 3 m^(14/19) is also a common bound after increasing m enough that 4 m^(8/11)≤3 m^(14/19), or one can use 4 m^(14/19) throughout.

## Forcing a strict inequality for h≥5

Assume q>100 U^(4/3). Use the notation and initial estimates of [shiftsquare](shiftsquare.md), with E a local integer, distinct from the excess. Put

    P=p^h,   S=q²+q+1,   s=σ(U),   d=2U−s,
    E=dp−2U,   L=2U(p−1)−Eq,   F=(2UP+2q)/S.

Here d,E,L,F are positive integers. The earlier argument applies since q>100 U^(9/7). Its branch P>4Uq implies q²<24U^(5/3), impossible. In the other branch it gives

    Up≤Eq<2Up,  d<3U/p,  L≤12U²/q,  F≤3UP/q²,
    Δ=dE−LF≤0,    P<24U²,
    qΔ=2UE−dL+A−B,
    A=2s[U(q+1)−q³/P]/S,    B=F²q(p−1)/P.

If Δ<0 that argument gives pP<12U². But

    50 U^(1/3)<p<2 U^(2/5)

by q<2Up and p⁵≤P<24U², so pP≥p⁶>12U². It remains to rule out Δ=0. The new step is to approximate L directly, instead of estimating the ratio F/E. Since 2U/d=p−E/d and s/d=p−1−E/d, equality gives

    L−(p+1)E=A/d−E−(B+E²)/d,
    A/d−E=L/q−2UE/(dq)−(s/d)·2U/(qS)−(s/d)·2q³/(PS).

The second identity uses (q+1)/S=(1−1/S)/q. Bound the absolute value by

    L/q + 2UE/(dq) + 2Up/(qS) + 2pq/P + B/d + E²/d.

The six terms are bounded respectively by

    12U²/q²,  2Up²/q²,  2Up/q³,  4U/p³,  108U³p²/q³,  2Up³/q².

Indeed d>2U/p, P≥p⁵, and B≤9U²Pp/q³. Inserting the lower bound on q and the two bounds on p, all remaining powers of U are nonpositive. The sum is at most

    12/100² + 8/100² + 4/100³ + 4/50³ + 864/100³ + 16/100² = 9/2000.

Integrality forces L=(p+1)E. But now

    A/d−E < L/q−2UE/(dq) = (1+E/d)E/q < E²/d,

where the last step follows from Eq≥Up>d+E since d<3U/p, E<2Up/q and p>50. Thus L−(p+1)E<0, a contradiction. This strict sign uses the exact negative correction terms and works for either parity of d.

## For the cube

Suppose q>10U. The [cube argument](cubeshift.md) gives q³≤961U⁴ when E≥d. Otherwise it gives p⁵≤10⁵U³. Retain also the independent integer F≥1, so q²≤2Up³+2q and q²<3Up³ because q>10. Consequently q²<3000 U^(14/5). Both alternatives imply the claimed bound. The case q≤10U is immediate.

## Evidence

[strictshift.py](strictshift.py) checks the six rational margins, exponent conversions and 2,448 synthetic comparisons for the final strict sign. The comparisons enforce L=(p+1)E and Eq>d+E and need not come from divisor-sum solutions. Replays of shiftsquare.py, cubeshift.py, twopowers.py and powercuts.py matched their saved logs. This is an ordinary proof for review using the cited prior estimates. The computations are not a Lean verification.
