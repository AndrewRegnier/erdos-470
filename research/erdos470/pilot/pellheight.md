# A uniform exponent bound for the square cofactor equation

Let p be an odd prime at most 10⁷, 1 ≤ E ≤ 26 and 1 ≤ j ≤ 101. If a ≥ 1 and x ≥ 1 are integers with

    2x² = j(1+p+⋯+pᵃ) − Ep,

then **a < 10⁸³**. This ordinary proof uses the real Matveev bound. It is independent of the finite sieve.

For the application let N = mpᵃ be odd, p ∤ m, σ(N) = 2N+E, and S = σ(pᵃ). Multiplying by p and reducing modulo S gives S ∣ 2m+Ep. Put j = (2m+Ep)/S. Then

    σ(m) = jpᵃ − E(p−1).

Thus p ∤ j by reducing 2m+Ep = jS modulo p. If j is odd, σ(m) is odd, so every exponent in m is even. We have m = x². Moreover a is even for odd E and odd for even E, by parity of S. For odd E the whole N is already a square and j is necessarily odd. For even E this application covers only odd j.

## The norm equation

Put A = 2(p−1), C = j+Ep(p−1), H = AC, X = Ax. For even a put D = Ajp and k = a/2. For odd a put D = Aj and k = (a+1)/2. Multiplying the square equation first by p−1 and then by A gives

    X² − D p^(2k) = −H,     D < 10¹⁷,     0 < H < 10²³.

If D is a square, the positive integers √D pᵏ ± X have product H, hence pᵏ < H and k < 60. Assume henceforth D nonsquare. Write α = X+√D pᵏ. It has norm −H in the real quadratic field K = ℚ(√D), and

    √D pᵏ < α < 2√D pᵏ.

## A small unit without any fundamental-unit estimate

There exists a unit ε > 1 of norm 1 in ℤ[√D] with 1 < log ε < 10³⁰. To see this, for each i = 1,…,2·10²⁷+1 use Q = 10^(12i). By pigeonholing the fractional parts of 0,√D,…,Q√D in Q equal intervals there are integers u,v with 1 ≤ v ≤ Q and |u−v√D| < 1/Q. Then z = u+v√D is positive with

    Q < z < 10⁹ Q,     0 < |Norm(z)| < 10⁹.

The lower bound follows since the norm is a nonzero integer, and the upper bounds use 2√D+1 < 10⁹. The z are strictly increasing. There are fewer than 2·10²⁷ possibilities for the signed norm b together with u,v modulo |b|. Choose two with equal data and let ε be the later z divided by the earlier. It belongs to ℤ[√D] since the later z times the conjugate of the earlier is coefficientwise divisible by b. Its norm is 1, so its inverse also belongs to that ring. Its rational part is an integer greater than 1, hence ε ≥ 2+√3. Finally

    log ε < (9+12(2·10²⁷+1)) log 10 < 10³⁰.

## Three real logarithms

Write α = β ε^r with r = floor(log α / log ε) ≥ 0, so 1 ≤ β < ε. Then β is integral of norm −H, with conjugate −H/β. Put γ = β/(2√D). For the absolute logarithmic height h,

    2h(β) ≤ log ε + log H,
    2h(γ) ≤ 2h(β) + 2 log(2√D) < 10³¹,
    2h(ε) = log ε < 10³⁰,       2h(p) = 2 log p < 100.

Here h(2√D) = log(2√D) and we used subadditivity for quotients. The absolute real logarithms are bounded by the corresponding doubled heights. The exponent bound r ≤ log α < 21+17k allows B = 100(k+1). Consider the nonzero difference

    Λ = γ ε^r p^(−k) − 1 = −H/(2√D pᵏ α).

In particular −log |Λ| > 2k−60 since p ≥ 3. Apply [Bugeaud, Mignotte and Siksek, Theorem 9.4, p. 989](https://doi.org/10.4007/annals.2006.163.969) to the positive real algebraic numbers γ, ε, p with exponents 1,r,−k. Omit neutral factors if necessary. For t ≤ 3 terms in degree d ≤ 2, its coefficient

    1.4 · 30^(t+3) · t^4.5 · d² · (1+log d)

is below 10¹³. The admissible height parameters 10³¹, 10³¹, 100 each dominate the required maximum of d h, absolute real logarithm and 0.16. Consequently

    2k − 60 < 10⁷⁷ (1+log(100(k+1))).

This fails at k = 10⁸², where the parenthesis is below 200, and the right derivative is less than 1 thereafter. Thus k < 10⁸², giving the claimed exponent bound.

## Applying the period gap

For E = 7 or 11, [cycles.py](cycles.py) takes the surviving half-exponent classes from the finite screen. With L = 720720 it reduces them to a = a₀ + Lh, a₀ ∈ {0,2}. The exceptional half-exponent 388080 is excluded modulo 2003 with period dividing 2L in the full exponent. For a tested prime t ∤ L and auxiliary prime r = 1+dt with d dividing L and p not 0 or 1 modulo r, the residue p^(Lh) depends only on h modulo t. Every eliminated h fails the necessary square test on 2(jS−Ep) = (2x)². Eliminating all nonzero residues forces t ∣ h. Thus L times the product of distinct successful t divides a−a₀. Any such product including L greater than 10⁸³ forces a = a₀ since a ≥ 1. Zero is inadmissible and the a₀ = 2 rows are checked directly against the required σ(m). The same exponent bound applies to even E with odd j, using the appropriate odd exponent classes and checking small representatives separately.

A smaller independent check used the 29 supplied [cycle rows](cycles.log) and all 56 primes 17 ≤ t < 300. For each row and each h = 1,…,t−1, direct powering at exponent a₀+Lh+1 found a rejecting prime r of the specified form. The product L·∏t exceeds 10¹²¹, already sufficient. Factoring the cofactor at every a₀ = 2 also verified failure of the divisor-sum identity. This check takes the surviving rows as input and does not independently reproduce the initial enumeration.
