# A bounded list and a nonreal zero forced by rough excess two

Fix A,C>0. Write N=K m², K squarefree, E=σ(N)−2N, and let B grow.
Suppose N is odd, E>0, all prime factors of N are ≥B and log N≤CB².

* For E=2, at most **O_{A,C}(1)** distinct K≤B^A can occur at
  each B. This includes K prime. The same holds for E twice any square.
* For squares N that are weird and log N≤5B² there are at most
  **O(1)** possible squarefree parts of E at each B. Moreover
  sf(E)≥B^c for an absolute c>0 once B is large.
* Under GRH for Dirichlet L-functions there are **no** candidates
  in either of those ranges for sufficiently large B.

The list bounds are unconditional. They improve the logarithmic
bounds of [kernelbias](kernelbias.md). They do not identify any
element of a list or show unconditionally that it is empty.

Here is the more general statement behind the assertions. Suppose
log K≤√B, d=sf(2KE)≤B^A. Put Δ equal to the fundamental discriminant
of the square class −d. Exclude the case where |Δ| is an odd prime
bounded by H+1, for H=H(C) below. For each remaining d, some
primitive character of conductor f≤(H+1)|Δ| has an L-zero ρ with

    |1−ρ| ≤ R/log B,     |Im ρ| > 1/log B,

where R depends only on A,C. The character is the primitive character inducing
a twist specified below. A real exceptional zero alone cannot provide this sign.

## From a frequent exponent to a positive smoothed prime sum

Use the frequent-exponent argument in [kernelbias](kernelbias.md).
It used only log K≤√B, abundance and the log-size bound. Some even
a with 2≤a≤H occurs at ≫_C B²/log B primes. Fix an odd prime ℓ|a+1.
Write h=ℓ−1 and χ for the primitive quadratic character of Δ. For
r prime with r≡1 mod ℓ and χ(r)=−1 the nonidentity ℓth roots
are excluded for every such exponent-a prime q. Indeed r|σ(q^a)
would give −2KE≡(2Km)² mod r, incompatible with χ(r)=−1.
The same upper sieve there, using all those testers through B^b
with Hb<1/20, gives

    ∑_{r≤B^b, r≡1 mod ℓ, χ(r)=−1} 1/r ≤ M(C).

Here the local count at a tester is ℓ<r, so there is no need for
a lower cutoff. For χ(r)=0 the product of the distinct r divides
|Δ|≤4B^A.

Write L=log B. For x=λ/L consider the weight W(t)=t² exp(−t).
For fixed λ the sum of W(x log r)/r over r≡1 mod ℓ tends to
1/h by the prime number theorem in fixed progressions (equivalently
differentiate the Euler products twice at 1+x). The part above
B^b tends to (1+bλ) exp(−bλ)/h by partial summation. Choose
λ₀≥1 large enough that this tail limit is below 1/(32h).

Take λ=2^j λ₀ for 0≤j<J, with J fixed sufficiently large in
terms of C. For any t>0,

    ∑_{j≥0} W(2^j t) ≤ 4/3+12 < 14,

by using u² through u=1 and 6/u thereafter. Thus for some j the
weighted inert sum through B^b is at most 14M/J < 1/(16h).
The ramified primes contribute o(1) uniformly over this finite
choice of λ. Indeed those ≤L² contribute O((log L)^3/L²) by
summing over all integers, and there are O_A(L) larger ones.
The limits for the prime sums hold simultaneously for these finitely
many λ. Subtracting twice the inert sum, bounding the entire upper
tail adversely and removing the ramified primes gives

    ∑_{r≡1 mod ℓ} χ(r) W(x log r)/r > 1/(2h).                 (1)

## Sign of the zero contribution

By orthogonality (1) is the average over all characters ψ mod ℓ
of the corresponding twisted prime sum over all primes. Some twist
has real part >1/(2h). Let ξ be its inducing primitive character.
It is nonprincipal since otherwise χ would factor modulo ℓ,
impossible by the exclusion on |Δ|. Its conductor divides lcm(ℓ,|Δ|).
Changing to ξ alters at most the prime ℓ, since χ is primitive
and no other local conductor can drop. This costs O_C(x²).
Prime powers of degree ≥2 also cost O(x²), by absolute convergence
of ∑_{p,j≥2} j(log p)²/p^j. Consequently at s=1+x,

    x² Re (L'/L)'(s,ξ) > 1/(3h).                            (2)

In the remainder L(s,ξ) denotes the Dirichlet function, distinct
from the scalar L=log B. The Hadamard product of the completed
primitive L-function gives, counting nontrivial zeros with multiplicity,

    (L'/L)'(s,ξ) = −∑_ρ 1/(s−ρ)² + O(1).

The error is the bounded gamma derivative near 1. For ρ=1−u+iv
the real contribution is (v²−(x+u)²)/((x+u)²+v²)². In particular
only |v|>x+u can contribute positively.

To bound the distant zeros set y=R/L with R≥max λ fixed. The
real-part logarithmic derivative formula for the completed function
at 1+y gives

    ∑_ρ (y+u)/((y+u)²+v²) ≪ log(2f)+1/y.

Indeed the constant real part in the Hadamard expansion cancels
by the functional equation and conjugation, and the Euler series
is bounded by −ζ'/ζ(1+y). For |1−ρ|≥y we have
|1+y−ρ|≤2|1+x−ρ|. Their total absolute contribution after multiplying
by x² is therefore

    ≪ (x²/y)(log(2f)+1/y) ≪_{A,C} 1/R.

Choose R sufficiently large. Equation (2) now requires a positive
contribution inside that disk. This proves the claimed nonreal zero.

## Counting and the lower bound

Use [Gallagher's log-free density estimate, equation (1.3) in
Thorner and Zaman](https://arxiv.org/html/2208.11123v4#S1.E3).
Across all primitive Dirichlet characters of conductor ≤Q, the
number of zeros with real part >α and height at most Q is
≪ Q^{O(1−α)}. Take Q=4(H+1)B^A and α=1−2R/log B.
This gives O_{A,C}(1) zeros. For each ξ and each of the boundedly
many choices of ℓ,ψ the original χ is uniquely the primitive
character inducing ξ times the conjugate of ψ. Thus only boundedly
many d occur. The classical zero-free region for Dirichlet
L-functions excludes nonreal zeros with real part above
1−c₀/log(f(|v|+3)) for an absolute c₀>0. Hence log f≫_{A,C} log B,
so d≥B^{c(A,C)} for some positive c. GRH rules out the whole disk
eventually.

For E twice a square, d=K>1 by parity and K≥B, so the conductor
exception never applies. For weird squares the [first-failure
argument](kernelbias.md) gives E=O(B) under the stated log bound.
Then K=1, E odd, d=2 sf(E), Δ=−8 sf(E) and A=2 suffices.
This proves the introductory assertions.

## A wider conditional exclusion

For E twice a square, GRH even excludes log K ≤ B^η for some
η=η(C)>0 under the same size and roughness assumptions. Indeed
choose δ from the proof of (1) in [kernelbias](kernelbias.md),
which only uses log K≤√B and the absence of ramified tester primes
there. Take η=min(1/4,δ/10). That bias requires a nonprincipal
twist with reciprocal prime sum of absolute value at least one on
(B^δ,B^b]. Under GRH the standard explicit-formula bound
∑_{n≤t} Λ(n)ξ(n) ≪ √t log²(ft) and partial summation give instead
O(B^(−δ/2) log²(fB))=o(1), since f≤4(H+1)K. Prime powers contribute
within the same error and the omitted prime ℓ lies below the interval.
This extension relies on GRH throughout the indicated conductor range.

## Verification boundary

[Finite controls](kernelzero.py) · [Output](kernelzero.log).
These check geometric weights, signs and comparison of zero kernels,
finite-group orthogonality and examples of nontrivial restriction
to a progression. They do not locate any L-zero or certify the
analytic argument. The proof is for review, without Lean verification.
