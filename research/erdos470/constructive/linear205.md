# Linear abundant extensions at a three-prime tie

Here is a sufficient condition for **every** fresh linear abundant
completion of a deficient base to be pseudoperfect. It concerns
actual excesses and does not require the new prime to be largest.

Let V>10¹² be odd with D(V)=2V−σ(V)=3 and 3|V. Assume the
proper-divisor sums have maximum consecutive difference at most
two, contain [23,V−26], and contain every multiple of three
through 22. Let X=Vz, where z=p^a q^b r^c for primes p<q<r
and a,b,c≥2. Suppose D(X)=3 and

    V<p,      r−p≤V−50.

Then every multiple of three from zero to σ(X) is a subset sum
of X-divisors. For a fresh prime A with AX abundant the excess
is σ(X)−3A, a positive multiple of three below σ(X). It is
represented by proper AX-divisors. Complementing within the
proper divisors represents AX itself.

This applies to the deficiency-three case of the [first tie
classification](three203.md) under the additional window and
spacing tests. For a first tie, the proper steps of V are ≤2,
since attaining three there would already give a nontrivial tie
on V before z. Also 3|V by its least prime, and 5|V by the
next digit after 3. Oddness and D(V)=3 force V to be a square.
In particular 3² and 5² divide V. In fact 3⁴|V since exponent
two would put 13 in σ(V)=2V−3, whereas 6 is a quadratic
nonresidue mod 13 (use (2√V)²≡6). Hence the small multiples
are available from 2025. The interval [23,V−26] remains a
substantive hypothesis. The parity step uses oddness and the
two-unit proper gap at the digit 3. Neither 70 nor 6071999710
has such an odd square base divisible by 2025.

## Why the three primes cannot cluster at twice V

In fact p≤2V−50 and r−p≥50 follow from the deficiency equality
alone, without the upper bound on r−p. Write t=2V. We have

    I(z)=(t−3/z)/(t−3),    ∑_{l=p,q,r} 1/l ≥ 3/t−3/(tz),

by saturation and the union bound. If p>t−50 then r<t+200,
since 2/(t−50)+1/(t+200)<3/t−3/(tz) for t>2·10¹².
Write u,v,w for the offsets of p,q,r from t, each of absolute
value ≤200. Let s,b,c₀ denote their elementary symmetric sums.
Clearing the three geometric series gives

    F=(t−3)pqr−t(p−1)(q−1)(r−1)
     =−(s+3)t²+(1−s−2b)t−3c₀,
    F/t=(1−3/t)pqr [1−∏(1−l^(−a_l−1))]
         −3(p−1)(q−1)(r−1)/(tz),

where a_l is the exponent of l. This last expression is within
0.01 of the number m of exponents equal to two. Indeed each
linear term with exponent two is between
(1−3/t)(1−200/t)³/(1+200/t)³ and its reciprocal, each
other linear term is below 2/t, the total pair error below
10/t³ and the final subtracted term below 4/t⁴ since z≥(pqr)².
Integrality first forces s=−3, then 1−s−2b=m, using
|b|≤120000 and |c₀|≤8000000. Thus u²+v²+w²=5+m.
Three odd squares sum to 3 mod 8, impossible for 5 through 8.
Finally if r−p<50 then r<t and I(z)≥1+3/t+50/t²,
contradicting I(z)≤t/(t−3). The parity contradiction is
specific to odd primes and the even center t.

## Building one long interval

Write S=2V−3, L=V+23. At each stage with total weight W we
maintain [L,W−L]. Its integer length is W−2L+1. Adding a
disjoint digit list with maximum subset-sum spacing at most
this length preserves the interval with the new total, by
overlapping translates. A singleton costs its face value.

Start with all V-divisors. Their two windows are [23,V−26]
and [V+23,S−23]. Use the second window, the first translated
by p, the first translated by r, the second translated by p,
the second translated by r and the first translated by p+r.
They join in that order from L through S+p+r−L. The consecutive
tests require p≤2V−48 and 48≤r−p≤V−48. The length p+r−48
permits q. The length p+q+r−48 now permits 3p, then 3q, then
3r, since r−p≥50, q≤2p and r≤p+q.
The resulting length 4(p+q+r)−48 exceeds 6p. The proper
V-digits after removing 1,3 have maximum spacing at most six,
since removal raises any remaining step by at most four.
Append them scaled by p, then q and r. After the first list
the available length is at least (V−7)p, more than 6r.
Append Vp,Vq,Vr now, since the accumulated proper layers total
(V−3)(p+q+r), exceeding Vr+2L. This completes degree one.

## All higher degrees

At each total degree i from two to a+b+c take the scales w|z
of that degree in increasing order. The least w uses p first,
then q, then r, up to their caps. Every scale in degree i−1
is at least w/r, since deleting the largest prime from this least
w gives the least preceding scale. There are at least three preceding scales. Indeed the
coefficients of (1+…+t^a)(1+…+t^b)(1+…+t^c) are symmetric
and unimodal, with coefficient three at degree one. This follows
by writing any symmetric unimodal sequence as a nonnegative
sum of centered interval indicators and convolving intervals.

Thus the available length before this degree is at least
3Sw/r−2L+1 ≥ 2w, since r≤3V−100 and w>V².
Append the proper V-digits at w. Consecutive scales have ratio
at most r/p<3 since any nonmaximal exponent allocation can
replace a smaller prime by a larger one still within its cap.
Each proper layer adds (V−3)w to the length, enough for the
next one. At each nonfinal degree append all the omitted tops
Vw after the proper layers. The last two layers alone total
at least (4/3)(V−3) times the largest scale, which suffices.
At the final degree omit the unique top X. These layers are
disjoint by coprimality and now exhaust the proper X-divisors.

## The two ends

The resulting interval is [L,X−3−L]. The original V-windows
and the small multiples of three, reflected also in V−3 and S,
cover all multiples of three through L. The only break between
the full lower and upper V-blocks is at V−2,V−1, neither
divisible by three. Reflection in X−3 now covers all remaining
proper multiples. Finally adjoining X leaves only X−2,X−1
between the blocks, again irrelevant. This proves the assertion.

## An explicit prime-spacing alternative inside V

In the first-tie setting the window hypothesis can itself be
replaced by a test on the prime powers of V. Write the full
3,5 part as M₀. Necessarily

    3¹²·5⁶ | M₀,     M₀ ≥ 8,303,765,625.

Indeed every prime other than 3 in σ(V) is odd and admits 6
as a square modulo that prime. The 3-exponents 2,4,8 are
excluded by factors 13,11,13 respectively. At exponents 6,10
the local sum is 5 mod 8 and 1 mod 3, with Jacobi symbol
(6/σ(3^a))=−1. The 5-exponents 2,4 are excluded by 31 and 11.
All exponents are even.

Start with M=M₀ and append the other full powers of V in increasing
prime order. A weird linear completion in the stated outer band
r−p≤V−50 requires an inner jump at some next prime l, with j
distinct primes of V still to append including l, satisfying

    l > (σ(M)−45)/3 > 5·10⁹,     D(M) < 3M/V + 2Mj/l.

In particular if the jump occurs immediately at M₀ then j>300
million. Indeed σ(M₀)/M₀<15/8, l>0.62M₀ by the forced powers,
and M₀/V<1. For the bound at any jump use
I(M)≥I(V)∏(1−1/t) over remaining primes t and I(V)=2−3/V.

Here is the interval verification. The proper sums of 2025
cover [23,1726−23] with maximum spacing two by
[direct subset sums](verify205.py). For a current base M put
R=σ(M)−M. Increases of the 3 and 5 exponents preserve the
window [23,R−23]. In a 3-increase append the new powers times
5-powers below the new top, each ≤3M/5, then M. In a 5-increase
first append the new powers times 3-powers up to 5M/9, then M,
then 5M/3. The available length starts at R−45≥0.82M and
grows by each appended digit. All proper spacings stay ≤2.

For each fresh power l^a with 3l≤σ(M)−45 use the
[one-power interval argument](internal.md#a-lift-through-an-arbitrary-power)
with G=2 and L=23. For clarity its numerical requirements follow
directly here from M≥2025 and R/M≥1726/2025. At stage i≥1
put w=l^i, B=Mw/l, T=σ(B). The proper digits consist of
all B-digits and w times the proper M-digits. If 2l≤R−45,
the proper B-window has length ≥2w and adding B joins since
wR≥B+46. Otherwise l>(R−45)/2>D(M)+46, so w>D(B)+46.
Also w≤T−B−45 since l≤R−45, and 3w≤T−45.
For targets from 23 to wR+23 choose the largest scaled proper
sum wy leaving remainder at least 23. The remainder is below
23+2w. If it falls between the two B-windows, for y=0 subtract
w and use the lower window. For y>0 move to the preceding sum
and use the upper window. Two consecutive gaps together are at
most three by toggling the digit 1, so the new remainder is at
most 23+3w−1≤T−23. Reflection finishes because wR≥T in this
large-l case. The two ends inherit spacing at most two from the
original 2025 digits and reflection. Thus a failure to obtain
the V-window necessitates the claimed jump.
