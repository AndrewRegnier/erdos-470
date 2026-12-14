# Two repeated prime powers at excess two

Let N be odd with σ(N)=2N+2. For distinct primes p,q write

    N = U p^h q^a,     gcd(U,pq)=1,     h≥3,     a≥2.

Then

    q^a ≤ 100 U^(10/3),        N ≤ 30000 U⁷.

There are stronger bounds in the following cases.

* For a≥3, q^a ≤ max(100 U², (10 U²)^(a/(a−1))).
* For a=2 and h≥4, q ≤ max(10 U, (2^(h+2) U^(h+1))^(1/(h−1))).

This restricts individual solutions without size, deficiency or
support assumptions. U need not be square. In particular if N=p^h m²
with h odd, p∤m, then for every exact power q^j in m,

    q^j < 2 m^(10/13)      for h≥3,
    q^j < 2 m^(3/4)        for h≥5,
    q^j < 2 m^(8/11)       for h≥3 and j≥2.

Indeed take U=(m/q^j)² and a=2j, and move the resulting power
of q^j to the left. For h≥5 the second displayed case gives
q≤10 U^(3/2). For j≥2 the first gives q^j≤10 U^(4/3).
The [linear case](powercuts.md) h=1 has a different bound. These
claims leave smaller powers open.

## A shared integer for the two divisor sums

Set P=p^h, Q=q^a, B=σ(P), S=σ(Q), s=σ(U), d=2U−s.
Every proper divisor of N is deficient. In fact a proper abundant
divisor would give excess at least three by scaling, and a perfect
divisor would divide gcd(N,σ(N))=1. In particular d>0.

Since sBS=2UPQ+2, multiplying by p or q respectively gives
positive integers

    J=(2UQ+2p)/B,     F=(2UP+2q)/S,

using pP≡1 modulo B and qQ≡1 modulo S. The geometric identities
give

    JP=sS+2(p−1),         FQ=sB+2(q−1),
    J=psS−2UQ(p−1),      F=qsB−2UP(q−1).

Set C=dq−2U, E=dp−2U (a local variable distinct from the excess)
and define

    L=2U(p+q−1)−dpq=2U(q−1)−Cp=2U(p−1)−Eq.

Expanding with the preceding formulas yields

    LQ=ps+J(q−1),             LP=qs+F(p−1),
    F=L(1+p+⋯+p^(h−1))−C,    CE+dL=2Us.                     (1)

In particular L is a positive integer even when neither single-base
saturation gives a useful integer lower bound on its own.

## If Q is large

We may suppose Q>100 U². Since P≥p³≥9p, the integrality of J
gives P≤2UQ+2p≤3UQ, with the last inequality following by absorbing
2p≤2P/9. Thus

    ps/Q < 2U(3UQ)^(1/3)/Q < 1/4,      J ≤ 3UQ/P.

By (1), L≤1/4+3Uq/P, so P≤4Uq. Consequently

    Q ≤ S ≤ 2UP+2q ≤ 10 U² q.

This proves the a≥3 assertion and in that case the general bound,
since 10^(3/2)<100 and 2a/(a−1)≤3.

For a=2 we have q>10U. The last inequalities imply P>2U from
q²≤2UP+2q, hence P>s (indeed 2UP≥q²−2q>2U²·2).
Since UP is a deficient proper divisor,

    0 < (p−1)(2UP−sB)=EP+s.

Thus E≥0 and equality is impossible since p∤2U. By positivity of L,

    q<2Up,    q^(h−1)<2^(h+2) U^(h+1).

For h≥4 this gives q≤4 U^(5/3). It remains to rule out a large
q in the cube-square case.

## The cube-square case

Take h=3 and suppose q>10 U^(5/3). Then p>5 U^(2/3), and
p³≤4Uq gives p<q/2. In particular

    0<E<2Up/q,    d=(2U+E)/p<3U/p,    F≤10U²/q<U.

Multiplying the identity for F in (1) by E gives

    L(E(p²+p+1)+d) = 2Us+EF < (2U+E)² = d²p².

The strict inequality uses s<2U and F<U. Thus d²−LE is a positive
integer. In particular L≤d². Subtracting the two sides exactly gives

    p² ≤ (d²−LE)p²
       = 2Ud+4UE+E²+Ld−EF+LE(p+1)
       ≤ 18U²/p + 8U²p/q + 4U²p²/q² + 27U³/p³.

Here 2Ud≤6U²/p and LE(p+1)≤12U²/p since p≥3. Dividing by p²
and inserting p>5 U^(2/3), q>10 U^(5/3) bounds the right side by

    18/125 + 8/50 + 4/100 + 27/3125 < 1,

a contradiction. This completes the exclusion.

## Size of the remaining factor

If Q≤100U² then P≤3UQ from J≥1, so N=UPQ≤30000U⁶.
For Q>100U² and a≥3 we have P≤4Uq and Q≤100U³,
hence q≤5U and N≤2000U⁶. For Q>100U² and a=2 we have P≤4Uq, giving N≤4U²q³. Thus N≤4000U⁷. The exponent six above applies when a≥3 or Q≤100U².

## Checks

[twopowers.py](twopowers.py) uses python-flint to check the integer
polynomial identities including the residual multiples before
assuming σ(N)=2N+2. It covers all 156 pairs 3≤h≤14, 2≤a≤14
and checks the numerical inequalities exactly. The geometric identities
in the proof handle arbitrary exponents. [Replay](twopowers.log).
The argument has no Lean or independent external verification.
