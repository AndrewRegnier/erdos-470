# Run 221 — Independent rank audit and an explicit exponent

**Verdict.** The [Run 220 headline theorem](run220.md) passes
written review. In fact for all odd squarefree weird N, writing
P for the least prime and n for the number of distinct primes,

    n ≫ P^(161/80)      as P tends to infinity.

Thus one admissible c is 1/80. This is a lower bound on the possible
exponent, with no optimality claim or effective starting threshold.
The proof uses the published Bringmann–Wellnitz interval theorem,
the prime number theorem, Mertens, Bombieri–Vinogradov and
Brun–Titchmarsh. I checked the deductions below, including the
sieve calculation. This is written mathematics. [Rational
checks](audit221.py) certify the final numerical inequalities only.

## Audit of the structural reduction

A minimal abundant divisor is weird, since scaling a representation
by a positive integer gives one for the multiple. It is primitive
because a perfect proper divisor likewise scales. Its least prime
can only increase, and its rank can only decrease. For this primitive
squarefree input assume n≤P³. Larger rank already suffices.

In the notation of [Run 215](descent215.md), deleting Q leaves index
strictly above 2(1−1/Q) and below 2. At each nonterminal descent
the new greatest prime q′ is at most √q. The no-rich-block error
is O(√(log H/H)) by dyadic summation, and the cheap-cut error
is at most 3/u by discarded reciprocal divisors. The rich block
makes u<6X/h when it has h primes. Both errors are therefore
O(√(log q′/q′)) at a nonempty step. Reading backwards squares
the lower bound on successive primes, so the sum is
O(√(log P/P)). A final empty step would have error at most this
same order and contradict the initial index. This proves stopping.

At the selected block, h≥K√(X log X) for a sufficiently large
absolute K. Reserving one prime leaves h−1 distinct primes of
maximum ≤2X. In [Bringmann–Wellnitz, Theorem
4.2](https://arxiv.org/html/2010.09096#S4.Thmtheorem2) the density
cost is O(X log h), and the threshold for an almost divisor is
O(X/h)=o(h) by the parameter formulas in [the earlier
audit](audit214.md). Every integer >1 divides at most one of the
primes. The radius O(X²/h) is negligible relative to their sum
of order hX. The scaled copy at the reserved prime b is disjoint
and the original width exceeds b. Overlapping translates give

    B ≪ X³/h ≪ h⁵ ≤ n⁵.

These digits are proper since h grows. The initial width ≫ hX²
exceeds 4X² and 2B. The continuation argument in Run 215 pays
each later digit z by earlier mass ≥3z when v/z<X. Otherwise
at least h/2 block primes are present in z or absent. For absent
primes the exchanged divisor d lies in [4X²,4X²q), so
j=⌊log d/log(2X)⌋ is at least two. Each replacement product is
strictly smaller than d and greater than d/(2^(j+1)X).
For present primes the inserted divisor t is in [X,Xq) and
j=⌊log t/log X⌋+1 makes every removed product larger than t,
with ratio t/product ≥1/(2^j X). Unique factorization gives
distinct images in each family. Since log q≤X^(1/6), we have
j≤r/8 for r≥h/2. The mass ratio bound
(r/(2j))^j/(2X) is minimized at j=2 in this range and tends to
infinity. This covers the continuation, including earlier digits
already used at the start, which count only once. B is a subpower
of the prefix since that prefix is ≥X^h.

If E=σ(N)−2N<B, use v=N. Otherwise apply the propagation rule.
For squarefree inputs its elementary justification is that a
covered proper block with radius B and total R has consecutive
subset-sum spacing ≤B, including the two ends. A new prime t
with tB≤R−2B+1 therefore lets all translates by the scaled
proper sums overlap or touch. The remaining old top v fits as
tR≥v, for R/v→1. The radius is unchanged. Successful completion
would represent E since the final proper sum is N+E and N≥B.
Hence there is a first failure at v with t≫v/B. The omitted
tail has reciprocal prime sum at most n/t, so abundance and
the product inequality ∏(1−1/tᵢ)≥1−∑1/tᵢ give
0<2v−σ(v)<2vn/t≪nB. In either branch

    log I(v) ≥ log 2 − o(1),    log gcd(v,σ(v)) = O(log P).

Indeed the gcd divides the positive excess or deficiency and
n≤P³. The same reasoning on primitive inputs with prime powers
uses the full-power propagation in Run 215, with all powers of
each included prime retained.

## Audit of the original shifted-prime input

[Run 215](cubes215.md) uses the logarithmic weight of factors of
q+1 for primes q in (x/2,x]. Higher prime powers cost o(x) by
Brun–Titchmarsh below √x and the convergent prime-power tail above.
Bombieri–Vinogradov to x^0.45 gives (0.225+o(1))x, and
Brun–Titchmarsh on the interval costs at most
(0.10/0.45+o(1))x for x^0.45<p≤x^0.55. This leaves more
than 0.05x for larger factors before removing those above
x^(1−δ). The bound below justifies this removal uniformly for
small fixed δ. The dyads there have O(log P) terms and the
incoming mass per receiver per dyad is O(1/(p log P)).
The strict gap between the remaining positive edge mass and
zero suffices for the original nonnumerical claim.

## Quantitative replacement for the shifted-prime estimate

Fix a=43/25, b=161/80, δ=9/1000. For primes P^a<q≤P^b
draw an edge to a prime p dividing q+1 whenever

    max(P,√q) ≤ p ≤ q^(1−δ).

Use weight (log p)/(q log q). Both endpoints lie in [P,P^b].
Write U for the reciprocal mass of primes in this interval absent
from v. We bound the total edge weight below by κ−o(1), and the
incoming weight at any p above by (C+o(1))/p uniformly.

### Removing very large prime factors

For 0<δ<1/4 fixed, the number of primes q≤x with a prime
p|q+1, p>q^(1−δ), is at most

    (8δ/(1−δ)² + o(1)) x/log x.                               (1)

Here are details of the constant. Put q=kp−1 with k even, apart
from bounded exceptions. Then k≤2x^δ and p≤Y=(x+1)/k.
Sieve integers m≤Y against prime divisors of m(km−1). The number
of forbidden residues at ℓ is ρ(ℓ)=1 if ℓ|k and 2 otherwise.
Take z=Y^θ, fixed θ<1/2 positive. The Selberg upper bound gives

    Y/G_k(z) + O(z² log⁵(2z)+z),
    G_k(z)=∑_{d≤z squarefree} ∏_{ℓ|d} ρ(ℓ)/(ℓ−ρ(ℓ)).

For verification, put f(d)=ρ(d)/d and g(d)=∏ρ(ℓ)/(ℓ−ρ(ℓ))
on squarefree d. Choose weights by upper Möbius inversion from
∑_{r|d,d≤z} λ_d f(d)=μ(r)g(r)/G_k(z), the sum running over
squarefree multiples d of fixed r. Then λ_1=1 and |λ_d|≤1,
since G_k includes all products of a divisor of d and an integer
≤z/d coprime to d. Expanding the squared divisor sum gives the
main quadratic form ∑_r (∑_{r|d} λ_d f(d))²/g(r)=1/G_k(z).
The count error summed over least common multiples is at most
∑_{d≤z²} μ²(d)3^ω(d)ρ(d)≪z² log⁵(2z) by the sixfold divisor
function. Possible primes ≤z in either form cost O(z).

Let C₂=∏_{ℓ>2}(1−1/(ℓ−1)²). For k=2 the Dirichlet series of
the summand is ζ(1+s)² times a series absolutely convergent at
zero, with value of this latter factor 1/(2C₂) there. Indeed
the local factor at 2 is (1+1)(1−1/2)²=1/2 and each odd
factor at zero is (ℓ−1)²/(ℓ(ℓ−2)). The nonconstant coefficient
absolute sums are O(1/ℓ²) for odd primes. Convolution with
∑_{j≤y} τ(j)/j ∼ (log y)²/2 and dominated convergence now give

    G_2(z) ∼ log² z/(4C₂).

Changing one odd prime ℓ to divide k reduces the truncated sum by
a factor no worse than (ℓ−2)/(ℓ−1). Indeed the sums excluding
ℓ with cutoffs z and z/ℓ are A≥B≥0, and the ratio is
(A+B/(ℓ−1))/(A+2B/(ℓ−2)). Apply this one prime at a time.
Consequently the count for k is at most

    (4C₂/θ²+o(1)) Y/log²Y · ∏_{ℓ|k, ℓ>2} (ℓ−1)/(ℓ−2),

uniformly since Y≫x^(1−δ). Expanding the product into positive
divisor sums gives

    ∑_{k≤K even} (1/k) ∏_{ℓ|k, ℓ>2} (ℓ−1)/(ℓ−2)
       ≤ (1+log K)/(2C₂),

using ∏_{ℓ>2}(1+1/(ℓ(ℓ−2)))=1/C₂. Summing and taking the
limsup first, then letting θ increase to 1/2, proves (1).
Partial summation on [P^a,P^b] bounds the discarded edge weight
by (8δ/(1−δ)²) log(b/a)+o(1).

### Total weight

Before exclusions, ∑ log(q+1)/(q log q)=log(b/a)+o(1).
Prime powers of order ≥2 cost o(1) by the preceding dyadic proof
and partial summation. Factors p≤√q cost at most
(1/2+o(1))log(b/a). More generally for any fixed 1/2≤β<1,
the cumulative sum up to x of log p over q prime, p|q+1 and
p≤q^β is at most

    (1/2 + 2 log((1/2)/(1−β)) + o(1)) x.

To see this enlarge to p≤x^β. Bombieri–Vinogradov up to
x^(1/2−ε) costs (1/2−ε+o(1))x. Above this use Brun–Titchmarsh
2x/((p−1)log(x/p)) and partial summation of
∑_{p≤y} log p/(p−1)=log y+O(1), then let ε decrease to zero.
For a subinterval P^u<q≤P^w, partial summation against
1/(q log q) multiplies the coefficient by log(w/u), up to o(1).
The upper endpoint term is O(1/log P), and the lower endpoint
term can be discarded. On [a,2] use a fixed partition and
β=1/u on each subinterval since P≤q^(1/u). On [2,b] use β=1/2.
Refining the partition after the limit gives the edge lower bound

    κ=(1/2−8δ/(1−δ)²) log(b/a) − M,
    M=2∫_a^2 log(u/(2u−2)) du/u.

### Incoming weight and conclusion

For fixed p put s=log p/log P and y=max(a,s/(1−δ)).
Only q in [P^y,P^b] contribute. If y≤b, apply Brun–Titchmarsh
to the progression −1 modulo p and sum by parts against
(log p)/(q log q). Since log(q/p)≥δ log q throughout, this is
uniformly at most

    (2/p) ∫_y^b s du/(u(u−s)) + o(1/p)
      = (2/p) log((1−s/b)/(1−s/y)) + o(1/p).

The maximum occurs at s=a(1−δ), since the ratio increases for
y=a and decreases once 1−s/y=δ. Hence C=2log((1−a(1−δ)/b)/δ).
The outgoing weight at q is ≤(1+o(1))/q by factorization.
For squarefree v, an edge with both endpoints present forces
p|gcd(v,σ(v)). Such receivers have total reciprocal mass o(1)
by the logarithmic gcd bound. Therefore κ≤(1+C)U+o(1).

For the numerical check, substitute y=2/u−1, z=7/43 to get
M=2∫_0^z (−log(1−y))/(1+y) dy. Bound −log(1−y) above by
y+y²/2+y³/3+y⁴/(4(1−z)) and 1/(1+y) by ∑_{j=0}^6(−y)^j
on the first three terms, by 1 on the remainder. The [exact
fraction calculation](audit221.py) uses the positive atanh series
for logarithms with a geometric bound on its remainder, giving

    M < 0.025336,   κ > 0.04164,   C < 5.667,
    κ/(1+C) − log(b/2) > 0.00001.

Finally log I(v)≤log b−U+∑_{p|v, p>P^b}1/p+o(1) by Mertens.
As log I(v)≥log 2−o(1), the tail carries positive absolute
reciprocal mass and has ≫P^b members. This proves the stated
rank result. The same numerical argument for arbitrary exponents
requires charging outgoing weight at even positive exponents.
It does not establish the squarefree conclusion for those inputs.

[Check output](audit221.log) records decimal approximations after
the rational assertions. The explicit exponent pertains to the
Run 220 headline claim. It is not an optimization over all
weights or all available prime-distribution estimates.
