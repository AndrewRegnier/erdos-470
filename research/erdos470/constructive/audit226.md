# Run 226 — Audit of the cubefree excess classes

**Verdict.** The mixed product separation in [Run 225](run225.md)
passes written review. The conclusion is asymptotic in the common
least prime P. For each fixed ε>0 one needs a sufficiently small
fixed rank slack c=c(ε)>0. Fix the same squarefree kernel L for
both inputs, so Nᵢ=L sᵢ², with L,sᵢ squarefree and coprime.
Assume 2≤Eᵢ=σ(Nᵢ)−2Nᵢ<P and ω(Nᵢ)≤P^(2+c).
There is no upper bound on L and no primitivity assumption.

In fact **different rational square classes require**

    sf(E₁E₂) > P^(√exp(1)−ε),

where sf denotes the positive squarefree part. This implies the
reported product separation and leaves at most one class with
sf(E)≤P^(√exp(1)/2−ε). If any candidate has
sf(E)≤P^(√exp(1)−1−ε), there is no different class even among
all 2≤E<P for these P,L. The conclusions use
sf(E₁E₂)=sf(E₁)sf(E₂)/gcd(sf(E₁),sf(E₂))².

## Checking the local and distribution steps

Choose α strictly between √exp(1)−ε and √exp(1), taking ε small.
Fix z with α/(2√exp(1))<z<1/2 and b with 4z<b<2.
For each candidate call a prime r≡1 modulo 3 in (M,P^z] bad
if the Legendre symbol of −2EL at r is zero or negative. The
cutoff M is a sufficiently large fixed constant. If r divides
σ(N), then −2EL≡(2Ls)² modulo r and r<P, so r is good.
This applies also when powers of a square divide E.

Suppose one input had bad reciprocal mass at least γ, a fixed
small positive number. With M>10/γ split off two disjoint subsets
each of mass between γ/4 and γ/2 by greedy summation. For primes
q in a dyad (x/2,x] within [P^b,P²], count pairs r,j in those
respective sets with q≡−1 modulo r and q²+q+1≡0 modulo j.
Each pair determines a distinct modulus rj and two reduced classes.
Bombieri–Vinogradov at x and x/2 gives total multiplicity
≫x/log x because P^(2z) lies below √x by a fixed power. The
sum of squared multiplicities is O(x/log x) by Brun–Titchmarsh.
The combined moduli are at most P^(4z), below x by a fixed
power, and the reciprocal totients sum to O(1) after splitting
by equality or inequality of each of the two coordinates.
All constants are uniform over the choices of the two sets.

Consequently Cauchy–Schwarz gives ≫x/log x distinct primes q
which cannot appear at **either** cubefree exponent. Summing
over the disjoint full dyads gives omitted reciprocal mass μ>0
independent of P,L. But the saturated log index through P^(2+2c)
is at most log(2+2c)−μ+o(1) by Mertens. The remaining primes
contribute O(P^(−c)) at the assumed rank. Choosing c sufficiently
small contradicts abundance. Therefore each bad mass is <γ.

## Checking cancellation and the Burgess parameter

For different square classes the primitive quadratic character χ
attached to sf(E₁E₂) is nonprincipal and even. Its conductor is
at most 4 sf(E₁E₂). If the displayed bound failed this is ≤P^α
for sufficiently large P. On any prime good for both inputs,
the product of the two local signs is χ(r)=1 because the common
multiplier −2L cancels. A prime dividing either Eᵢ is already bad
for that input, even if it disappears from the conductor. Thus
the reciprocal mass of χ(r)≠1 in the test range is below 2γ.
[Cancel224](Cancel224.lean) checks the underlying field identity.

For clarity, choose x₀ strictly between max(z,α/2) and √exp(1)z.
Apply the [degree-two argument](higher223.md) with ψ the odd
nonprincipal character modulo 3, X=P^x₀, Z=P^z and convolution
1*ψ restricted to integers coprime to the product of primes ≤M.
Neither χ nor χψ is principal, by nontriviality and parity.
Their primitive conductors are ≤3P^α, with squarefree odd part
and bounded 2-part. Any cancellation at 3 is immaterial on the
restricted domain. In the twisted hyperbola sum the shortest
inner length is √X. Burgess with a sufficiently large fixed h
works since α(h+1)/(4h)<x₀/2. Thus the twist is o(X), whereas
the untwisted weight is C(M)X+o(X) with C(M)>0.

The normalized cost of discarding inert squares is at most
4∑_{j>M}1/j²+o(1). Discarding split factors above Z costs at
most 2 log(x₀/z)+o(1)<1 in the limit. Each remaining prime with
χ(r)≠1 costs at most (4+o(1))/r in normalized units, uniformly
since X/Z grows by a fixed power. These estimates give a fixed
positive lower bound for the bad mass independent of sufficiently
large fixed M. Choose γ below one third of that bound, then M
large enough for both the discard and the atom size, then c.
This contradicts the upper bound and verifies the claim. The
audit uses the classical prime distribution and character sum
theorems as inputs. Only the local cancellation is Lean checked.

## A separate common-divisor restriction

For any two distinct inputs Nᵢ=C Aᵢ with all prime factors ≥P
and 0<Eᵢ<P, assume gcd(C,Aᵢ)=1 for both i. Then

    σ(C) | E₂ A₁−E₁ A₂,   σ(C) < P max(A₁,A₂),
    C² < P max(N₁,N₂).

The divisibility follows by expanding the excesses and using
multiplicativity. A zero difference would imply A₁ divides A₂
and conversely since gcd(Aᵢ,Eⱼ)=1. The strict size inequality
follows because both products in the difference are positive.
In the fixed-L cubefree setting one may take C=L gcd(s₁,s₂)².

When ω(L)≥2 and the two excesses lie in the same square class,
write Eᵢ=F uᵢ² with F squarefree, Aᵢ=aᵢ². Then v₂(Eᵢ)=1 since
4 divides σ(L), so v₂(F)=1 and both uᵢ are odd. The determinant
factors as F(u₂a₁−u₁a₂)(u₂a₁+u₁a₂). One parenthesis has 2-adic
valuation exactly one. Therefore one of the two nonzero
parentheses is divisible by 2^(v₂(σ(L))−2), and

    2^(v₂(σ(L))−2) ≤ 2 max(a₁,a₂) √(max(E₁,E₂)/F).

These are pairwise restrictions. They leave an individual tiny
excess possible and give no general exclusion of its square class.
