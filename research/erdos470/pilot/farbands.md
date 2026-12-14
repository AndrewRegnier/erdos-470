# A distant prime after a cluster, including the integer-power scales

Use H(n) for the number of holes in [0,σ(n)] among sums of distinct
divisors, allowing n. Let U=mvℓ be odd with pairwise coprime factors,
ℓ prime, v=∏ c_i^e_i for distinct primes c_i, r=min c_i. Fix h=∑e_i≥3
and ε>0. As m grows assume

    s=σ(m), D=2m−s positive even, H(m)≤√m,
    0<d=2U−σ(U)≤√m,  r≥m^(1−o(1)), v/r^h=m^o(1), ℓ≥m^(2+ε).

Then H(U)/U ≤ m^(−1/2+o(1)) for h=3 or 4. For any fixed h the same
estimate holds if d≥m^ε or if log_m ℓ stays at least ε away from
every integer from 3 to h. These are asymptotic estimates for review.

In particular, for h=3,4 and U≤m^(7.5−ε), a primitive odd weird
N=U p^i q^j with p,q distinct fresh primes and i,j positive must have
N≤10⁶ U^(26/3) for large m. Here omit the upper bound on d. A violation
would force d<2U^(1/18)≤√m and H(U)>U^(14/15)/500 by fourdigits.md
and carryholes.md, contradicting the estimate. Primitive here means
all proper divisors deficient.

## The sign of the intermediate deficiency

Write d₀=2mv−σ(mv)=(2mv+d)/(ℓ+1)>0. Thus d₀/v=O(m^(−1−ε)).
As in rationalcover.md, D=s∑1/c_i+o(1), r=O(hm), v=m^(h+o(1)).
Use the mesh construction there for mv with θ replaced by o(1) and
any fixed 0<β<1/2. Its successful cases and higher-scale insertions
only need this estimate for D, the factor sizes and H(m). They give
H(mv)/(mv)≤m^(−β+o(1)). The last step uses X+ℓX with X the sums for
mv. Since d₀ is even, ℓ=(σ(mv)+d)/d₀≤σ(mv), so holegrid.md preserves
this estimate.

Suppose the mesh fails. In the notation of rationalcover.md we have
R=r/B>s+√m, c_i=k_i R+f_i, k₁=B, f₁=0, |f_i|≤m^β, B bounded,
k_i=m^o(1), W=∑1/k_i>D. Indeed the error in D=sW/R is
O(m^(β−1+o(1))). Write F=σ(v)/v−1, M=max(1,max |f_i/k_i|).
Use the expansion there

    F=W/R+C/R²+T/R³+O_h(M³/R⁴),   s₀(Z)=DZ/W−DC/W².

Since s=(D−d₀/v)/F, the rounding error is O_h(M²/R+m^(−ε)).
The denominator of s₀(R) is m^o(1), so s=s₀(R). Now use the sign
instead of the size of d₀. We have s₀(R)F<D, hence

    T−C²/W ≤ O_h(M³/R).

This is precisely the side needed for the variance estimate in
rationalcover.md. Namely V=∑ f_i²/k_i³ satisfies
V/(BW)≤O_h(1+√V+M³/R), since the anchored offset is zero.
Absorb the last term using M²≤1+(max k_i)V. Thus V=O_h(1) and
every f_i=m^o(1) in absolute upper bound.

## Polynomial division at the observed point

Form P,Q from the formal bases k_i Z+f_i by the products for v,σ(v).
Set f=DP−s₀(Q−P), g=s₀Q. All coefficients have numerators and
denominators bounded by m^o(1). The two leading terms cancel in f.
It is nonconstant by the polynomial lemma of alignall.md translated
by R, with the gcd-one extension explained in rationalcover.md.
Thus j=deg f lies in [1,h−2]. Leading term dominance yields

    d₀=f(R)=m^(j+o(1)),    ℓ=m^(h+1−j+o(1)).

Divide g=A f+J over the rationals, deg J<j. Because h is fixed,
the same height bounds hold after division. Then

    ℓ−A(R)=(J(R)+d)/f(R)=O(m^(−1/2+o(1))).

The denominator on the left is m^o(1), so ℓ=A(R). If J were
nonconstant, |J(R)|≥m^(1−o(1)), impossible. We obtain d=m^o(1)
and the exact polynomial divisibility f | g+d. This proves the
general exceptions stated above.

## Eliminating the exceptions through four factors

Now h≤4. Since k_i≥B, W>D forces B=1, D=2 and at least three
bases. Order by slope, putting r first. Put w_i=1/k_i and use
η_i=1 at single powers and −1 at a square. Set b_i=(f_i+η_i/2)/k_i,
μ=∑w_i b_i/W, Z=s+1. The tangent equality s=s₀(r) becomes

    Z W²=∑ (2c_i+η_i)/k_i².

Indeed C=W²/2−∑w_i b_i. Since m is odd, Z=2m−1≡1 mod 4.
Clearing by L² for L=lcm(k_i) gives the test

    (∑ L/k_i)² ≡ ∑ (2+η_i)(L/k_i)²  (mod 4).

We also have

    ∑w_i(b_i−μ)² ≤ (W³−∑w_i³)/12 + ∑_{e_i=2} w_i³ + o(1).

To see this, log((s+2)/s)>log(σ(v)/v) by d₀>0. Expand around
Y=r+μ=ZW/2. The left side is W/Y+W³/(12Y³)+O(Y^−5).
Each term on the right is the log of the symmetric ratio with
center Y+b_i−μ and half-width w_i/2, plus log(1−c_i^−3)
for a square. The linear deviations cancel and all fourth-order
errors are m^(−4+o(1)). This gives the displayed inequality.

* Three bases require slopes 1,1,k. For a square and k odd the
  congruence gives 1≡3. For k even only the k term survives on
  the right, so a square, if present, must be there. Thus the
  first two unit slopes are single powers, giving variance at
  least 2 by spacing. For k≥2 the upper bound is at most
  9/8+1/8+o(1). At k=1 only single powers remain and variance
  is at least 8 against 2+o(1).
* Four bases are single powers. If three slopes are one, variance
  is at least 8 against at most 5+o(1). With exactly two unit
  slopes variance is at least 2. Slopes 1,1,2,2 fail modulo four,
  and otherwise W≤2+1/2+1/3 so even W³/12<2.
* With only one unit slope, W>2 leaves 1,2,3,k for k=3,4,5
  or 1,2,2,k for k≥2. The count of odd L/k_i must be three or
  four by the congruence. This leaves only 1,2,2,k with k≡2 mod 4.

For this last infinite family put x=Z'−r where Z' is the polynomial
variable, and M'=m+kx/(2k+1). Divisibility says

    M'P−(M'−1)Q  divides  (M'−1)Q+d/2.

Both sides have odd denominators. Since s is divisible by four,
d/2 is odd. Modulo two M'=1, P=1+x, and the right side is 1.
The quotient must also have odd denominators, since otherwise
clearing its minimal power of two gives a product of two nonzero
polynomials equal to zero modulo two. This would force 1+x to
divide 1. The contradiction completes the proof.

## Checks

farbands.py checks slope patterns through 120 and exact translated
polynomial controls. The finite controls do not certify the proof.
There is no Lean verification. More factors at exceptional scales,
nonclustered factors and general odd weird numbers remain open.
