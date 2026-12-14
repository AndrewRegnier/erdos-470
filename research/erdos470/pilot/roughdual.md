# A bounded list across different prime cutoffs

Ordinary proof for review. Write sf for the signed squarefree part,
I(n)=σ(n)/n and use natural logs. Fix A,C,c>0. Let X tend to infinity.
Take the **union** over all real B≥X^(1/A) and all odd positive n=wh
where w is the full part below B, h>1 has all primes ≥B, and

    I(w)<2,    τ=2/I(w),    Y=B^τ≥exp(c)B,    log h≤CY.
    E=σ(n)−2n ≠ 0,    E/n ≥ −1/(log B)²,    K=sf(n).

Then there are O_{A,C,c}(1) distinct values

    d=sf(−2KE),   |d|≤X.

There is no size ceiling on w, K or positive E individually.
This strengthens the variable-offset count of inertprefix.md.
Unlike the zero-density route of kernelzero.md the count below
uses only fixed-progression prime estimates, elementary upper
sieves and finite-dimensional duality.

In particular for E twice a positive square, d=−K. Among candidates
admitting such a cut with K≤B^A, **every interval [U,U^b]** for fixed
b>1 contains only O_{A,b,C,c}(1) distinct K. Apply the theorem with
X=U^b and A replaced by Ab. Taking b=2 and iterating squaring from
2 gives O(1+log log V) distinct K through V, and convergence of
the sum over distinct K>1 of (log K)^(−s) for every s>0.
For E=2 a solution would be odd weird since 2 cannot be formed
from distinct odd proper divisors and the excess is the complement
of a representation of n. The count does not exclude even one
such solution, bound multiplicity, or cover all odd weird numbers.

## A frequent order

Write L=log B, u=min(c/2,log 2), Z=Y exp(−u). Saturating every prime
from B through Z gives index at most

    ∏ (1−1/p)^(−1) = log Z/L + o(1/L) = τ−u/L+o(1/L)

by Mertens with the classical prime number theorem error. But
I(h)≥τ−1/L². Thus primes above Z must supply ≥u/(3L) in log index
for large B, since τ≤2. Those above DY contribute O(C/(DL)),
using log h≤CY and log(p/(p−1))≤2/p. Those above Z with exponent
at least T contribute O(C/(TL)) by the same budget. Fix D,T large
in terms of C,c. There must be ≫ Y/L primes in (Z,DY] of exponent
a<T. Choose a prime q dividing a+1 for each, allowing q=2.
For some common q≤T there are ≫ Y/L such bases p.

## A common pool independent of B and w

Let χ be the primitive quadratic character attached to d, of
conductor ≤4X. Set δ=1/(1000(1+A)T), and fix 0<α<δ later. Use

    P={r prime : X^α<r≤X^δ, r≡1 mod q}.

All these primes are below B. Take as testers those with χ(r)=−1
and r not dividing w. If p has order q modulo a tester then
r divides σ(p^a), hence σ(n). But r does not divide n=K y², and
−2KE ≡ (2Ky)² mod r is a nonzero square. This contradicts χ(r)=−1.
Thus q−1 classes are excluded besides zero, including −1 when q=2.

Write M for the reciprocal sum of testers. The number of eligible
bases in (Z,DY] is

    ≪ D Y exp(−(q−1)M)/L + Y^(1/2).

Indeed use the Selberg square from ../split_tail_sieve.md at z=Y^(1/8)
with zero forbidden at each prime through z, adding the order classes
at testers. All bases exceed z. In the denominator restrict the
Euler product to primes ≤B^(1/(1000T)), including all testers.
In its normalized measure the expected log of the squarefree
product is at most T times the sum of log r/r up to that cutoff,
≤(1/1000+o(1))L. Markov retains at least half the product through z.
The product is ≫_T L exp((q−1)M) by Mertens and the extra classes.
The error is O(z⁴). In particular the implied constants do not
depend on α. Comparison with the frequent order gives M=O_{C,c}(1).

Omitted primes dividing w cost at most 2 log I(w)≤2 log 2 in
reciprocal mass, since I(w)≥∏_{r|w}(1+1/r). Ramified primes cost
O(X^(−α) log(4X)). Thus with S the reciprocal sum of P,

    ∑_{r in P} χ(r)/r ≥ S−O_{C,c}(1)−o(1),
    S = log(δ/α)/(q−1)+o(1).

The second formula is the prime number theorem in fixed progressions.
Choose α sufficiently small once for all q≤T to make the first sum
at least one. Crucially X can be much smaller than B^A. Neither
the pool nor the bias threshold depends on the particular cut.

## Saving a logarithm by duality

For any coefficients a_n supported on [H,2H) with all prime factors
of n exceeding X^α, H≥X^9, we claim

    ∑_χ |∑ a_n χ(n)|² ≪_α H/(log X) ∑ |a_n|²,

summing over all primitive Dirichlet characters of conductor ≤Q=4X.
By duality it suffices to bound the squared norm of ∑ b_χ χ(n)
on this support by the same factor times ∑|b_χ|². Majorize the
indicator on the interval by W(n)=(∑_{d|n,d≤v} λ_d)² for v=X^(α/2),
using the zero-class Selberg weights of ../split_tail_sieve.md.
Here λ₁=1, |λ_d|≤1, and ∑ W(n)≪H/log v+v² by the same denominator
estimate (restrict the product to primes ≤v^(1/4)). This bounds
each diagonal entry.

For distinct primitive χ,ψ the product χ times conjugate ψ is
nonprincipal modulo the lcm of their conductors by uniqueness
of primitive induction. On multiples of [d,e] its interval sum
is zero if that step is not coprime to the modulus, and otherwise
O(Q²) by factoring out the step and cancelling complete periods.
Expanding W gives O(v²Q²) per off-diagonal entry. There are
O(Q²) characters, so the absolute row sums off the diagonal are
O(v²Q⁴)=o(H/log X). The claim follows by 2|ab|≤|a|²+|b|².

Raise the pool sum to a fixed integer power j with αj>10. Its
coefficients a_n=u_n/n count ordered products of j pool primes
with u_n≤j!, ∑a_n=S^j. All occupied dyadic blocks satisfy the
support requirements. On each, H∑a_n²≤j!∑a_n. Cauchy over
O_j(log X) blocks cancels the saving in the claim. Thus

    ∑_χ |∑_{r in P} χ(r)/r|^(2j) ≪_{α,j} j! S^j = O_{A,C,c}(1).

Each biased character contributes at least one. Take the union
over q≤T and use uniqueness of the signed squarefree class for
a primitive quadratic character (including d=1 separately).

## A cost for the exceptional prime at excess two

For E=2 and fixed K>1 we can go further. Along any sequence with
the same cut assumptions and B tending to infinity, necessarily
K=p is prime, p≡3 mod 4, and

    Y/B = O_{p,C}(1),
    log h/Y ≥ (p−2)((Y/B)^(1/(p−2))−B/Y) − o(1).

In particular every fixed K is excluded when Y/B tends to infinity.
This conclusion concerns the cost of h even when w varies.

Indeed for a fixed prime q for which the conductor of χ does not
divide q, the inert tester mass through B^(1/(1000q)) tends to
infinity by the prime number theorem in fixed progressions.
Half the units reducing to 1 modulo q in the common modulus
are inert, since otherwise χ would factor modulo q. Primes of w
cost bounded mass as before. The same sieve on any fixed band
[aY,bY] with 0<a<b gives o(Y/L) bases with q dividing the length
(exponent plus one). Here we count only bases ≥B. Thus the
frequent order forces the conductor to be a prime p, giving the
asserted form of K since the class is −K. Also p divides n and
cannot divide σ(n)=2(n+1). For q=p this forbids bases 1 modulo p
by the geometric series. Every other base with length divisible
by p costs at least p−1 copies of its logarithm in log h.

Put ρ=(p−2)/(p−1). On any fixed band as above, the bases with
length not divisible by p contribute o(1/L) in log index. Indeed
for exponents below any fixed T take a finite union over q≠p.
Larger exponents contribute O(C/(aTL)), then let T tend to
infinity. If Y/B were unbounded, pass to a subsequence tending
to infinity. Saturate through Y, but remove the missing primes
1 modulo p in [Y/F,Y] for fixed F>1. This loses
(1−ρ) log F/log Y + o(1/L) in log index by the fixed progression
theorem. Above Y the total gain is ≤2C/log Y. Choosing F large
contradicts I(h)>τ. Thus Y/B stays bounded.

Pass to any subsequence with Y/B tending to R and log h/B tending
to H. Now L log τ tends to log R. For fixed F>1 the contribution
to L log I(h) above FB is O_C(R/F). Within [B,FB] only primes
outside 1 modulo p with length divisible by p matter in the limit.
There are at most (H/(p−1)+o(1))B/L of them by cost. Their
reciprocal sum is maximized by the smallest allowed primes.
For any t>1+H/((p−1)ρ), the interval [B,tB] contains enough
allowed primes by the progression theorem, with reciprocal sum
(ρ log t+o(1))/L. The difference between log index and reciprocal
weight costs O(1/B) in the upper bound. Taking F to infinity
then t down to its threshold gives

    log R ≤ ρ log(1+H/(p−2)).

Consequently H/R ≥ (p−2)(R^(1/(p−2))−1/R). In the cost statement
the subtraction accounts for the absent primes below B. This
inequality holds at every subsequential limit.

## Combining with the nonreal zero argument

At E=2 there is η=η(C,c)>0 such that either K≥B^η or K belongs
to the finite set of primes p≤T just analyzed, for all sufficiently
large B. In particular along Y/B tending to infinity only the
first alternative survives. This uses more analytic input than
the list bound.

To see this assume K≤B and take the frequent q above. Use all odd
testers through B^b with b=1/(1000T), omitting divisors of w.
The same argument bounds the inert reciprocal sum in this progression
by a constant even after restoring divisors of w. If the conductor
divides q then K=q as above (K=1 is impossible by parity).
Otherwise apply the smoothed prime sum and Hadamard argument of
kernelzero.md starting at its weight W, with ℓ=q, h there equal
to q−1, and conductor ≤4B. Those steps need only the bounded
inert sum, this conductor bound and nonprincipality of every twist.
For q=2 the progression consists of odd primes and the only twist
is principal before multiplication by χ. Hence a primitive character
of conductor f≤4TB and in fact f≤4TK has a nonreal zero within
O_{C,c}(1/log B) of 1. The classical zero-free region for nonreal
zeros gives log(4TK) ≫_{C,c} log B, as required.

## Checks and limits

roughdual.py and roughdual.log check finite order exclusions,
the splitting congruence, exact rational Selberg main terms,
period cancellation and moment expansions. They do not verify
the asymptotic estimates. There is no practical numerical bound
on the list size here, and no Lean verification.
