# A prime-power bound from two odd quotients

Let N=p m² be odd, p prime, p∤m, with σ(N)=2N+2. Every exact prime power q^j in m satisfies

    q^j ≤ 384^(4/23) m^(16/23) < 3 m^(16/23).

This improves the exponent 8/11 in [linearcount.md](linearcount.md). The earlier bound can still be used when smaller. There is no bound on the deficiency, number of primes, or exponents. The argument below uses elementary identities and inequalities. [Exact polynomial checks](powerparity.py) · [Output](powerparity.log). No Lean verification is claimed.

## Reduction to j=2 and j=3

Use the notation of linearcount.md,

    m = u q^j,     s = σ(u²),     d = 2u²−s,
    C = dq−2u²,    D = 2m²−σ(m²).

We have (p+1)D=2(m²−1), and m>1 since a prime alone cannot solve the equation. Thus D>0 and d>0 by monotonicity of the divisor-sum index under divisibility. Both d and C are odd since s is odd. Also p≡15 modulo 16. Indeed v₂(p+1)=1+v₂(pm²+1), and m²≡1 modulo 8 forces v₂(p+1)≥4. Thus p≥31. If u=1 or 3, the divisor-sum index of N is at most (32/31)(3/2)(5/4)<2, so u≥5.

Write G=1+q+⋯+q^(2j−1). By multiplicativity,

    (q−1)D=C q^(2j)+s,     D=CG+d,     s=d(q−1)−C.

If C<0 then q^(2j)<s<2u². Henceforth C>0, and

    K = (C+u²s)/D = (q−1)u²−C(p+1)/2

is a positive even integer. The second equality follows on multiplying the first recurrence by u² and using (p+1)D=2(m²−1). In particular

    q^(2j−1) < D/C ≤ (1+u²s/C)/2 < u⁴.

For j≥4 this gives q^j < u^(16/7). For j=1, as in linearcount.md, 2D≤C+u²s gives

    2dq² ≤ (2s+d)q+(s−2)u²+2s < 4u²q+2u⁴.

For the last inequality the difference between the right side and the middle is dq+(d−2)u²+2d, positive even when d=1 because then C>0 gives q>2u². Thus q<(1+√2)u². It remains to treat j=2,3.

## Two integral relations

Put H=KC. We have H≥1, C,K≤H and

    H q^(2j−1) < KD = C+u²s ≤ H+2u⁴,
    H < 3u⁴/q^(2j−1).                                      (1)

When H≤q we also have

    d ≤ 9 √H q^(j−3/2).                                     (2)

Indeed u⁴≤KD=HG+Kd ≤ (3/2)H q^(2j−1)+2H u². For Z=√H q^(j−1/2) we have H≤Z. Hence (u²)²≤(3/2)Z²+2Zu² gives u²≤4Z, and dq=2u²+C≤9Z.

Divide G by q(q−1), writing

    P = q^(2j−3)+2q^(2j−4)+⋯+(2j−2),
    G = q(q−1)P + (2j−1)q + 1.

The integer A=d²−2HP is odd. Substituting 2u²=dq−C and s=d(q−1)−C into 2KD=2C+2u²s yields

    A q(q−1) = 2Cdq + 2(2j−1)Hq − T,
    T = (C−2K)d + C²+2C−2H.

Thus t=T/q is an integer, and

    Aq = 2Cd+2(2j−1)H+A−t,       tq = (C−2K)d+C²+2C−2H.     (3)

Write B=A−2t, also odd. These parity constraints exclude a small product H in both remaining cases.

## Case j=2

Suppose H≤√q/128. In particular H≤q, so d≤9√(Hq). From (3),

    |t| ≤ (3Hd+5H²)/q ≤ 32H,
    |A| ≤ (2Hd+6H+|t|)/(q−1) ≤ 200H.

If C≥K then K≤√H. Subtracting twice the second equation in (3) from the first gives

    |B| ≤ (4Kd+6H+|A|+|t|+10H²)/q
        ≤ 36 H/√q + 248 H²/q < 1,

a contradiction. If K>C, eliminate d in (3). The odd integer (C−2K)A−2Ct, odd since C is odd, satisfies

    q[(C−2K)A−2Ct] = (C−2K)(6H+A−t)−2C(C²+2C−2H).

Since C²≤H, the right side has absolute value at most 3H·238H+10H²=724H²<q. This too is impossible. We conclude H>√q/128, hence q^(7/2)<384u⁴ by (1). Thus q²<384^(4/7)u^(16/7).

## Case j=3

Suppose H≤q^(1/4)/128. By (2) and the identity for A,

    d ≤ 9√H q^(3/2),
    |A| ≤ (2Hdq+10Hq+3Hd+5H²)/(q(q−1))
        ≤ (3Hd+15H)/(q−1) ≤ 100 H^(3/2) √q.

Let Q=q(q−1), b=2K−C and e=2H−C²−2C. The exact numerators of the two odd integers are

    QA = P₁d+R₁,       P₁=2Cq+b,       R₁=10Hq+e,
    QB = P₂d+R₂,       P₂=4Kq−b,       R₂=(14H−2C²−4C)q−e.

Choose (f,g)=(1,0) for C≤K and (2,5) for C>K. In both cases fA²+gB² is odd. Define

    M = fP₁²+gP₂² = Uq²+Vq+(f+g)b²,
    U = f(2C)²+g(4K)²,      V = 2b(2fC−4gK),
    J = 2H(Uq+4U+V).

J is even. The key cancellation is in the coefficient λ of q² in 2(fP₁R₁+gP₂R₂). For (1,0) this is 40CH and C≤√H. For (2,5) the contribution 80CH cancels −80KC², leaving 560KH−160H and K≤√H. Thus |λ|≤720 H^(3/2) in either case.

Substitute d²=2HP+A, with P=q³+2q²+3q+4. Subtracting the even integer J gives exactly

    Q²(fA²+gB²−J) = R + AM + d(λq²+L) + W,
    R = 2HPM−JQ²,
    L = 2(fP₁R₁+gP₂R₂)−λq²,
    W = fR₁²+gR₂².

The q⁵ and q⁴ terms of R cancel by the choice of J. The following table gives the degree in q, maximum total degree in C,K after expanding H=KC, and the sum of absolute coefficients in each of the two branches. These finite polynomial calculations are reproduced by the checker.

| Polynomial | q degree at most | C,K degree at most | (1,0) | (2,5) |
|---|---:|---:|---:|---:|
| R | 3 | 4 | 320 | 3120 |
| M | 2 | 2 | 25 | 295 |
| L | 1 | 3 | 94 | 930 |
| W | 2 | 4 | 225 | 3175 |

For instance |R|≤3120 H⁴ q³ by C,K≤H. With the bounds for A,d, we have

    |R|+|AM|+|dL|+|W| ≤ (3120+295·100+930·9+3175) H⁴ q³
                       ≤ 45000 H⁴ q³,
    |dλq²| ≤ 9·720 H² q^(7/2).

Since Q²≥4q⁴/9,

    |fA²+gB²−J| ≤ (9/4)(45000 H⁴/q + 6480 H²/√q)
                 ≤ (9/4)(45000/128⁴ + 6480/128²) < 1.

This contradicts oddness. We have H>q^(1/4)/128, so (1) implies q^(21/4)<384u⁴ and therefore q³<384^(4/7)u^(16/7).

## Conclusion and replay

All cases give q^j≤384^(4/7)u^(16/7). Substituting u=m/q^j gives the claimed bound since 384⁴<3²³.

Run `python -B powerparity.py` with python-flint and assertions enabled. The program verifies polynomial identities over the integers for j=2 and 3, including the two numerator signs, the cancellation in λ and the coefficient bounds. It also checks the strict numerical inequalities by rational arithmetic. The general inequalities, parity deductions and case splits above remain ordinary mathematical arguments.
