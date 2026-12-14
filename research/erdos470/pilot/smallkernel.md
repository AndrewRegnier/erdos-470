# An aggregate count at excess two through the two-power obstruction

Write f for the squarefree part of N, the product of the primes
occurring to odd exponent. Count odd N≤X with σ(N)=2N+2.
For every fixed δ≥0 the count with f≤X^δ is at most

    X^(max(δ,5/14)+o(1)).

In particular this replaces 19/48 by 5/14 in the aggregate bound of
[squaremesh](squaremesh.md), without restricting the number of primes.
Two consequences for arbitrary f are

* at most X^(5/14+o(1)) solutions with at most two odd exponents,
* at most X^(9/22+o(1)) solutions with at most three odd exponents.

The second improves 3/7. For exactly one odd exponent the separate
[prime count](primevolume.md) is sharper. All these counts permit
isolated solutions. Every solution would be odd weird since 2 cannot
be represented by distinct odd proper divisors, and taking complements
turns a representation of N into one of 2. Ordinary proof for review.

## Two ways of prescribing a divisor

Use X as a global upper bound throughout, including for short
subranges. Put θ=5/14, w=1/7. Factors are grouped into dyadic
intervals, with scales their logarithms to base X. A bounded number
of such choices and integer exponents costs X^o(1). In the inequalities
one can use actual logarithms with O(1/log X) error at dyadic edges.
Write

    N=H m²,   H=∏_{p|f} p^v_p(N),   gcd(H,m)=1.

Let h,a denote the scales of H,m. Thus 2a+h≤1. For fixed H,
H m²≡−1 modulo σ(H)/gcd(2,σ(H)). This gives X^o(1) residue classes
for m by unit square roots and CRT, since gcd(N,σ(N))=1.
The modulus is ≥H/2. There are at most O(min(X^δ,X^h)) choices
for H on this scale up to X^o(1). Indeed after fixing f there are
only X^o(1) exponent vectors since ω(f)=O(log X/log log X) by
the factorial bound and the exponent sum is O(log X), so the
binomial bound for compositions applies. The resulting exponent is

    min(δ,h)+max(0,a−h).

This suffices if a≤θ, or if h≥a, so assume a>θ and h<a.

Now call each exact prime power in m a block. For any product V of
blocks of scale z (the scale refers to the product), put u=m/V.
Since σ(u²) is odd and divides σ(N),

    HV² ≡ −1/u² modulo σ(u²).

Thus each u allows O(1+X/u⁴) integers HV², each giving one N.
The counting exponent is at most max(a−z,1−3(a−z)). This suffices
whenever

    L≤z≤L+w,     L=a−θ,    0<L≤w,

since θ−w=(1−θ)/3. We may assume no such product exists.

## Only two large powers remain

Every block has scale ≤1/4+o(1). Indeed if q^j is a block, put
A=q^(2j), M=N/A. Modulo σ(A), qA≡1, so σ(A) divides 2M+2q
by the equation. Thus A≤2X/A+2√A, giving A≪√X.

The blocks of scale ≤w have total scale below L, since otherwise
adjoining them one at a time reaches the forbidden interval.
All larger blocks must individually exceed L+w since L≤w.
Their total scale exceeds a−L=θ, so at least two are needed by
the one-block bound. Three are impossible since
3(L+w)>θ+L=a. Thus precisely two remain, say

    A=q^i,   B=r^j,   M=N/(AB),

where i,j are even, and the scales x≤y of √A,√B satisfy
x>w and x+y>θ. In particular both bases are at most X^y.
We count without prescribing M.

## Recovering the complement

Put S=σ(A), T=σ(B). As in [mixedresultant](mixedresultant.md),
the integer J=qrσ(M)−2M(q−1)(r−1) satisfies

    JST=2M(rB+qA−1)+2qr.

Consequently J>0 and

    J ≪ M(r/A+q/B) ≪ X^(1−4x−y).

The qr/(AB) term is absorbed since q≤A and M≥1.
Guessing q costs at most X^x. For fixed q,i,j,J the count
is X^o(1). Indeed r^(j+1)+qA−1 divides
2qr(r−1)+JSqA by multiplying the identity by r−1.
The two polynomials are coprime over the rationals. A real root
of the first must be negative, where the second is positive.
Nonreal common roots would give a conjugate pair α,β with sum 1,
rational product >1 and α/β a root of unity. Then
α/β+β/α=1/(αβ)−2 is a rational algebraic integer strictly
between −2 and −1, impossible. For j≤√log log X the resultant
has log magnitude O((j+1)log X) by its determinant, so it has
X^o(1) divisors. Each possible positive value of the first
polynomial fixes r. For larger j enumerate the X^o(1) bases
directly. The identity recovers M in either case.

Thus the count costs exponent at most

    x+1−4x−y = 1−(x+y)−2x ≤ 1−θ−2w = θ.

This proves the aggregate result. The two large powers need not
be squares and their bases need not be ordered.

## Counting by the number of odd exponents

For at most two odd exponents use δ=θ. Above this cutoff, if
f=pq the two-prime estimate in [squaremesh](squaremesh.md) costs
at most X^(1/2+o(1))/√f on each dyadic scale of f. With f prime
the same bound follows by prescribing the complementary square and
solving the polynomial for p at each exponent. Thus the exponent
above the cutoff is at most (1−θ)/2<θ.

For three odd exponents use δ=9/22. For larger f take its largest
two primes p<q. The first prefix estimate and pair deletion in
[crossmesh](crossmesh.md), section “Four odd exponents”, give
on each scale the bound

    X^(1/2+o(1)) √f / (pq p^(1/6)).

Indeed removing the two powers leaves a prefix containing every
prime power below p with squarefree part f/(pq). If both removed
exponents are one the pair is recovered by the factorization there.
If either exponent is at least three the extra square in that power
pays for enumerating its base before solving for the other prime.
For three factors, writing i≤j≤k for their log scales, we have
j+k+j/6≥13(i+j+k)/18 since 5k+8j≥13i. Hence the bound is
X^(1/2+o(1)) f^(−2/9), giving exponent 9/22 as claimed.

## Controls

smallkernel.py enumerates block partitions on a finite grid,
checks the mixed-power identities using actual signed excesses,
and tests the ordered-triple inequality. See smallkernel.log.
These tests do not verify the analytic estimates, their dependencies
or the existence of any solution. No Lean verification.
