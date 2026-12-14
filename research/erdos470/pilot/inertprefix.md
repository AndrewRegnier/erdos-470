# Removing deficiency one from every fixed logarithmic range

Let B grow, use natural logs and write I(n)=σ(n)/n. For odd n write
w for the entire part supported on primes below B, with n/w>1.
Assume w deficient and put τ=2/I(w), Y=B^τ≥B(log B)³.
For w=1 this gives Y=B². There is no gap hypothesis in the sieve.

**Odd almost-perfect prefixes.** For each fixed 0<ε<1/2,

    σ(n)=2n−1   implies   log n > Y (log B)^(1/2−ε)

eventually. In particular no such prefix can occur in any fixed
logarithmic range log n≤C Y. This removes the need to analyze the
number or spacing of factors left after a deficiency-one prefix in
those ranges. The same bound holds for σ(n)=2n+E with any fixed
nonzero odd E, of either sign.

**Variable offsets.** Fix C>0. Among odd n with

    σ(n)=2n+E,  0<|E|≤B^C,  |E|/n≤1/(log B)²,  log n≤C Y,
    n=K y² with K squarefree and K≤B^C,

there are at most O_C(log B) distinct signed squarefree parts of
−2KE. In particular for E=2 there are at most O_C(log B) distinct
K in this range. For odd E we have K=1 and this bounds the number
of possible signed squarefree parts of E. It does not bound the
number of solutions with one such squarefree part. The proof uses
the splitting test of ../split_tail_sieve.md with a uniform sieve
and the multiplicative large sieve.

## A common local test

Let Δ be the fundamental discriminant associated with the signed
squarefree part of −2KE, using the principal character for a square.
For odd primes r not dividing 2KE, divisibility r|σ(n) implies

    (2Ky)² ≡ −2KE (mod r).

Thus χ_Δ(r)=−1 rules out r|σ(n). For any prime p with exact
exponent a in n and any odd prime q|a+1, every tester r≡1 mod q
with χ_Δ(r)=−1 and r∤2KE excludes all q−1 classes of order q
for p modulo r. Indeed in such a class r divides σ(p^a).

Only O_C(1) primes ≥B divide K. All other primes ≥B in n have
even exponent. Each with exponent a<T has an odd prime q≤T+1
dividing a+1. We next bound how many bases can pass these tests.

## The upper sieve

Write L=log B. Count primes p in a dyadic interval [X,2X] with
B/2≤X≤B³. Sieve the integers there by the zero residue at every
prime up to z=X^(1/8) and the q−1 additional classes at testers
in [R,B^δ], where δ>0 is a sufficiently small absolute constant
and R→∞. The candidate primes exceed z. For the two choices below
R is much larger than q. Uniformly the number passing is at most

    O( X/L · exp(−(q−1) ∑_{testers} 1/r) + X^(1/2) ).          (1)

Here and below r dividing 2KE is omitted from the tester sum.
For details use the Selberg square in ../split_tail_sieve.md,
with g(r) the excluded proportion and H(r)=g(r)/(1−g(r)).
The error O(z⁴) there uses only that the number of excluded classes
at each prime is at most that prime. To lower-bound the denominator
∑_{d≤z} H(d) on squarefree d, use the Euler product restricted
to r≤B^δ. In its normalized product measure the expected log d
is ∑ g(r) log r. The zero residues cost ≤(δ+o(1))L. In the
applications below the extra terms cost at most (δ+o(1))L by the
prime number theorem on r≡1 mod q, even without the character test.
For δ=1/1000 this is less than half log z. Thus at least half
the product remains by Markov, and the product is at least a
constant times L exp((q−1)∑ 1/r) by Mertens and log(1/(1−g))≥g.
This proves (1).

## Uniform gain for small conductors

Suppose |Δ|≤L^C and 8 divides Δ. Keep the polynomial bounds
on K,|E| and the small relative error above but drop the log n
ceiling. Take T=L^(1/2−ε/2), R=exp(L^(ε/2)). For all odd primes
q≤T+1, half the units reducing to 1 mod q in the common modulus
lcm(q,|Δ|) have χ_Δ=−1. Otherwise the primitive character would
factor through q, impossible because of its even conductor.
Siegel–Walfisz applies uniformly from R onward: the modulus is
bounded by a fixed power of log R depending on C,ε. Partial
summation, with error smaller than any fixed inverse power of L,
gives

    (q−1) ∑_{testers} 1/r = (1/2−ε/4) log L + O(1).

Omitting the prime divisors of 2KE costs at most O_C(qL/R).
The same progression estimate proves the expected log bound used
in (1), since ∑_{R≤r≤B^δ, r≡1 mod q} log r/r
is at most (δL+o(L))/(q−1). Summing (1) over q shows that, apart
from the O_C(1) primes dividing K, at most

    O_{C,ε}(X L^(−1−ε/4))

primes in each interval can occur with exponent <T for the given
K,E. For any fixed odd E, parity forces n square since σ(n) is odd.
Then K=1 and the discriminant of −2E is divisible by 8, as required.

## Only logarithmically many exceptional characters

For the variable-offset result set T to a sufficiently large fixed
constant, and take R=B^α with 0<α<δ fixed arbitrarily small.
All implicit constants here may depend on T,α,C. For fixed q≤T+1
let P be the primes in [R,B^δ] reducing to 1 modulo q, and let

    S=∑_{r∈P}1/r=(log(δ/α)+o(1))/(q−1).

For all but O(log B) primitive characters of conductor ≤Q=8B^(2C)
the absolute value of ∑_{r∈P}χ(r)/r is at most S/2. To see this
choose a fixed integer j with αj>4C+1. Raise the sum to the j-th
power and write the result as ∑ a_n χ(n), where a_n counts ordered
products of j such primes with weight 1/n. Then

    n≥B^(αj) on the support,    0≤a_n≤j!/n,    ∑a_n=S^j.

Partition the support into O(log B) dyadic intervals [D,2D).
The classical multiplicative large sieve for primitive characters
bounds the sum over conductors ≤Q and characters of the squared
absolute value of each block by

    O((Q²+D)∑_{block} a_n²) ≪ j! ∑_{block} a_n.

Indeed D≫Q². Cauchy over the blocks and summation give a total
2j-th moment O(log B), proving the claim since S is bounded below.
One can use the usual version weighted by modulus over its totient
since those weights are at least one.

For the primitive quadratic characters outside these exceptions
the inert tester mass is ≥S/4−o(1) since removing r|2KE costs
O_C(L/R). The principal case may be added to the exceptions.
Take the union over the finitely many q. By (1) we can thus make
the number of eligible primes of exponent <T in each dyadic
interval ≤κ X/L, apart from the bounded K primes, for any fixed
κ>0 by first fixing T then taking α sufficiently small. The
expected log bound now needs only the fixed-progression prime
number theorem. Each primitive quadratic character determines
its signed squarefree part. This explains why the exceptions are
counted as square classes.

## Forcing a shortfall in abundancy

In both arguments the full part above the cut must have index at
least τ−O(1/L²) by the equation. Its log index is bounded by
the sum of log(p/(p−1)) over its distinct primes.

For small conductors suppose log n≤Y L^(1/2−ε). The saturated
product for all primes from B through Z=Y L^(−ε/4) is

    τ−(ε/4) log L/L+o(1/L)

by the prime number theorem with classical error. Primes above
YL contribute O(L^(−3/2−ε)) in log index by the size budget.
Those above Z with exponent ≥T contribute at most
O(log n/(TZ log Z))=O(L^(−1−ε/4)). Between Z and YL the small
exponents contribute O(log L/L^(1+ε/4)) by the dyadic bound,
plus O_C(1/Z) from K. This cannot make up the shortfall, proving
the first result and its small-conductor extension.

For variable conductors suppose log n≤C Y. Take Z=Y/2. The
saturated product through Z is now τ−log(2)/L+o(1/L).
This needs at least (log(2)/2−o(1))/L in additional log index
since τ≤2. Above DY the cost is O(C/(DL)) for fixed D>1.
Above Z, exponents ≥T cost O(C/(TL)). Choose D,T large enough
in terms of C that their sum is <.1/L. The remaining fixed number
of dyadic intervals cost O_D(κ/L)+O_C(1/Z), less than .1/L by
the choice of α. Thus only the exceptional characters can occur.
The lower bound on Y ensures Z≥B in both arguments.

## A shorter proof for the prefix application

For E=−1 and the weaker conclusion log n/Y→∞ there is an
independent way to get the required small-exponent estimate.
Here K=1 and Δ=8. Fix T as in the fixed-budget shortfall argument.
For each odd prime q≤T+1 take finitely many primes r≡1 mod q
with r≡3 mod 8. They have divergent reciprocal sum as the finite
list grows, by the prime number theorem in a fixed progression.
For these testers the proportion of allowed units modulo their
product is exactly

    ∏ (1−(q−1)/(r−1))

by CRT and the local test. Make this proportion arbitrarily small
for each of the finitely many q before letting B grow. By the prime
number theorem in fixed progressions the same upper bound with an
o(1) error holds for the fraction of primes in each interval [X,2X],
uniformly for X≥B/2. A union bound and the fixed-budget shortfall
argument exclude every fixed C. Thus the deficiency-one exclusion
used below does not require the large sieve or uniform progression
estimates.

## Application to arbitrary remaining prime patterns

Take B large and A₀=2^.5577. Write H(U) for the number of integers
in [0,σ(U)] missing among sums of distinct divisors including U.
Take odd U>1 in either range, with any fixed C>0:

* All primes of U are ≥B and log U≤C A₀ B². Put Z₀=A₀ B².
* Write U=wh with w the entire part below B, h>1, w deficient,
  τ=2/I(w), Y=B^τ≥B(log B)³ and log U≤C Y. Assume the largest
  consecutive gap among proper-divisor sums of w is <2w−σ(w),
  using zero at 1. Put Z₀=Y.

Then for any fixed 0<ε<1/2 and 0<d=2U−σ(U)≤U^(1/2−ε),

    H(U)/U ≤ exp(−(1−o(1)) Z₀) + O((B+d)/U).                 (2)

In particular if C<15, then every odd weird N=U p^i q^j with
all proper divisors deficient and p,q distinct fresh primes obeys

    N≤10⁶ U^(26/3).

The latter conclusion imposes no separate condition on d. A violation
forces 0<d≤2U^(1/18) and H(U)>U^(14/15)/500 by fourdigits.md and
carryholes.md, contradicting (2) with ε=1/3. This raises the earlier
logarithmic coefficient from below 10 to below 15.

Here are details of the dependencies for (2). Use the starting prefix
argument of linearrough.md, smallpart.md and centralmesh.md with
fixed budgets. Compare through D B² or D Y for fixed D>2+C(1+A₀).
Use the band [B,F B] for a fixed F>D. The required prime comparisons
have uniform slack log D<τ log F, also when τ=2. In the sieve for
the band use sums through 2FB and take starting interval length
(F+2)B. The auxiliary bands in those proofs still have sum above
(FB)², and the replacement and insertion arguments are unchanged.
The index loss from primes above B³ is O_C(1/(B log B)), while
d/U≤B^(−1/2−ε), both o(1/log B). For the attachment of w in
smallpart.md it suffices to replace its O(B^(−3/4)) error by
O(B^(−1/2)); this remains smaller than its uniform gap slack.

If every insertion succeeds then H(U)≤O_C(B)+d. Otherwise we
obtain a prefix m of full powers containing w and the starting
radical above B, with log m≥(1−o(1))B² or (1−o(1))Y respectively.
Each remaining prime is ≫_C m/B, so Ω(U/m)=O_C(1). Also
d/(U/m)≤m^(1/2−ε)(U/m)^(−1/2−ε)=o(1), hence by saturation
2m−σ(m)=O_C(B) and H(m)=O_C(B). In the rough case the shifted
prime argument of roughglobal.md and shiftpair.md gives
log m≥(1−o(1))Z₀ using gcd(m,σ(m))|2m−σ(m).
In either case any intermediate prefix M of complete powers has
the same small part w and log M≤C Z₀. The first result of this
note with E=−1 excludes σ(M)=2M−1 uniformly. Thus the block
argument of centralmesh.md costs only a bounded factor depending
on C, giving H(U)/U≪_C (H(m)+1)/m. This proves (2).

## Scope and checks

inertprefix.py checks the progression character counts, forbidden
residues and small product-moment identities by exact arithmetic.
The analytic arguments rely on Siegel–Walfisz, the multiplicative
large sieve, and the earlier cited work for the application. There
is no effective starting B or Lean verification. These results
leave individual excess-two candidates, large conductors and the
unrestricted odd weird problem open.
