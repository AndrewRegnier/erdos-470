# Run 212 — Successive saturation with one potentially large prime

In the separated [Run 208](run208.md) cases D(V)=4 and
D(Vz)=d∈{2,4,6}, the sorted exponents of z are bounded
coordinatewise by **(3,5,9)**. For d=4 they are bounded by
(2,4,8). For d=2 no exponent can equal 5. These bounds leave
the primes and V unbounded.

## Proof

Let V>10¹⁶ be odd with 15 dividing V, e=d/2, and z a product
of positive powers of three primes V<p<q<r. Then

    (V−2)σ(z)=Vz−e.

By geometric saturation,

    2/V−4/V⁴ < (2z−e)/(Vz−e) ≤ 1−∏(1−1/t) ≤ ∑1/t,

where t ranges over the primes. The first inequality follows by
subtracting from 2/V and using z>V³. If q>1.1V then
1/r>2/V−4/V⁴−1/V−1/(1.1V), so r<12V. Always the contribution
1−(1−1/p)(1−1/q) is at most (2V+5)/((V+2)(V+4)), by oddness.
Subtracting this from the lower bound gives 1/r>6/V².

For nonempty remaining prime set J let n be the product of powers
already removed, and L=∏_{t∈J}(1−t^(−a_t−1)), where a_t is the
exponent. The integer

    F=(V−2)σ(n)∏_{t∈J} t − Vn∏_{t∈J}(t−1)
     =n∏_{t∈J}(t−1) [V(1−L)−e/z]/L

is positive because Vz>e t^(a_t+1) for every t, using r<V²/6
and the two other factors >V. Choose t minimizing t^(a_t+1)
within J. Since F≥1, 1/L<1.01 and 1−L≤|J|/t^(a_t+1),

    t^a_t ≤ 1.01 |J| n V ∏_{u∈J except t}u.

Remove this power and repeat. If r<12V throughout, the first
bound is <437V³, the second <11000V⁵ and the last <5·10⁶V⁹.
Each prime exceeds V, giving the claimed exponent caps.

Otherwise p,q≤1.1V. If r is removed first its power is <4V³.
If a smaller prime is removed first its power is bounded by
3.03·1.1V⁴/6<V⁴, hence its exponent is ≤3 and its power
≤1.331V³. At the second step, if the other remaining prime
is ≤1.1V, the removed power is <9V⁵. If the other prime is r,
the bound is 2.02·1.331V⁶/6<V⁶, so the removed exponent is
≤5 and its power is ≤1.1⁵V⁵. Hence n≤36V⁸ at the final step
and the last power is <37V⁹. Sorting can only improve the
coordinatewise upper bounds. For d=4 the equation forces σ(z)
odd, hence all exponents even. For d=2 the right side is a unit
modulo 3 whereas σ₅(t) is divisible by 3 for every t>3 prime.

## Remaining (5,5) case

The [three tuples](saturation211.md) remain unresolved. For (2,4,6)
keep the exponent labels p,q,r of that note and set x=2V/5,
A=(x−1)σ₂(p), Y=xp². The two equations are

    Aσ₄(q)σ₆(r)−Yq⁴r⁶=−1,     Aqr−Y(q−1)(r−1)=1.

With H=q⁵+r⁷−1 elimination gives

    AH=q⁴r⁶+(q−1)(r−1),    YH=σ₄(q)σ₆(r)+qr.

Indeed the determinant up to sign is q⁵r⁷−(q⁵−1)(r⁷−1).
The integer C=Arσ₄(q)−Yq⁴(r−1) then satisfies

    C(q−1)=q⁴−Ar,    CH=q⁴σ₄(q)−r(r−1).

In particular C>0 by the Run 211 prime bounds. Reducing the
second original equation modulo r and q gives Y(q−1)≡1 mod r
and Y(r−1)≡1 mod q. As Y is ten times a square, the Legendre
symbols of q−1 modulo r and r−1 modulo q are those of 10
respectively. These tests impose constraints only.
