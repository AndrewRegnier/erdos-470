# Deleting two prime powers with arbitrary excess

Let N=U P Q be odd and abundant with every proper divisor deficient,
P=p^h, Q=q^a, p<q primes, h,a positive, gcd(U,pq)=1. Then

    N < 10⁶ U⁹,
    N < 10⁶ U^(26/3) unless (h,a)=(4,2).

This applies to any pair of bases of a least odd weird number.
A nondeficient proper divisor would be perfect, pseudoperfect or
a smaller weird number, and any representation scales. In particular
the product of the two largest exact powers is below 10^(2/3) N^(8/9).
There is no bound on the excess here. For excess two see the
[stronger bound](anypair.md). This result alone leaves all candidates
with sufficiently large U open.

## Two inequalities from minimality

Write s=σ(U), d=2U−s, B=σ(P), S=σ(Q), e=sBS−2UPQ>0.
Then d≥1 and sB<2UP, sS<2UQ. Since N/q is deficient,
e<sB by σ(Q)=qσ(Q/q)+1. Likewise e<sS.
Put E=dp−2U and

    L=spq−2U(p−1)(q−1)=2U(p−1)−Eq,
    F=qsB−2UP(q−1).

Saturation gives L≥1 and d/(2U)<1/p+1/q, so p<4U.
Expansion gives FQ=sB+(q−1)e, thus F≥1 and Q≤FQ<2UPq.
Also F=2UP−q(2UP−sB), hence q<2UP. If E<0 then
0<(p−1)(2UP−sB)=EP+s gives P<s. Otherwise E≥1 since p∤2U,
so q<2Up. In either case q<8U².

Using LP=qs+F(p−1) and interchanging the bases gives

    1 ≤ L < 2Uq/P + 2Upq/Q,
    1 ≤ L < 2Up/Q + 2Upq/P.

## When both first terms are small

If P>4Uq and Q>4Up, both P,Q are below 4Upq, giving
N<16384 U⁹. For q≤16 U^(3/2), this gives N<65536 U⁸.
Otherwise a≤2 since q²>4Up. For a=1 use P<128U⁴ and q<8U².
For a=2 and h≤3 use P<64U³ and Q<64U⁴.
For h≥5 we have P>4Uq>s, so q<2Up. Thus p⁵≤P<8U²p²,
p<2U^(2/3), Q<16U^(10/3) and P<32U^(10/3).
Only (4,2) needs the original ninth power.

## When one first term is large

If Q≤4Up then P<2UQp by symmetry, so N<32U⁴p³<2048U⁷.
Take P≤4Uq. We have Q<2UPq, hence N<32U⁴q³.
If h≤2 then P<16U² and N<2U²P²q<4096U⁸.
If a≤2 then N≤4U²q³<2048U⁸.

For h,a≥3 it suffices to show q≤10 U^(5/3). Suppose otherwise.
Then Q≥q³ implies P>q²/(2U)>s, whence E≥1, q<2Up,
p>5 U^(2/3). If h≥4 then q⁴<16U⁴p⁴≤64U⁵, impossible.
For h=3 use the cancellation from [two repeated powers](twopowers.md).
Crucially F<2UPq/Q≤8U²/q<U even for variable e.
Also p/q<1/2, E<2Up/q and d<3U/p. Direct expansion gives

    L(E(p²+p+1)+d)=2Us+EF<(2U+E)²=d²p².

Thus d²−LE≥1 and L≤d². Consequently

    p² ≤ (d²−LE)p²
       = 2Ud+4UE+E²+Ld−EF+LE(p+1)
       ≤ 18U²/p+8U²p/q+4U²p²/q²+27U³/p³.

Dividing by p² gives an upper bound below
18/125+8/50+4/100+27/3125<1, impossible. Hence
N<32U⁴q³≤32000U⁹. To get the stronger exponent use Q=q³
when a=3, yielding N≤4U²q⁴≤40000U^(26/3). For a≥4,
q⁴≤Q<8U²q² gives q<3U, sufficient.

## Evidence

[Exact checks](primitivepair.py) · [Output](primitivepair.log).
The script checks geometric identities over 144 exponent pairs
and tests all odd primitive abundant integers below one million.
It tests additional algebraic cases with synthetic s, without claiming
those s equal σ(U). The proof uses no finite cutoff. It has not
been independently reviewed or formalized in Lean.
