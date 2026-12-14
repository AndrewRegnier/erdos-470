# What a prime-tuple construction could prove about odd weird numbers

A number is pseudoperfect if a subset of its distinct proper divisors
sums to the number. Every multiple is then pseudoperfect, by scaling.
An abundant number that fails this test is weird. Write I(n)=σ(n)/n.

## Classification for a fixed prime tuple

Take distinct primitive irreducibles f₁,…,fₖ in ℤ[x] of positive degree
and positive leading coefficient, jointly admissible (no prime divides
their product at every integer). Let G in ℤ[x] have positive leading
coefficient. Assume Schinzel's H. Then **all sufficiently large
simultaneous prime inputs give odd weird G(x) if and only if**

    G = B ∏ fᵢ^aᵢ,    aᵢ ≥ 0,    B itself odd weird.

Here prime inputs means integers x tending to positive infinity with
every fᵢ(x) prime. In the forward direction H ensures the input set is
infinite, including after any admissible progression restriction. The
classification includes arbitrary nonconstant polynomial factors not
required to be prime. With no prescribed primes the argument for such
a factor is unconditional. The proof does not exclude exceptional
inputs or a construction with nonpolynomial constraints.

### When all factors are prescribed

Put m=∏ fᵢ(x)^aᵢ. On prime inputs all these primes tend to infinity.
Eventually gcd(B,m)=1, and I(m) tends to one, even for arbitrary
positive exponents, by the upper bound ∏ p/(p−1) over the distinct
primes. An even B fails oddness. A deficient B stays deficient
eventually. A perfect or pseudoperfect B makes every multiple
pseudoperfect. If B is weird, the proper divisors of B have maximum
subset sum below B at most B−1. In the proper divisors of Bm the
digits divisible by m are exactly m times those proper divisors.
All remaining digits sum to σ(B)(σ(m)−m), which is less than m
eventually. No representation of Bm is possible, and abundance
persists. For an explicit sufficient cutoff with B weird, it suffices
that every new prime exceed 1+kσ(B), by telescoping consecutive integer
upper bounds on the prime ratios.

For the suggested polynomial identity the leading term of the formal
excess is (σ(B)−2B) times the leading term of m, after grouping
identical primes. A positive constant excess or an excess strictly
between σ(B) and the smallest new prime cannot persist with deficient
B, regardless of degree. With abundant B the excess grows at least
as fast as m, and with perfect B there is already a representation.
These arguments need no conjecture once the inputs exist.

In particular existence of such an admissible all-prime construction
under H is equivalent to already having one odd weird number. One
witness gives infinitely many others unconditionally by taking m to be
a sufficiently large prime. The fixed-core argument works for both
parities. In particular a fixed power of 2 is deficient. The familiar
even constructions must vary the core or use only finitely many
specializations for each core.

### Where the parity difference really occurs

Even if the exponents and the prime values vary arbitrarily, bounded
rank cannot produce infinitely many distinct primitive odd abundant
numbers. This is Dickson's finiteness phenomenon, not a new result.
Here primitive means all proper divisors deficient. See Dickson,
[DOI 10.2307/2370405](https://doi.org/10.2307/2370405), and the
workspace's effective support split.

Indeed, along a subsequence of fixed rank each sorted prime is fixed
or tends to infinity. At fixed primes each exponent is fixed or tends
to infinity. There must be some divergence. Deleting one copy of a
diverging prime or one with diverging exponent changes the index by a
factor tending to one, so primitivity forces limiting index two.
Writing B for the fixed powers and P for the fixed bases whose
exponents diverge gives

    σ(B) ∏_{p∈P} p = 2B ∏_{p∈P} (p−1).

If P is empty, a perfect B divides the later numbers. Otherwise its
largest prime cannot divide the right side unless it is 2. The only
even escape is P={2}, B=1. This explains the moving power of two
in even constructions. Neither 70 nor 6071999710 contradicts this
sequence statement. The former is a single finite example and the
latter is divisible by 70. No bounded-rank result decides the
unbounded-rank problem.

### When a polynomial factor is left free

Suppose a nonconstant irreducible h divides G but not f=∏ fᵢ.
There is an arithmetic progression on which G has a fixed
pseudoperfect divisor and the fᵢ remain jointly admissible.
It can be chosen inside any prior admissible progression, by first
making that affine substitution. Hence H gives infinitely many
counterexamples to universal weirdness on the prime inputs.
This is stronger than simply observing a limit for fixed prime rank.

**Proof.** Use the Chebotarev density theorem for primes splitting
completely in the splitting field of h. Discard the finitely many bad
primes dividing its leading coefficient, discriminant or the resultant
with f. The resulting primes have positive prime density and on each
there is a simple root of h avoiding f. In particular their reciprocals
have divergent sum. Fix one such odd prime r. We will construct a
pseudoperfect number r^a L with squarefree L from the remaining primes.

First select finitely many of the remaining primes whose subset sums
cover an interval of width at least r−1 (width is endpoint difference).
For large X there are ≫ X/log X available primes in [X,2X]. Pair
consecutive ones disjointly. Their gaps sum to at most X, so at least
half the pairs have gaps O(log X), and some common gap d occurs
≫ X/(log X)² times. Choosing one prime of each such pair gives
an arithmetic progression of step d and width ≫ X/(log X)².
Reserve d−1 available primes in [√X,2√X]. These are units modulo d,
so their subset sums cover every residue. Adding a unit to a nonempty
proper residue set and taking the union strictly increases its size.
The reserved total is O(√X log X), so matching residues fills an
interval of at least the required width after trimming that much from
the lower end. Denote the sum of all selected seed primes by C.

Enlarge the product of these primes to a squarefree L, still omitting
r, with L>2C and σ(L)>(r+2)L. This is possible by divergence of
the reciprocal sum. Choose a with r^a>L. Take independent copies of
the seed interval scaled by 1,r,…,r^a. They join into an interval
of width at least (r−1)σ(r^a)≥L, since each new step is at most
the previous width plus one. Its lower endpoint is at most
Cσ(r^a)<Lr^a.

Now insert every digit r^i u, in order of increasing i from 0 to a,
where u is a divisor of L other than L and the seed primes. These
digits are distinct, proper and unused. At i=0 each fits the width.
Their unscaled total is σ(L)−L−C>rL, so each finished layer supplies
enough width for the next one. The final upper endpoint exceeds Lr^a.
This proves pseudoperfection.

Hensel lifting at r and the Chinese remainder theorem give a class
x₀ modulo M=r^a L with M dividing h(x₀) and gcd(M,f(x₀))=1.
For x=x₀+Mt, all fᵢ remain irreducible over the rationals, and
admissibility follows by bijection away from primes dividing M and
nonvanishing at those dividing M. This also rules out nonunit
content. Positive leading coefficients persist. This proves the claim.

Under the usual Bateman–Horn asymptotic for both tuples, this class
even has relative frequency ∏_{p^b∥M} 1/[p^(b−1)(p−ν(p))] among
the original prime inputs, where ν(p) counts roots of f modulo p.
This follows by cancelling all other local factors and accounting for
the change of variable of length 1/M. No quantitative conjecture is
needed for the obstruction under H.

### Several parameters

For a product of prescribed primes the index argument requires only
that their minimum tends to infinity. No univariate hypothesis is
needed. If some remain bounded, pass to a subsequence and absorb
constant primes into B for fixed exponents. A genuinely independent
free factor can also be handled under the corresponding multivariate
prime-values conjecture in a growing positive region. Specialize h
in a coordinate in which it has positive degree, fixing the other
coordinates at integers preserving its leading coefficient,
discriminant and resultant with f. They are nonzero polynomials
before specialization by coprimality and characteristic zero.
Use a nonconstant irreducible factor of this specialization to find
the same root primes. Impose the resulting vector class modulo M
in all coordinates. The affine substitution preserves multivariate
irreducibility and admissibility. This last assertion about prime
values assumes the multivariate conjecture, not just univariate H.

### Concrete unconditional example

For G(x)=x(x²+14), require x prime. The progression

    x ≡ 1586608038436 mod 1720217395065

forces x²+14 to contain the pseudoperfect modulus. Its residue is a
unit, so Dirichlet gives infinitely many primes in the progression.
The accompanying verify194.py verifies the explicit 501-divisor
representation by its ten omitted proper divisors.

### Disposition of the Run 193 congruence

For N=Vq^a, q coprime to V and D=2V−σ(V), the exact excess is
2Vσ(q^(a−1))−Dσ(q^a). At a=1 the partial congruences and their
uniqueness bound recover exactly D(q+1)=2V−F. Without an independent
restriction on the residue or on D this gives no exclusion beyond
the original equation. No additional compute was used for this path.
