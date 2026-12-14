# A distant prime to arbitrary odd exponent

Use the hypotheses of farall.md, with U=mvℓ^a in place of mvℓ.
The same conclusion H(U)/U ≤ m^(−1/2+o(1)) holds for every odd
positive a, without an upper bound on a. Here H counts missing
subset sums of all divisors, including the number. Explicitly assume

    U odd, m,v,ℓ pairwise coprime, ℓ prime ≥m^(2+ε), ε>0 fixed,
    D=2m−σ(m)>0 even, H(m)≤√m, 0<d=2U−σ(U)≤√m,
    h=Ω(v)≥3, r=min prime of v ≥m^(1−o(1)),
    E=h log(2h)+log(v/r^h), hE=o(log m).

For even a the only remaining possibility for failure of the mesh is

    h+ρ=(a+2)b,    ℓ=m^(B+o(1)),    ρ∈{0,1},
    B≥3,   B−1+ρ≤b≤B,   aB≤h+1,

with B,b integers. In particular the estimate holds for a> (h+1)/3.
These are asymptotic claims for review, conditional on the earlier
mesh and alignment proofs. They do not settle the odd weird problem.

## Integer reduction

The case a=1 is farall.md. Assume a≥2. Write f₀=2mv−σ(mv),
g₀=σ(mv), G_j(z)=1+…+z^(j−1). Then

    d=f₀ℓ^a−g₀ G_a(ℓ),  f₀/v=O(m^(−1−ε)).

Therefore farbands.md through the signed variance estimate and
farall.md on coefficient heights apply unchanged. In case of mesh
success the missing fraction at mv is ≤m^(−1/2+o(1)).
Here ℓ≤g₀ for large m since f₀≥2 is even and
f₀≤g₀/(ℓ−1)+d/ℓ^a. Adjoin the layers ℓ^i times the mv sums,
i=1 through a. The previous length is ≥g₀ℓ^(i−1)≥ℓ^i.
The sparse translate bound in holegrid.md costs a constant factor
per layer. For a possibly very large use the following identity:

    K=g₀−f₀(ℓ−1),     Kℓ^a=g₀−(ℓ−1)d.

If K≠0 then ℓ^a≤g₀+(ℓ−1)d≤m^(O(h)), so a=O(h).
If K=0 then d=f₀, g₀=(ℓ−1)d. But 2mv=ℓd would imply ℓ|mv,
impossible. This proves the assertion in the successful case.

## Failure implies an exact polynomial equation

In a failed mesh use the untranslated polynomials f,g of farbands.md
with values f₀,g₀ at R. They have common denominator and cleared
norms exp(O(E)), and 1≤j=deg f≤h−2. In particular f₀≥m^(1−o(1))
and f₀=m^(j+o(1)) since m<R≤O(hm) and h log(2h)=o(log m).
Thus g₀>(ℓ−1)d and K≥1. We obtain

    ℓ=m^(B+o(1)),   B=h+1−j≥3,   aB≤h+1.

Indeed g₀=m^(h+1+o(1)) since in failure m<r=O(hm), and
g₀/f₀=ℓ−1+O(ℓ^(1−a)) by the identity for K. For the integer
inequality use ℓ^a≤g₀ and note the errors in log_m ℓ are
O(E/log m), still o(1) after multiplying by a=O(h).

Divide g by f over the rationals. The quotient plus one, denoted L,
has degree B and L(R)=ℓ by the same rounding as in farall.md.
In detail, the remainder divided by f at R is ≤m^(−1+o(1)),
while the denominator at R of the quotient is m^o(1).
Pseudo-division needs only B+1 steps, so L has common denominator
and cleared norm exp(O(BE)). Consequently the polynomial

    f L^a−g G_a(L)

has common denominator and cleared norm exp(O(aBE))=m^o(1).
Its value d≤√m implies it is constant by leading-term dominance.
Translate by R as in farall.md and divide by two. With the notation
M=m+λx, N=M−δ, δ=D/2, λ=δ/W and P,Q from that note we now have

    MP L^a−NQ G_{a+1}(L)=c=d/2,    L(0)=ℓ,   deg L=B.       (1)

## Reduction modulo two

Here is a useful observation over the binary field. For p≥1 and a
polynomial V with V(1)=1, and Q₀ with Q₀(0)=1, the identity

    y^p V^a=Q₀ G_{a+1}(V)

is impossible. A constant V fails at zero or gives a zero right side.
Otherwise G_{a+1}(V) divides y^p by coprimality with V. Thus G_{a+1}
has only one distinct root over the algebraic closure, necessarily
1 since a≥2 (factor z^(a+1)−1 and remove z−1). But V(1)=1
would then give a zero at 1 in G_{a+1}(V), impossible.

Use the slope argument of farall.md with y=1+x. Each time we scale
(1) to odd denominators for its coefficients as an equation in L,
a nonzero leading coefficient modulo two implies L itself has odd
denominators. Otherwise clear the minimal power of two in L and
multiply the equation by its a-th power, leaving only the leading
term after reduction. If λ has even denominator the scaled leading
term reduces to x(P−Q)≠0. Cancelling x gives the impossible identity
above with P=y^p (some slope is odd) and Q₀=Q, or with Q identically
zero, also impossible. If λ is odd and δ even both terms contain
y, forcing c even and the same contradiction after cancellation.
If λ is even and δ odd the reduced left side is P L^a, nonconstant.
Thus λ,δ have matching parity ρ. An even slope of odd exponent
would kill Q and again leave a nonconstant product.

If even slopes remain, substitute x=w/2^s with s their minimum
2-adic valuation and clear factors exactly as in farall.md.
The even-slope products P₀,Q₀ differ at w=1, so the scaled leading
coefficient is nonzero modulo two. After cancelling common factors
the constant disappears, giving the impossible identity in variable
1+w with V(1)=1 and Q₀(0)=1 in that variable. Thus all slopes are odd.

Now MP reduces to y^t, t=h+ρ, and NQ to a reciprocal polynomial G
of degree t and constant 1. Again the leading coefficient y^t+G is
nonzero, so L has odd denominators. The observation forces c odd.
Write V for the reduction of L. It cannot be constant. Indeed V=1
would require a even, and the polynomial g−f(L−1) before translation
has degree ≤h+1−aB by the polynomial identity for K. After translation
and division by two it is NQ−(MP−NQ)(L−1), which would reduce to G
of degree t>h+1−aB. Hence b=deg V≥1. Comparing degrees in
(y^t+G)V^a=1+G G_a(V) yields b=t−deg(y^t+G)≥B−1+ρ≥2 since
deg(MP−NQ)=j. In particular t≥ab−1.

## Why V is a monomial

Over the binary field,

    G=(1+y^t V^a)/G_{a+1}(V).

Put V*=V(1/y), J=V G_a(V), and n=min(t,(a+1)b)≥ab−1.
Taking series at zero and using reciprocity of G gives

    1/(1+J) = 1+1/V*  mod y^n.

Indeed the reversed quotient is (1+y^t/(V*)^a) divided by the
geometric sum in 1/V*. Hence J(1+V*)=1+O(y^(n−b)).
Here n>b. If V(0)=0 then J has order b and V=y^b.
If V(0)=1, a must be even and J has order (2^v₂(a)−1)r₀=b
where r₀ is the order of V+1. For a≡2 mod 4 this gives V=1+y^b,
contradicting V(1)=1.

For 4|a we give a derivative argument. Remove common Frobenius
powers by writing V(y)=U(y^q) for the largest power of two q
possible. The last product estimate in the variable y^q holds
with precision at least (a−1)deg U−1. Relabel U as V and its
degree as b, so V'≠0. Logarithmic differentiation gives

    V'/(V(1+V)) + (V*)'/(1+V*) = O(y^(3b−2)),

since J=V(1+V^a)/(1+V). Multiply by y^b V(1+V)(1+V*).
The polynomial obtained has degree at most 3b−2 yet order at least
3b−1 since V(0)=1. Thus the identity is exact. Substituting 1/y
and using the chain rule gives the reversed identity. Together they
imply VV*=1 since the derivatives are nonzero, impossible for a
nonconstant polynomial with constant 1. This proves the claim.

## The remaining scales

Write T=t+ab, M₀=(a+1)b. Then G G_{a+1}(y^b)=1+y^T, so M₀|T.
Indeed G_{a+1}(y^b) divides both 1+y^T and 1+y^M₀, and its degree
ab exceeds M₀/2. We have T>M₀ by t≥ab−1 and b≥2. Exclude from
the next argument only even a with T=2M₀, exactly the exception
in the statement.

Write T=Hu with u odd and H a power of two. At u>1 with u∤M₀
the geometric lengths divisible by u must supply multiplicity H
at a primitive root, so t≥T−H and ab≤H. Here H≥4. If u|M₀
(including u=1), T/M₀ is a power of two ≥2, and ≥4 for even a
in the cases under consideration. Thus H≥4 here too.

Use the local comparison of farall.md at the following u-th roots:

* If u=1 use 1.
* If u>1 and either u∤M₀ or u|b use all nonidentity roots.
* Otherwise use the roots ζ with ζ^b≠1.

The factors contributing at a primitive root supply at least H
modulo two at all selected roots. The ordinary geometric lengths
lose at most H/4 modulo four as in farall.md since each contributing
length is <T. When u∤M₀ we can ignore the new factor entirely.
Otherwise its loss is also ≤H/4. In detail, write q=2^v₂(a+1),
p=2^v₂(b). Expand G_{a+1}(L) first at L=ζ^b, then substitute
L−ζ^b, of order p modulo two. At ζ^b≠1 the multiplicity before
substitution is q, with loss ≤q/2 for q≥2 or one for q=1.
At ζ^b=1 it is q−1 with loss ≤q/2 for q≥2, zero for q=1.
The latter estimate follows directly from binom(a+1,i+1).
After substitution the loss is at most p times the larger of
one and the previous loss, since at most one even perturbation
can contribute modulo four. Thus the loss is ≤pq/2 for odd a,
or ≤p for even a, as required by the bound on T/M₀.
Consequently NQ G_{a+1}(L) vanishes through local degree H/2
modulo four at every selected root.

But MP L^a ≡ y^T+2y^(T−b)J₀(y) modulo four with deg J₀≤b+1.
Indeed L≡y^b modulo two and B≤b+1−ρ, so just one perturbation
can contribute. As in (*) of farall.md the polynomial
J₀−((c−1)/2)y^b modulo two has exact multiplicity H/2 at each
selected root. This exceeds its degree in total. At u=1 we have
T≥6b so H/2>b+1. Otherwise there are at least 2u/3 roots since
a proper divisor of odd u is at most u/3, giving degree at least
T/3≥2b>b+1. This contradiction finishes the proof.

## Checks and limitations

farpower.py tests binary polynomial quotients and reciprocity, the
degree inequalities and exact integer identities. These finite
controls do not verify the full proof. The even case T=2M₀ allows
a larger loss in the last geometric factor. Coverage outside the
stated prefix, size and deficiency hypotheses remains open.
