# Removing the exceptional scales for every fixed cluster size

Use all hypotheses of farbands.md with **any fixed h≥3**. Then

    H(U)/U ≤ m^(−1/2+o(1)).

There is no exception for ℓ near an integer power of m, even when
the final deficiency is bounded. Here U=mvℓ is odd, the three factors
are pairwise coprime, ℓ is prime ≥m^(2+ε) for fixed ε>0, and v has
h prime factors with multiplicity, minimum r≥m^(1−o(1)), v/r^h=m^o(1).
We require positive even D=2m−σ(m), H(m)≤√m and 0<d=2U−σ(U)≤√m.
H counts holes among sums of distinct divisors including the number.
This is a proof for review, using the earlier mesh and rounding arguments.
It does not give an unrestricted bound for arbitrary odd weird numbers.

## A polynomial obstruction

Suppose the mesh fails. Apply farbands.md through polynomial division.
Translate its polynomial variable by R, writing the new variable x.
Put δ=D/2, λ=δ/W, M=m+λx, N=M−δ, z_i=c_i+k_i x,
P=∏z_i^e_i, Q=∏G_{e_i+1}(z_i), G_l(z)=1+z+…+z^(l−1).
There are n distinct odd bases c_i, the positive integer slopes have
gcd one, W=∑1/k_i>2δ. The conclusions are

    f=MP−NQ,   1≤j=deg f≤h−2,
    MP L−NQ(L+1)=d/2,    L(0)=ℓ,    deg L=h+1−j,

where L is the translated rational quotient polynomial. The constant
d/2 is odd by evaluation at zero since ℓ is odd. Below we prove these
conditions incompatible. We need only the displayed algebraic data,
m odd and h=∑e_i. All reductions of rationals use odd denominators.

## Parity and slopes

If a polynomial with odd denominators reduces to a nonzero polynomial
modulo two and its product with L has odd denominators, then L also
has odd denominators. Otherwise clear a minimal positive power of two
in L and reduce to contradict the integral domain property.

If λ has even denominator, scale fL=NQ+d/2 by the power of two
clearing λ. The reduced coefficient of L is x(P−Q), nonzero since
P−Q is nonzero at x=0 if some exponent is odd and at x=1 otherwise.
After cancelling x we get (P−Q)L=Q modulo two, impossible at zero
because L(0) is odd and P(0) is odd. Thus λ has odd denominator.

If λ is even and δ odd, f reduces to P, nonconstant since some slope
is odd, yet f divides NQ+d/2 reducing to 1. If λ is odd and δ even,
f reduces to (1+x)(P−Q) and the same divisibility fails at x=1.
Thus λ and δ have the same parity ρ. If an even slope has an odd
exponent then Q reduces to zero and f reduces to a nonconstant
polynomial MP dividing 1. All even slopes therefore have even exponents.

Suppose there is an even slope and let a be the smallest 2-adic
valuation among them. Substitute x=w/2^a. Scale each odd-slope pair
of local products by 2^(a e_i), so both reduce to w^e_i. Clear the
power of two in λ/2^a if necessary in both M,N. They now have the
same nonzero reduction, either w after clearing, or matching constant
terms 1 and matching linear parts since in the latter case δ is even.
The scaled constant on the right vanishes modulo two. For the even
slopes the reduced products P₀,Q₀ differ at w=1, since at least one
base becomes zero there and all geometric sums have odd length.
Consequently the scaled f is nonzero modulo two and L(w/2^a) has
odd denominators. Cancelling common factors gives
(P₀−Q₀)L(w/2^a)=Q₀ modulo two. At zero both products are 1, impossible.
Hence all slopes are odd.

## Reciprocity forces a single power

Use y=1+x. Modulo two MP becomes y^t with t=h+ρ, and NQ becomes

    G=(1+y)^ρ ∏G_{e_i+1}(y),

reciprocal of degree t. Write F=y^t+G, a polynomial of degree a<t
with constant 1. Now L has odd denominators and F divides 1+y^t
by f(L+1)=MP+d/2. The degree-t reversal of F is 1+G, also divisible
by F. Removing its factor y^(t−a) shows the ordinary reversal equals
F itself by degree and constant term. Thus with b=t−a,

    (1+y^b)F=1+y^t,   L ≡ y^b,   (1+y^b)G=1+y^(t+b)   (mod 2).

In particular b divides t by polynomial division, and
2+ρ≤b≤h+1−j≤h since a≤j≤h−2. Also n≥3 if ρ=1 and n≥5 if ρ=0
by W>2δ.

## Local coefficient comparison

We spell out the multiplicity estimates used below. For an exponent
T=Hu with H a power of two and u odd, work at complex u-th roots ζ,
in the ring of cyclotomic integers with odd denominators allowed.
Modulo two distinct u-th roots stay distinct in any residue field
above two. Use Y=y−ζ. If u>1, at a primitive root, a geometric factor
of length l divisible by u contributes multiplicity q=2^v₂(l)
modulo two. It contributes at least that multiplicity modulo two
at every nonidentity u-th root. Modulo four it loses at most q/2
for q≥2, or one for q=1. Indeed the base is ζ plus an even element
at Y=0. For even l its l-th power is one modulo four, and for
0<i<q/2 the binomial coefficient of order i is divisible by four.
The geometric denominator is a unit modulo four there. At u=1 for
lengths l=q powers of two the corresponding multiplicity is q−1
and loss at most q/2, by expanding G_q(1+Z) with coefficients
binom(q,i+1) and substituting Z=k_i Y plus an even constant.
A one-degree drop from an even coefficient vanishes modulo four,
as does any drop of two or more. A linear factor loses at most one.
In a product modulo four at most one factor can suffer a loss per
term, since two even coefficients multiply to zero.

### First dispose of b=t

Then ρ=0, j=1, t=h, G=1+y^t. Write t=Hu. For u>1 the lengths
divisible by u must supply multiplicity H at a primitive root.
Each such length l is at least u times its contribution q.
Since every length is strictly below t, H=1 is impossible and
H=2 would require two lengths u, leaving only two degrees and
at most four bases. Thus H≥4. At u=1 every length is a power of
two (an odd part >1 would give a nonidentity root), and H=t≥8.

All contributing lengths have q≤H/2. By the comparison above NQ
vanishes modulo four through Y-degree H/2 at every nonidentity
u-th root for u>1, or at 1 for u=1. But f is affine and

    MP ≡ A y^t + 2B y^(t−1) + 2C y^(t+1)  (mod 4), A odd.

For u>1 the derivative must be the same at each nonidentity root.
Modulo four it is 2Bζ^(−2)+2C, forcing B even by distinctness.
For u=1 the coefficient of Y² forces B even since H≥8,
binom(H−1,2) is odd and binom(H+1,2) even. In both cases the
coefficient at H/2 is now nonzero modulo four, impossible for an
affine f. Indeed binom(t,H/2) has valuation one and binom(t+1,H/2)
is even by the binary digits of t.

### Now b<t

Put T=t+b=Hu. Then b|T and b≤T/3. At u>1, if u does not divide b,
the lengths divisible by u must supply all H at a primitive root.
Their sum is at least T and their total degree at least T−H, hence
b≤H. If u divides b, it contributes b/u, a power of two ≤H/4.
Thus H≥4 in this case. Otherwise H=1 is impossible by b≥2 and
H=2 forces b=2 and exactly two lengths u using all t degrees,
impossible. At u=1 all lengths and b are powers of two and H≥8.

In NQ(L+1), each contributing geometric length has q≤H/2 because
l<T. At u=1 the possible loss from L+1 is at most b≤H/4. At u>1
with u|b the loss is at most b/u≤H/4. If u does not divide b,
the geometric factors alone supply H and we may ignore L+1.
Thus NQ(L+1) vanishes modulo four through degree H/2 at the same
roots as above. In contrast,

    MP L ≡ y^T + 2y^t J(y)  (mod 4),    deg J≤b+1−ρ.

Indeed MP has at most one degree drop modulo four from y^t and
this term multiplies y^b modulo two. The degree bound uses
deg L≤b+1−ρ from a≤j. Write d/2=1+2c. At each root under
consideration, in the expansion modulo two,

    J(y)−c y^b ≡ y^b (y^u−1)^(H/2)  mod Y^(H/2+1).            (*)

This follows by expanding y^T=(1+(y^u−1))^H modulo four through
degree H/2, then dividing the even discrepancy by two and using
y^(−t)=y^b modulo Y^H in characteristic two. Thus the polynomial
on the left has exact multiplicity H/2 at each such root. At u=1
this is impossible since b+1≤H/4+1<H/2.

At u>1 we require (u−1)H/2≤b+1−ρ. For u≥5 this fails whether
b≤H or b≤uH/4. For u=3 we need b≥H−1. If 3|b, then b≤3H/4,
leaving H=4, b=3. Here the left of (*) must equal (1+y+y²)²
by degree and multiplicity. Dividing (*) by this square and
evaluating at a primitive cube root would give 1=ζ³(ζ−1)²=ζ,
impossible. If 3 does not divide b then b divides H, so b=H.

### The square boundary

In this last case T=3H and t=2H. Achieving degree T−H requires
exactly H lengths 3, no others and ρ=0. Thus H≥8 by n≥5.
Also j≤h+1−b=H+1. Write Φ=1+y+y². Since each base is an odd
multiple of y plus an even integer, modulo four

    P=y^(2H),    Q=Φ^H+2(A+B y)Φ^(H−1).

The top coefficients of Φ^H at degrees 2H−1 and 2H−2 vanish
modulo four. Its coefficient at 3H/2 is 2, as follows by squaring
Φ^(H/2)≡1+y^(H/2)+y^H modulo two to obtain the square modulo four.
In f=MP−NQ, M and N have odd constants and the same even linear
coefficient. The degrees 2H−1 and 2H−2 therefore force first B,
then A even. The coefficient at 3H/2 is now 2 modulo four, since
the linear part times Φ^H can only contribute at 1,H+1,2H+1.
This contradicts j≤H+1 and finishes the obstruction.

## Scope and checks

This removes the failed mesh case of farbands.md, so its successful
mesh and final insertion give the stated bound. The argument is
algebraic after the earlier rounding step. farall.py enumerates
exponent partitions through h=36 in both parities, verifies the
reciprocity consequences and boundary classification, and checks
binomial and square coefficients separately. It does not formalize
the proof. No Lean verification or general solution of Erdős 470
is claimed.

## Allowing the number of factors to grow

The same conclusion holds in place of fixed h and v/r^h=m^o(1)
under the single condition

    h [h log(2h) + log(v/r^h)] = o(log m).

Here is the height bookkeeping. Put E=h log(2h)+log(v/r^h).
The first-digit and insertion arguments of rationalcover.md apply
with arbitrarily small fixed positive θ and fixed β<1/2−θ, β>θ.
The saturation estimate gives r=O(hm), D=O(h) in the failed mesh
case since r>s. The error d₀/v remains O(m^(−1−ε)). We have
B=O(h²), log K=O(E), as k_i=(B c_i/r)(1+O(m^(β−1)))
in this case. In the expansions through cubic order of farbands.md
the constants grow at most polynomially in h, by the geometric
expansion in alignall.md. Thus rounding still succeeds with
denominator exp(O(E)). For the variance use the anchored lower
bound V/(BW) and absorb the cubic term using M²≤1+KV. This yields
V≤poly(h), so |f_i|≤poly(h) k_i^(3/2).

Before translation the polynomials f,g of farbands.md have a common
denominator and cleared coefficient norms bounded by exp(O(E)).
Indeed B^(h+1)(KW)² clears denominators, and multiplying the local
coefficient norms costs exp(O(h log(2h))) K^(3/2) up to polynomial
factors in h. The polynomial is nonconstant by alignall.md as before.
After clearing both polynomials together, ordinary pseudo-division
multiplies the divisor leading coefficient into the running remainder
at most h+2 times. At each step subtract a monomial times the divisor,
increasing the sum of absolute coefficients by a factor at most twice
the cleared divisor norm. The quotient and remainder therefore have
a common denominator and cleared norms exp(O(hE))=m^o(1), including
the original denominator for the remainder. Evaluation of the quotient
at R adds at most B^(h+1) to the denominator as a multiplicative factor.
Leading-term dominance at R>m is uniform since the lower terms sum in
absolute value to at most the coefficient norm times R to one lower
power. The rounding and constant remainder argument therefore holds
unchanged. The parity proof has no growth restriction. Taking β
arbitrarily close to 1/2 gives the asserted estimate.
