# Run 222 — A uniform obstruction for square inputs via Eisenstein norms

Write P for a growing lower bound on the prime factors of an odd square
V. Let F=σ(V)−2V, a signed odd integer. Let χ be the primitive quadratic
character attached to the squarefree part of −2F. Assume its conductor
is at most P^3.07. This holds, for instance, if 8·|F|≤P^3.07, where |F|
denotes absolute value. The conductor may grow with P. The character
is nonprincipal and differs from ψ=(−3/·), the nonprincipal character
modulo 3, since the squarefree part is even.

**Uniform conclusion.** For some absolute μ>0, primes q in
[P^1.98,P²] with q absent from V or with exponent different from
2 modulo 6 have reciprocal mass at least μ. In particular for the
square of a squarefree integer the entire μ is omitted. This applies
to either sign of F, including 2≤F<P and small positive deficiencies.
There is no requirement of primitivity.

## The forbidden receiving primes

For each odd prime ℓ<P dividing σ(V), the congruence

    (2√V)² ≡ −2F  (mod ℓ)

has nonzero left side. Hence ℓ does not divide F and χ(ℓ)=1.
In particular every prime ℓ≤Z=P^0.98 with ℓ≡1 mod 3 and χ(ℓ)≠1
is forbidden as a factor of σ(V). Denote these primes by H. We claim

    ∑_{ℓ∈H} 1/ℓ ≫ 1

uniformly. The argument also proves this claim for any primitive
quadratic character of conductor ≤P^3.07 other than 1 and ψ.

Put X=P^1.56 and let M be the product of all primes ≤101.
Write r(n)=∑_{d|n}ψ(d). This multiplicative function is nonnegative.
At primes 1 mod 3 it has value a+1 on exponent a, and at primes
2 mod 3 it vanishes on odd exponents and is one on even exponents.
For Y tending to infinity,

    ∑_{n≤Y, (n,M)=1} r(n) = cY + O(√Y),
    c = (φ(M)/M) L(1,ψ) ∏_{p|M}(1−ψ(p)/p)>0.

Indeed in the convolution of 1 and ψ restricted to integers coprime
to M the first factor sums to Yφ(M)/M+O(1) and the second has bounded
partial sums. Splitting at √Y gives the formula by summation by
parts. Positivity also follows by grouping 1/(3j+1)−1/(3j+2).
In particular the sum is O(Y) for Y≥1.

On the same domain the twisted sum satisfies

    ∑_{n≤X, (n,M)=1} r(n)χ(n) = o(X).

To check uniformity, use the classical Burgess bound for a primitive
nonprincipal Dirichlet character ξ modulo f with cubefree f, or f
equal to a cubefree part times a bounded factor. For any fixed
integer k≥2 and ε>0 the interval bound is

    ≪_{k,ε} Y^(1−1/k) f^((k+1)/(4k²)+ε).

In the bounded-factor case split the interval into progressions
modulo the bounded part, taking that part coprime to the cubefree
part. On each progression the other character is a constant times
a translate of that character. A bounded primitive modulus can
instead be treated by periodicity. These statements suffice since
primitive quadratic conductors have squarefree odd part and 2-part
at most 8. For χ and χψ the primitive conductors are at most
3P^3.07 and neither underlying character is principal. On integers
coprime to 6 the character χψ agrees with its primitive character,
as the only possible cancelled conductor factor is 3. Restriction
to integers coprime to M costs just inclusion-exclusion.

Thus for Y≥√X=P^0.78 the sums of either restricted character
are ≪YP^(−η) for an absolute η>0. Indeed with k=100,
3.07·101/400<0.78, leaving room for sufficiently small ε and
the constant factors. In the hyperbola identity for the twisted
convolution χ * (χψ), each outer variable is ≤√X and every
inner sum has length X/d≥√X, including the subtracted rectangle
with side √X. This gives O(X log X · P^(−η)) as asserted.

Consequently the nonnegative sum of r(n)(1−χ(n)) on this domain
is ∼cX. For r(n)>0 every prime 2 mod 3 occurs to even exponent.
A prime dividing the conductor can make χ(n) **zero even at an
even exponent**. For these exceptional primes j≡2 mod 3 one must
account for j²|n separately. We do this uniformly by
discarding all n divisible by the square of any prime 2 mod 3.
Their total r-weight is at most

    ∑_{j>101 prime, j≡2 mod 3} ∑_{m≤X/j², (m,M)=1} r(m)
       ≤ (cX)∑_{j>101} 1/j² + O(√X log X),

since r(j²m)=r(m). The series is at most 1/101, so the removed
twisted difference costs at most 2cX/101+o(X). On what remains
all prime factors are 1 mod 3.

Also remove n divisible by a prime ℓ>Z with ℓ≡1 mod 3. For these
primes r(ℓm)≤2r(m). The cost in twisted difference is at most

    4∑_{Z<ℓ≤X, ℓ≡1 mod 3} (cX/ℓ+O(√(X/ℓ)))
      = (2 log(1.56/0.98)+o(1)) cX.

Indeed the error is O(X/log X) by the prime number theorem, and
the main term uses Mertens in the fixed progression 1 mod 3.
Since 2 log(1.56/0.98)+2/101<0.96, a positive fraction remains.
Each contribution now requires ℓ∈H. Bounding the difference by 2
and using r(ℓm)≤2r(m) gives cX/30≪X∑_{H}1/ℓ, as required.

## From receivers to a positive loss of support

Retain a subset H' of H with reciprocal mass bounded above and
below by absolute positive constants, by stopping once the lower
bound is reached. Each ℓ∈H' supplies exactly two nonzero residue
classes of roots of q²+q+1 modulo ℓ. For primes q in a dyad
(x/2,x] contained in [P^1.98,P²], let Z(q) count how many of
these moduli have q in a forbidden class. Bombieri–Vinogradov
at x and x/2 applies since P^0.98 is below x^0.5 by a fixed power.
Uniformly, even though H' depends on V,

    ∑_q Z(q) = 2(Li(x)−Li(x/2))∑_{ℓ∈H'}1/(ℓ−1) + o(x/log x)
             ≫ x/log x.

Distinct ℓ,j∈H' give four reduced classes modulo ℓj≤P^1.96.
Brun–Titchmarsh applies with log(x/(ℓj))≫log x. It bounds the
pair count by O(x/((ℓ−1)(j−1)log x)). Thus ∑_q Z(q)²≪x/log x,
and Cauchy–Schwarz yields ≫x/log x primes with Z(q)>0. Such a
prime cannot occur with exponent a≡2 mod 6 because Φ₃(q)
divides σ(q^a) whenever 3 divides a+1. Summing over disjoint
full dyads proves the asserted positive reciprocal mass.

## Consequences and scope

If all positive exponents are 2 mod 6 and I(V)≥2−o(1), then
ω(V)≫P^(2+c₀) for an absolute c₀>0. Indeed log I(V) is bounded
above by the reciprocal prime mass of its support plus O(1/P).
Mertens up to P^(2+c₀) gives at most log(2+c₀)−μ+o(1) there.
Choose c₀ so log(1+c₀/2)<μ/2. Positive absolute reciprocal mass
must remain above P^(2+c₀). This proves the rank bound directly
for such inputs with 2≤F<P. Any odd abundant input with 2≤F<P
is weird since only the proper divisor 1 is below P.

For nonsquares V=L s² with L squarefree the same proof uses
(2Ls)²≡−2FL mod ℓ. It works if the primitive character of −2FL
has conductor ≤P^3.07 and is neither principal nor ψ. In this case
the omitted-mass conclusion still allows linear exponents at the
forbidden q. For cubefree V one can exclude that alternative if
L itself is polynomially bounded in P, since then it has bounded
rank. In particular for 2≤F<P and L≤P^2.06 the conductor bound
holds and the exclusions are automatic. If L>1, every prime in L
is ≥P and coprime to F, so for P>3 some prime >3 survives in
the conductor. If L=1 use the original parity argument.
A large uncontrolled L is a genuine limitation. No all-cubefree
claim follows here. This is a written argument using the classical
Burgess, Bombieri–Vinogradov, Brun–Titchmarsh and Mertens theorems.

## Simultaneous exclusion of both cubefree exponents at lower conductor

Even without a size bound on L, a mixed cubefree input with the
nonexceptional character of −2FL of conductor ≤P^1.45 satisfies
the same rank bound when I(V)≥2−o(1). Here both exponents can be
forbidden at the **same** source prime.

Repeat the argument with X=P^0.75, Z=P^0.48, and M the product
of primes ≤10000. The inequalities are 1.45·101/400<0.375
and 2 log(0.75/0.48)+2/10000<0.90. Thus after the removals at
least 0.09cX of the twisted difference remains. This requires
∑_{ℓ∈H, ℓ>10000} 1/ℓ ≥0.02 for large P. Indeed each such ℓ
costs at most 4(cX/ℓ+O(√(X/ℓ))) and all errors sum to
O(√(XZ))=o(X). We can therefore pick two disjoint subsets of
such ℓ, each with reciprocal mass between 0.005 and 0.006.

For q in the same dyads as above, count ordered pairs (ℓ,j) with
ℓ in the first set and j in the second, q≡−1 mod ℓ and Φ₃(q)≡0
mod j. The two reduced classes modulo ℓj≤P^0.96 give first
moment ≫x/log x by Bombieri–Vinogradov. Each modulus occurs only
once because the sets are disjoint. In the second moment, two
pairs impose at most four classes modulo the product of their
distinct primes, at most P^1.92. Brun–Titchmarsh again applies.
Summing the resulting reciprocal totients costs O(1), by splitting
according to equality of first coordinates and equality of second
coordinates, and using the bounded reciprocal masses. Thus a
positive proportion of source primes have both q+1 and Φ₃(q)
divisible by forbidden primes. Neither exponent one nor two is
possible there. Mertens gives the rank conclusion as before.

When L is large and coprime to F, its prime factors survive in
the conductor, so this last criterion need not apply. In particular
it leaves the large-L tiny-excess problem open.
