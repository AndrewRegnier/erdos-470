# A simultaneous rotation bound for odd weird numbers

Let e=σ(n)−2n>0, t=oddpart(σ(n)), L=ceil(log₂(2et)). For every
odd weird n,

    log₂ n = O(L² / log(2L)).

If at most s distinct primes divide t, then with δ=1/(100(s+1)),

    log₂ n = O_s(L^(2−δ)).

Even when the number of distinct odd primes grows as O(log L),
one has log₂ n = O(L²/(log L log log L)) for large L.

In particular these apply to odd solutions of σ(n)=2(n+1), since
2 cannot be a sum of distinct odd divisors. At fixed excess the first
estimate forces log t ≫ √(log n log log n) for sufficiently large n.
These are asymptotic restrictions, without a claim of effective numerical
improvement at current search sizes. This is an ordinary proof.

## A finite interpolation test

Suppose n+d=t 2^B with positive d,t and integer B≥1. For a fixed
odd c≥1 consider distinct positive lengths a_i for which p_i=c 2^a_i−1
are distinct primes dividing n. Set q_i=floor(B/a_i), j_i=B−a_i q_i.
Take 2k such lengths, k≥1, writing A=max a_i, H=A−min a_i,
J=max j_i and Q=min q_i. Define

    X=c 2^A,    x_i=2^(A−a_i),    y_i=2^(J−j_i) c^(q_i−Q),
    T=t 2^J,    D=d c^Q.

Then X≡x_i and T≡D y_i modulo p_i, by multiplying n+d=t 2^B
by c^q_i and using c 2^a_i≡1. No division modulo p_i is needed.

Assume all j_i are separated pairwise by more than 2k² H.
Set M=max_i max(1,y_i) 2^((k−1)H). Necessarily

    min_i ∏_{r≠i} p_r ≤ (2k)! M^(2k−1) X^(k−1) max(D,T).       (1)

Indeed form a matrix F with rows
(1,x_i,...,x_i^(k−1), y_i,y_i x_i,...,y_i x_i^(k−1)).
It has nonzero determinant. Each permutation term has 2-adic valuation
equal to the sum of J−j_i on the k rows using the second block plus
a sum between 0 and 2k(k−1)H. The unique cheapest choice of k rows
takes the largest j_i. Within each block the minimum then pairs
strictly increasing A−a_i with strictly decreasing column degrees,
uniquely by swapping inversions. Thus exactly one term has least valuation.

Multiply the row (D,DX,...,DX^(k−1),T,TX,...,TX^(k−1)) by adj(F).
The resulting row is nonzero, and modulo p_r it equals D det(F)
times the r-th coordinate vector. So each nonzero entry i is divisible
by the entire product on the left for that i. Expanding the cofactors
gives (1).

## How frequently can one c occur?

Write logs below in base two. We work for fixed 0<δ≤1/100, large L,
log t, log d ≤ L, and

    L^(2−δ) ≤ B ≤ 60 L².

Uniformly in odd c with w=log c ≤ L^(2δ), there are
O(L^(.7+16δ) + L^(.6+21δ)) such prime lengths in the range

    L^(1−δ) ≤ a ≤ L^(1+2δ).                                  (2)

Take k=ceil(L^(5δ)), h₀=floor(L^.3). Partition the range into
blocks of h₀ consecutive integers and partition j into bins of width
L^(1−7δ). In a single block and bin there cannot be 2k lengths
separated in j by more than 2k² h₀. Indeed q_i vary by at most
1+60 h₀ L^(2δ), by differencing B/a. Thus

    log M ≤ L^(1−7δ) + (1+60 h₀ L^(2δ)) L^(2δ) + k h₀
          = o(L^(1−δ)),
    log max(D,T) = O(L^(1+3δ)) = o(k L^(1−δ)).

Each log p_i ≥ log X−h₀−1. Subtracting (k−1) log X from
the logarithm of the left side of (1) leaves at least
k log X−(2k−1)(h₀+1), whereas the remaining right side has
logarithm o(k L^(1−δ)), impossible.

Remove every a in (2) involved in a pair at distance h≤h₀ with
|j(a+h)−j(a)|≤2k² h₀, both lengths in (2). The remaining count
is O(L^(.7+2δ) L^(9δ) k) by the block and bin argument.
To count removed lengths, observe that

    f_h(a)=Bh/(a(a+h)) = B/a−B/(a+h)

is within O(L^(−.7+11δ)) of an integer, by subtracting j(a)/a
and j(a+h)/(a+h) and using j(a+h)<a+h. Its range is contained
in [0,60h L^(2δ)], and its absolute derivative is at least
h L^(−1−7δ) by the bounds on B and a+h. Thus for fixed h each
possible integer accounts for O(1+L^(.3+18δ)/h) lengths, by
monotonicity. Summing over integers and h gives O(L^(.6+20δ)),
which suffices even with the looser exponent stated above.
This bound on close pairs does not require primality.

## Assembly

Use the [earlier rotation proof](../oddpart_size.md). Odd e or
4 dividing e already gives n≤t. Otherwise e=2d, n+d=t 2^B,
and B≤60 L² for large L by the earlier bound and n+d≤n+2^L.
We may assume B≥L^(2−δ), since smaller B gives both desired
bounds for the respective choices of δ.

The higher powers contribute O(L) to B. For linear primes write
p=c 2^a−1. Their w=log c sum to at most L. Apart from at most one
non-Mersenne exception the earlier proof gives a≤L+√(Bw) for c>1.
When t≠d the Mersenne lengths are ≤L. When t=d set aside all
Mersenne lengths, totaling at most B/2+2L+2 by the earlier divisor
budget. In this latter case no non-Mersenne exception is possible.
In the former case the one non-Mersenne exception costs at most B/2.
Hence at most B/2+O(L) is set aside altogether.

For any threshold W>0 the remaining lengths with w>W sum to at most

    L²/W + √B L/√W,

by Cauchy–Schwarz. For w≤W≤L^(2δ) every remaining length
is ≤L+√(60)L^(1+δ)≤L^(1+2δ) for large L. Those below (2)
sum to O(L^(2−δ)), since there are at most L/log₂ 3 non-Mersenne
lengths and at most L distinct Mersenne lengths.

For the general bound choose δ=1/200 and W=(log₂ L)/10. There
are at most L^.1 choices of c. Multiplying the count in (2) by
L^.1 L^(1+2δ) gives O(L^1.89). For bounded support choose
δ=1/(100(s+1)) and W=L^(2δ). Every c divides t so there are at
most (1+W)^s=O_s(L^.02) choices by counting exponent vectors.
Their total length within (2) is O_s(L^1.90). In both cases absorb
√B L/√W ≤ B/4+L²/W and the set-aside B/2. This gives the stated
bounds since log₂ n≤B+L.

The interpolation test uses only divisibility. The assembly also
uses the divisor-sum identities and weirdness in the earlier exception
budget. Neither bound rules out all candidates or constructs a witness.

## A growing number of divisor-sum primes

For δ=1/200 the same assembly works for **any** threshold
1≤W≤L^.005 such that at most L^.1 divisors of t are ≤2^W.
It gives log₂ n = O(L²/W), since the short lengths and the case
B<L^(2−δ) both cost O(L^1.995). Thus a potential improvement
depends only on the small divisors of t, not on its full divisor count.

Suppose s=ω(t)≤C log₂ L with fixed C>0. Put z=log₂ L and
W=ε z log₂ z. Among the primes of t smaller than √z the number
of exponent choices is at most (1+W)^√z = 2^o(z). Among the others
the total multiplicity in a divisor ≤2^W is at most r=floor(2ε z).
The number of nonnegative exponent vectors with that total or less
is at most binomial(s+r,r), by adding a slack variable. Its base-two
logarithm is at most

    2ε z log₂(exp(1) (1+C/(2ε))),

by the standard binomial bound and monotonicity of
x log(exp(1)(1+s/x)) for x>0. Choose ε>0 small enough in terms
of C that the coefficient is below .09. Then the number of small
divisors is at most L^.1 for large L, proving the extra log log saving.

Consequently along any sequence with log₂ n ≥ η L²/log₂ L
for fixed η>0 and L tending to infinity, ω(t)/log L must tend
to infinity. This conclusion concerns only such a sequence.

## Controls

[Replay](interpolation.py) with python-flint and assertions enabled
gave [these results](interpolation.log). The 36 constructed matrices
have sizes 2 through 8, including 24 with varying quotients. The test
uses pairwise coprime moduli, which suffice for (1), and chooses t
by modular inversion with d=1. Their product divides t 2^B−1.
It checks all permutation valuations, computes each adjugate entry
by cofactors, and verifies divisibility and size. Another 24,080
pairs test the fractional difference bound and derivative inequality.
These are synthetic controls, not weird numbers or Lean verification.
