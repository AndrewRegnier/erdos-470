# Deleting any two prime powers at excess two

Suppose N is odd, σ(N)=2N+2, and N=U p^h q^a with p,q distinct
primes, gcd(U,pq)=1 and h,a positive. Then

    N ≤ 4000000 U⁶.

In particular this applies to the two largest exact prime powers.
The [higher powers](shiftsquare.md) argument with its linked cases
handles h≥3 and a≥2 up to interchange. Here we finish the other cases.
This is an elementary argument for review. It leaves larger U open
and makes no claim for other excesses.

Every proper divisor is deficient. An abundant divisor would scale
to excess at least three, and a perfect divisor would divide both
N and σ(N), which are coprime. Put

    s=σ(U), d=2U−s, E=dp−2U, G=1+p+…+p^(h−1),
    D=2Up^h−sσ(p^h)=EG+d,  (p−1)D=Ep^h+s.

Thus d,D>0 and E≠0 since p does not divide 2U. When p<q, bounding
both local divisor indices by the infinite geometric sums gives
d/(2U)<1/p+1/q, so p<4U.

## One exponent equal to one

Take a=1. Then D(q+1)=2Up^h−2. If h=1 choose p<q, giving
N<32U⁴. Otherwise if E<0 then p^h<s<2U and N<8U⁴.
For E>0 the positive integer

    K=U(p−1)−E(q+1)/2=(Us+E)/D

gives E p^(h−1)≤E(G−1)<2U². Also q<2Up/E.
For h≥3 we obtain

    N<2U²p^(h+1)/E<4U⁴p²/E²≤8U⁶.

For h=2, p>4U would give E>p/2, contradicting Ep<2U².
Hence N<128U⁵.

## Two squares

Take h=a=2 and p<q. We prove N≤10⁶ U^(17/3). Suppose instead
pq>1000 U^(7/3), so q>250 U^(4/3). Put F=2Up²−Dq. Expansion gives

    F(q²+q+1)=2Up²+2q,   F(q+1)=D+2,
    2Up²F=D²+(2−F)D+F².

Thus F≥1 and q²−2q≤2Up², giving q²<3Up² and p>20 U^(11/12).
In particular p²>s so E>0. Also 2q<Up² and F≤3Up²/q².
Consequently

    (3/2)Up²/q < D < 2Up²/q,
    E<2Up/q,    d=(2U+E)/p<3U/p.

Here p/q<4/250. Since d/(Up²/q)<3q/p³<6√U/p²<6/400,
E=(D−d)/(p+1)>Up/q. In particular

    F/E<3p/q<1,   dF/E<9U/q,   E/p<2U/q,
    d²/(pE)≤9U²/p³<9/8000.

Define integers Z=2(U−d)F−E² and W=(E+d)²+(2−F)(E+d)+F².
We have 0<W≤5(E²+d²) since 1≤F<E and E+d≥2. Substitution gives

    (p²+2p)Z=pE(2d+2−3F)−4dFp+W.

After division by pE the last two terms have combined magnitude
below 36/250+5(2/250+9/8000)<1/5. Since σ(N) is divisible by four
and the two local sums are odd, 4 divides s. Thus d≡2 modulo four.
The first F identity gives 4 dividing F, so 2d+2−3F≡2 modulo four.
It follows that Z is nonzero. Yet

    |Z| ≤ (E/p)(2d+3+3F)
        ≤ 12U²/(pq)+6U/q+18U²p²/q³
        < 12/1000+6/250+288/250³ < 1,

a contradiction.

[Exact checks](anypair.py) cover 100 linear-companion exponents,
the square identities, residues and numerical margins. [Output](anypair.log).
The proof for arbitrary exponents uses geometric sums. No Lean verification.
