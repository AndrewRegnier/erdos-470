# A distant prime to every positive exponent

Under the hypotheses of farpower.md the estimate H(U)/U ≤ m^(−1/2+o(1))
holds for **all** positive a. Here U=mvℓ^a is odd, m,v,ℓ are pairwise
coprime, ℓ is prime ≥m^(2+ε) with ε>0 fixed, and H counts missing
subset sums using all divisors. The conditions as m grows are

    0<2m−σ(m) even, H(m)≤√m, 0<2U−σ(U)≤√m,
    h=Ω(v)≥3, r=min prime of v ≥m^(1−o(1)),
    h [h log(2h)+log(v/r^h)] = o(log m).

This is an ordinary argument for review. It uses the earlier mesh,
height and polynomial results. No Lean verification is claimed.

## Normalizing the remaining identity

Use farpower.md through its exceptional case. Thus a is even,
s=a+1≥3 odd, t=h+ρ=(s+1)b, T=2sb, b≥2. In variable y=1+x we have

    MP L^a − NQ G_s(L) = c,   c odd,   G_l(z)=1+…+z^(l−1),
    L ≡ y^b mod 2,   b≤B=deg L≤b+1−ρ,    B≥3.

Here M=m+λx, N=M−δ, λ=δ/W, W=∑1/k_i>2δ, δ positive integral.
The common parity of λ and δ is ρ. The n slopes k_i are odd,
z_i=c_i+k_i x with distinct odd primes c_i, and
P=∏z_i^e_i, Q=∏G_{e_i+1}(z_i). We use odd denominators throughout
the binary comparisons. In particular n≥3 for ρ=1 and n≥5 for ρ=0.

Put A=y^b, J=G_s(A). Modulo two,

    NQ ≡ (1+A)(1+A^s),   MP ≡ y^t.

In fact MP L^a ≡ c y^T modulo four. Indeed L^a≡A^a since a is even,
and the difference divided by two reduces to y^(T−1) times a polynomial
of degree at most two by expanding MP. On the other side compare
NQ G_s(L) to c(A−1)(1+A^s)J=c(y^T−1). The two respective factors
agree modulo two, and both baseline factors are divisible by J
modulo two. Hence the halved difference is divisible by J modulo
two. Since J has constant one and degree ab≥4 this proves the claim.
Thus

    NQ G_s(L) ≡ c(y^T−1) mod 4.                                (1)

## Possible lengths

Write b=pv₀ with p a power of two and v₀ odd, u=sv₀.
Count the lengths e_i+1 and include one additional length 2 for N
if ρ=1, since then its reduction is 1+y. At a nonidentity root of
odd order d, a length l contributes multiplicity 2^v₂(l) if d|l
and zero otherwise. At 1 it contributes 2^v₂(l)−1.

Suppose p≥2 and v₀>1. At a primitive v₀-th root ζ, NQ has
multiplicity 2p modulo two and G_s(L) is a unit. The lengths
divisible by u already contribute p, by counting at a primitive
u-th root. Thus each length contributing at ζ has 2-part ≤p.
As in farall.md, modulo four each such factor can lose at most
p/2 orders, and a product can suffer only one such loss.
But y^T−1 has coefficient of valuation one at order p in y−ζ,
by the binomial expansion since T=2pu. This contradicts (1).

For p≥2, v₀=1 the same comparison at 1 forces a length of 2-part
at least 2p. No odd part >1 can occur in that length since the
multiplicity at any nonidentity root is at most p. Thus the length
is exactly 2p=2b, using all but one order at 1. All remaining
lengths with odd part >1 have odd part s: the lengths divisible
by s supply all b orders at each nonidentity s-th root, and no
other nonidentity roots occur. Hence the complete list is either

    2b, 2, b copies of s;     or     2b, 2s, b−2 copies of s.

For b=2 we need ρ=0 since B≥3, but then n≤4. For b=4, ρ=0
would require n=6, δ=2 and W even in the 2-adic sense, so
λ=2/W cannot be even. Thus b=4 requires ρ=1.

Finally if p=1, b is odd and ≥3. Multiplicity one at a primitive
sb-th root forces a single length sb. Its removal leaves the binary
product (1+y)(1+y^b), forcing length b and two lengths 2 by the
same count. Thus ρ=1, n=3 and the actual exponents are sb−1,b−1,1.

## Even b, a coefficient at nonidentity roots

We now have b a power of two ≥4. Write L=A+2Z and
E=(NQ/c−(A−1)(1+A^s))/2. On expanding (1) and cancelling J
modulo two we obtain

    E ≡ (1+A^(s−1)) Z mod 2,

since (1+A)² G_s'(A)=1+A^(s−1) in characteristic two.

At any nonidentity s-th root ζ, set y=ζ(1+Y), α=ζ^b. Work in
cyclotomic integers localized away from two and reduce at a prime
over two. Distinct s-th roots remain distinct. In the first length
list NQ vanishes modulo four through order b−2 in Y: there are b
factors vanishing modulo two, each of which can lose just one
order. In the second list the b−2 simple factors and one double
factor give the same bound, since the double factor loses at most
one order. The second list includes no extra linear N when counting
these factors. In either case, through degree b−2,

    E + (1+A^(s−1))A ≡ (1+α) Y^(b/2) mod 2.

Indeed A≡α mod (2,Y^b), and 1+A^s=1+(1+Y)^(bs) has constant 2
and just one nonzero positive coefficient below b modulo four,
namely 2 at b/2. The constant cancels since α^s=1.
Consequently through degree b−2,

    Z+A ≡ α Y^(b/2) mod 2,

using (1+α)/(1+α^(s−1))=α. Thus Z+A has exact multiplicity b/2
at every nonidentity s-th root. Its degree is at most b+1−ρ,
so s=3. Put Φ=1+y+y². We have Z+A=Φ^(b/2)D₁ over the binary field
with deg D₁≤1−ρ. At a primitive cube root the leading coefficient
forces D₁(ζ)=ζ^(b/2), since Φ(ζ(1+Y))=ζY+ζ²Y² modulo two.
Thus D₁ is a nonconstant linear polynomial, impossible for b=4.
For b≥8 its linear term gives a nonzero coefficient at b/2+1,
which is ≤b−2 and must vanish. This finishes even b.

## Odd b, descent at a slope prime

Here δ=1, and W>2 forces at least two unit slopes since all slopes
are odd. We show the two repeated powers have unit slopes.
If a repeated slope k>1 occurs, pick an odd prime q|k. Substitute
x=w/k, so M=m+w/(2k+1), and multiply the identity by k to the
sum of the two unit-slope exponents. Their local products on both
sides reduce to identical powers of w modulo q. After cancellation
the two coefficients reduce to

    A₁=(z+n₀+1)z^e,   B₁=(z+n₀)G_{e+1}(z),    z=c_i+w,

where n₀=m−1−c_i modulo q and e is even ≥2. They differ since
A₁−B₁=1−(n₀+1)G_e(z). Thus L(w/k) has q-integral coefficients
by the leading-term argument of farpower.md. The scaled constant
vanishes, and its reduction V of L(w/k) satisfies

    A₁ V^a = B₁ G_{a+1}(V).

V cannot be constant since A₁,B₁ are distinct monic polynomials
of equal degree. Coprimality of V and G_{a+1}(V) implies the
reduced denominator of A₁/B₁ is proportional to V^a and its
numerator to G_{a+1}(V). Since a is even and e+1 odd, A₁,B₁ must
share a factor. Their gcd is either z when n₀=0 or the linear
factor z+n₀+1 when its root is a root of G_{e+1}. In particular
n₀≠−1. Comparing degrees in (A₁−B₁)V^a=B₁ G_a(V) now gives
deg V=2 and e=2a.

If the shared factor is z, G_{e+1} is proportional to V^a.
Its roots other than 1 have odd multiplicities (powers of q),
impossible. Hence e+1 is a q-power and V is proportional to
(z−1)². But G_{a+1}(V) would have multiplicity e−1 at zero,
impossible since V'(0)≠0 and e−1>a. If the shared factor is
z+n₀+1, then G_{a+1}(V) is proportional to z^e. Thus G_{a+1}
has only one distinct root over the algebraic closure, forcing
a+1 a q-power (a+1 odd ≥3). Then e+1=2a+1 is prime to q, so
G_{e+1} is squarefree. Removing one root and adding the factor
z+n₀ leaves a simple root since e≥4, impossible for V^a.

## Odd b, spacing

The two repeated bases therefore have slope one. Write them as
X±d₁+1/2 after translating x, where d₁ is a positive integer.
Write the single base as k(X+z)−1/2, w=1/k, W=2+w.
The centered expansion of alignall.md applies with an inequality:
at large positive X, MP>NQ by (1) of farpower.md since L is
eventually positive and c>0. The log difference is O(X^(−B))
since j=h+1−B and B≥3. Put W(M−1/2)=X+μ. The quadratic term
forces μ=wz/W. The cubic term yields

    2d₁² + 2w z²/W ≤ (1+w)²/2 + [b=3].

Indeed the centered log ratios have cubic correction equal to
the cube of the width divided by 12, with the added log terms
log(1−(X±d₁+1/2)^(−l)) for lengths l=b,sb. Only b=3 contributes.
For k≥3 the right side is at most 17/9<2. For k=1 necessarily
d₁=1 and z is an even integer, since the single base differs from
the lower repeated base by z. Distinctness gives |z|≥2, impossible
against the upper bound 3. This completes the exclusion.

## Evidence and scope

fareven.py enumerates binary length factorizations for small parameters,
tests the odd prime descent, and checks the nonidentity-root coefficients
with perturbed linear bases. These are finite controls, not verification
of the whole argument. The proof depends on the reduction in farpower.md.
Multiple distinct distant primes and general irregular spacing remain open.
