# Run 223 — Higher cyclotomic receivers and sparse exceptions

Let P tend to infinity. Take an odd weird square with every positive
exponent at most a **fixed** A. Pass to a minimal abundant product of
full prime powers as in [Run 222](review222.md), and denote this product
by N, its least prime by P, its rank by n, its excess by E and its largest
prime by Q. Every proper full-power subproduct is deficient. In particular

    E/N < 2/(Q−1).

This follows by saturating the factor at Q. Single-copy deletion is
unnecessary. Assume n≤P^(2+c) where c>0 is sufficiently small in terms
of A and c≤0.01. [Run 222](review222.md) supplies a covered prefix of
radius B≤P^1.05. Use V=N if E<B, and otherwise take V=m at the first
failed insertion with next prime p and k remaining primes. Then

    F=σ(V)−2V is odd,  0<|F|≪P^3.06,  I(V)≥2−o(1).

In the failure case B=m^o(1), p≫m/B and D=−F≪kB. In particular m
exceeds every fixed power of P. The character χ attached to −2F is
primitive quadratic of conductor ≤8|F|≤P^3.07. Its conductor is even,
so no character of odd conductor cancels it.

## Results and limits

* For **any** fixed cap A, the possible χ belong to a set of at most
  O_A((log P)^(26s+1)) characters, where s is the number of distinct
  odd prime labels defined below. This bounds square classes of F,
  not integers F. The lists depend only on P and the labels.
* In the failure case for **any** fixed cap A, necessarily
  E/N≪BD/m². The alternative outside this relative fringe is excluded.
* If each exponent e has a prime label ℓ dividing e+1 with the union
  of labels satisfying ∑(ℓ−1)≤6, the case E<B is excluded. At failure
  D≫P^1.09 and k≫P^0.04. This covers arbitrary mixtures of 2 and 4,
  or exponent 6 alone. More generally these conclusions hold for
  |F| of conductor below the degree threshold specified below.

None proves a superquadratic rank bound for all bounded-exponent
squares. In particular the exceptional character list may be nonempty.
The original input may have extra prime factors. The witness V and
all excess and failure statements here refer to the selected subproduct.

## Joint forbidden receivers

For each possible exponent e choose one odd prime ℓ dividing e+1.
Let J be the union of labels and s=|J|. For each ℓ choose a set H_ℓ
of primes r<P, r≡1 modulo ℓ, χ(r)≠1, of reciprocal mass between
positive fixed constants. Suppose the sets are disjoint and
r≤P^z_ℓ, with ∑z_ℓ<1. The constants and exponents are fixed.
Then the near-minimal rank assumption fails for small enough c.

Indeed r cannot divide σ(V) since otherwise −2F≡(2√V)² modulo r is
a nonzero square. Each r rules out the ℓ−1 reduced order-ℓ classes
of q at exponent e with label ℓ, since Φ_ℓ(q) divides σ(q^e).
Count tuples of one receiver per label imposing all those conditions
at a prime q in a dyad (x/2,x] within [P^b,P²], with
2∑z_ℓ<b<2. The tuple determines a unique squarefree modulus, and
disjointness recovers the tuple. Bombieri–Vinogradov supplies
first moment ≫x/log x, since there are ∏(ℓ−1) classes per tuple and
the sum of reciprocal totients of the moduli is bounded below.
Pairs of tuples have combined modulus ≤P^(2∑z_ℓ) and boundedly many
classes. Brun–Titchmarsh gives second moment O(x/log x) by splitting
according to equal coordinates and using bounded reciprocal masses.
Thus ≫x/log x prime sources in each dyad are excluded at **all**
possible exponents. Summing the disjoint full dyads gives omitted
reciprocal mass ≥μ>0. By Mertens, for c sufficiently small the
mass through P^(2+2c) is ≤log(2+2c)−μ+o(1)<log 2, and the mass above
is O(P^(−c)). This contradicts the index of V.

## A polylogarithmic list for all fixed caps

Set η=1/(4s). For each ℓ consider the primes r≡1 modulo ℓ in
[P^η,P^(2η)]. Their reciprocal mass tends to (log 2)/(ℓ−1).
If each label has bad mass (χ(r)≠1) at least one tenth of that limit,
one can choose disjoint sets of fixed positive mass by greedily taking
a sufficiently small equal share for each label. Individual atoms
are o(1). This contradicts the preceding argument. Thus some ℓ
has bad mass smaller than one tenth of its available limiting mass.
Partition into full dyads (Y,2Y] from P^η, discarding the leftover
top piece of mass o(1). On at least one dyad the bad fraction
by reciprocal weight is below 1/8. By the factor-two variation in
weights the bad fraction by count is below 1/4. If R denotes this
dyad's primes in the progression and M=|R|, then

    |∑_{r∈R}χ(r)| ≥ M/2,     M ≫_A Y/log Y.

Put K=26s and expand the Kth power of this character sum, with
coefficients a_j counting ordered K-tuples of product j. We have
∑a_j²≤K! M^K by unique factorization. The ordinary multiplicative
large sieve for primitive Dirichlet characters of conductor ≤P^3.07
bounds the sum of the 2Kth moments by

    O(((2Y)^K + P^6.14) K! M^K).

Here Y^K≥P^6.5. Consequently at most O_A((log P)^K) characters
can qualify on this dyad. Union over O_A(log P) dyads and labels
proves the list bound. The same estimate works with a lower prime
threshold P rather than requiring equality with the least prime.

## General conductor budget via classical Burgess

Let d_ℓ=ℓ−1 and suppose cond(χ)≤P^α for a fixed α>0 such that

    α ∑_{ℓ∈J} d_ℓ < 4√e,

where e in √e is Euler's number. Choose positive z_ℓ with sum <1
and αd_ℓ/4 < x_ℓ < √e z_ℓ for suitable x_ℓ. We show the receiver
sets needed above exist. For a single label drop subscripts,
write d=ℓ−1, X=P^x, Z=P^z and use x>z, possible by increasing x.
Let M₀ be the product of primes up to a sufficiently large **fixed**
constant containing every label. On integers coprime to M₀ use
the Dirichlet convolution a of all d characters modulo ℓ. For a prime
r outside M₀ of order f modulo ℓ its local series is

    ∑_{j≥0} a(r^j)t^j = (1−t^f)^(−d/f).

Thus a is nonnegative and a(r^f n)≤d a(n). On this restricted domain

    ∑_{n≤Y}a(n) = C Y + o(Y),    ∑_{n≤X}a(n)χ(n) = o(X),

with C>0 fixed, uniformly in χ in the second sum. Here are details.
In the first convolution separate the box with all d variables ≤Y^(1/d).
Its total is O(Y^(1/d)) by periodicity of the nonprincipal factors.
Outside it, partition according to the first variable above that cutoff.
If nonprincipal, its interval sum is O(1), costing at most
O(Y^(1−1/d)(log Y)^d) after summing the others. Place the principal
variable last. When it is first above the cutoff all others are in
the box, and its count is φ(M₀)/M₀ times the interval length plus O(1).
The lower endpoint costs O(Y^(1/d)), and the upper gives the product
of the restricted nonprincipal L-values at 1 times φ(M₀)/M₀ and Y.
The constant is positive by Dirichlet nonvanishing, conjugate pairing
and positivity for the real character.

For the twist all d factors are nonprincipal, with primitive conductor
≤ℓP^α and squarefree odd part up to bounded factors. The Burgess
estimate of [Run 222](tiny222.md) applies after splitting off fixed
factors and enforcing coprimality to M₀. For a sufficiently large
fixed Burgess parameter h, α(h+1)/(4h)<x/d. All prefix sums of
length ≥X^(1/d) therefore save a fixed power of P relative to length.
In the box multiply the bounds. In the other regions the inner sum
costs ≪P^(−ε) X divided by the product of the other variables.
Summing reciprocal products costs at most O((log X)^d).

The total a(n)(1−χ(n)) is now ∼CX. Remove n with a prime of order f>1.
It must occur at least f times for a(n)>0. The cost divided by CX is
at most 2d∑_{r∤M₀}1/r²+o(1), by a(r^f n)≤d a(n), the linear bound
on the untwisted sum and dominated convergence for fixed M₀. Remove
also n with a split prime r>Z. The normalized cost is at most

    2d∑_{Z<r≤X, r≡1 mod ℓ} 1/r + o(1) = 2 log(x/z)+o(1).

For uniformity truncate at X/log²X as in [the review](review222.md).
The loss is strictly below one after choosing M₀ sufficiently large.
The remaining positive proportion must involve some r≤Z with
r≡1 modulo ℓ and χ(r)≠1. Each such r costs at most
(2d+o(1)) CX/r uniformly since X/Z grows. Thus the bad reciprocal
mass is bounded below independently of M₀ once it is large enough.
Increase its fixed cutoff so individual atoms are below a prescribed
small share of this bound, then greedily take disjoint shares across
labels. This proves the budget assertion.

At ∑d_ℓ≤6 take α=1.09 since 6·1.09<4√e. If E<B, the conductor is
at most 8P^1.05, impossible. If D≤P^1.09/8 the same contradiction
holds. Hence D>P^1.09/8 and D≪kB forces k≫P^0.04.
For a single label the thresholds for α are 4√e/(ℓ−1), about
3.297 for ℓ=3, 1.649 for ℓ=5 and 1.099 for ℓ=7.
The degree cost arises already in the hyperbola step. Treating the
lifted character on the cyclotomic field as having conductor equal
to its rational conductor would lose the field degree in the norm.

## Escape outside the relative fringe

In the failure case suppose λ=(E/N)m²/(BD) tends to infinity.
Write T=N/m, Z=σ(T)−T, H=R(m)−2B∼m. The identity in
[Run 217](run217.md) gives BZ=o(E). If the [central test](run216.md)
succeeds, its interval [BZ,(R(m)−B)Z] is present even when k=1.
For k≥2 insert the separate top mT/Q using HZ≥2H T/Q≥mT/Q.
The upper endpoint is ≥(3−o(1))N/Q>E by full-power deletion.
For k=1 write T=p^a with a≥2. If p≤H, the central test succeeds
at every repetition. Insert the unused digit T since HZ≥Hp^(a−1)≥T.
The diameter now exceeds mT/p since H+p>m by p≫m/B≫D+2B.
Thus the separate top mT/p fits as well. The resulting upper endpoint
exceeds E since

    E=σ(m)Z−D p^a,
    (m+B)Z−m p^(a−1) ≤ (B+(m+B)/(p−1))p^(a−1) < D p^a.

The strict inequality follows from p≫m/B and B=m^o(1), D≥1.
All inserted digits are distinct, with T at scale T and mT/p using
the previously omitted top. Hence for k=1 necessarily p>H as well,
giving D<2m/p=O(1).

For k≥2 the first central failure after a nonempty product forces
Q>Hp, contradicting λ→∞ via E/N<2/(Q−1) and p≫m/B. Thus p>H.
For bounded k this already gives D=O(k). For unbounded k we may
assume D≥2, since D=1 is harmless. The pooled proof in Run 217
applies unchanged except for replacing E/N<2/Q by E/N<2/(Q−1).
Indeed Q=o(m²/B), HA>1 for A the tail reciprocal sum by the same
λ margin, and at the last top the upper endpoint is at least

    ((R(m)+H)Z + mT/Q)/2 ≥ (5/2−o(1))N/Q > E.

Thus the bin argument gives D≪1+log k. Consequently in every
such escape, cond(χ)≤8D≪log P, contradicting the budget
for any fixed label set. No fixed-rank residue refinement is needed.
