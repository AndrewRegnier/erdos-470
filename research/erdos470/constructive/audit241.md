# Run 241 — Independent audit of Run 240

**Pass with a wording correction.** All three bounds in
[Run 240](run240.md) follow. In the moving-F proof replace
“one needs the signed sum above Z₀ to be O_l(1)” by “one needs
an upper bound by a constant depending only on l.” The argument
gives exactly that one-sided estimate. A two-sided bound would
require additional justification. I read the statements and proof
structure of [Receiver240](Receiver240.lean) and ran no builds
or computations.

## Local conditions and arithmetic scope

Every local divisor sum is odd. Thus F is odd and the signed
squarefree part of −2F is 2 times an odd integer. Its fundamental
discriminant is four times that squarefree part, so the conductor
has exact 2-part 8 and is at most 8|F|. At an odd prime v of σ(w),
the congruence (2z)²≡−2F makes χ(v)=1 unless v divides F. In
that case v divides w and v≥P. For |F|≤P this forces |F|=v=P,
so v occurs to exponent one in F and χ(v)=0. For fixed F it
suffices to work with P>|F|. Even for small P the total mass
is bounded in terms of F by log(2+|F|).

For an odd prime l dividing 2a+1, geometric blocks and
multiplicativity put Φ_l(p) in σ(w) as a divisor. At v≡1 mod l
the l−1 nonidentity l-th roots give distinct nonzero forbidden
classes when v is selected. Here v≥2l+1. Adding zero is safe
since p≥X>Z. An odd ramified v<P cannot divide σ(w), so those
extra selections are valid too.

At F=−1 the character is (2/·). The Lean descent has a separate
base case v=1. For v>1 the absolute least residue x satisfies
2x²=vt+1 with t positive and smaller than v. Thus t divides
2x²−1, and multiplying 2x²−1≡±1 mod 8 by the inverse of t gives
the asserted residues for v. The block lemma permits composite
lengths. The theorem on exponent two assumes p>3. Indeed for p=3
the block is 13, already excluded modulo 8. For p>3 the block
forces p≡5 or 7 mod 8 and p≡2 mod 3, giving 5 or 23 mod 24.
The file makes no analytic assertion.

## Sieve weights

Use only squarefree products from the cutoff primes, including
1. The untruncated total is ∏(1+g(v))=V. The mass fraction
containing v is g(v)/(1+g(v))=h(v), so the expectation of log d
is precisely the sum in the Markov test. This proves J≥V/2.
For fixed l, Chebyshev's bound and partial summation give the
test with δ depending only on l.

Write y_r=∑_{r|d} λ_d h(d). Substitution of the proposed weights
leaves the inner sum ∑_{r|d|m} μ(m/d), equal to the indicator
of m=r. Thus y_r=μ(r)g(r)/J. At d=1 the defining numerator is J,
and at every d its absolute value is at most J, giving |λ_d|≤d.
The squared sum is one on survivors and nonnegative elsewhere.
CRT counts ρ([d,e]) classes with an error at most one per class.
The main coefficient is

    ∑_{d,e} λ_d λ_e h([d,e]) = ∑_r y_r²/g(r) = 1/J,

since 1+1/g(v)=1/h(v). The absolute error is at most
(∑_{d≤H} d²)²=O(H⁶), as claimed.

## Fixed parameters

Among units congruent to 1 mod l, varying just the component
modulo 8 gives both character signs equally often, including
when l divides f. The unit subgroup has index l−1. Mertens in
fixed progressions therefore adds half a log log Z to the zero
classes' log log Z. The quadratic remainder is bounded since
h(v)≤1/2 and ∑ h(v)²≪_l 1. With log Z proportional to log X
the predicted count follows.

## Moving F and the zero sign

The selected extra classes dominate (l−1)(1−χ(v))/2 on the
progression, apart from at most v=P whose weighted cost is
O_l(1). Orthogonality gives the printed real character sum.
Each product character has a nontrivial component at 8 and
period m=lcm(f,l)≤lf. Its partial sums are bounded by m, so
the preliminary logarithmic L bound holds by partial summation.
For T≥3 and s_T=1+1/log T the real prime sum through T differs
from log|L(s_T)| by O(1) uniformly. The prime powers are
absolutely summable, the short weight change uses Chebyshev,
and the tail integral is bounded by a constant times
∫₁^∞ exp(−u) du/u after u=log x/log T.

For the primitive completion Λ, remove any central zero of
order k by dividing by (s−1/2)^k. The functional equation makes
the modulus of this quotient symmetric on the real axis about
1/2. Its logarithmic derivative there has zero real part.
In the centered Hadamard product the real parts of the reciprocal
zero corrections cancel under ρ↔1−conj ρ, also for complex
characters. They are absolutely summable in real part by the
bounded strip and order one. Restoring the central term gives

    Re Λ′/Λ(s) = ∑_ρ (s−Re ρ)/|s−ρ|² ≥ 0   (s>1).

Thus a real zero β contributes −1/(s−β) to −Re L′/L. The
gamma term stays bounded on [1,2], the conductor term is
O(log(2m)), and deleted factors cost at most log m. For Z>Z₀
the relevant difference is

    log|L(s_Z)|−log|L(s_Z₀)|
      = ∫_{s_Z}^{s_Z₀} −Re L′/L(s) ds
      ≤ C log(2m)/log Z₀ ≪ 1.

This checks both the integration direction and the exceptional
sign. Sum these upper bounds over ψ only for the tail. Below
min(Z,Z₀) majorize χ by one directly on the progression.
Mertens then costs log log Z₀+O_l(1) after weighting, just once.
Since log Z₀≪_l log(2|F|), exponentiation gives the stated V.
All cutoff estimates may start at sufficiently large P depending
only on l. For bounded P and |F|≤P use log I(w)≤log(2+1/P).

## Growing list and summation

Uniformly for W≤x≤Z, the modulus is at most
f(log x)^((1/2−ε)/ε), hence eventually at most (log x)^(1/ε)
for fixed F. Both the number of classes and the multiplier l−1
fit this latter bound. The stated Siegel–Walfisz saving suffices.
For partial summation with either 1/x or log x/x the endpoint
errors are bounded and the larger integrated error is
O_{F,ε}(∫_W^Z dx/(x log³ x)). The main terms are the claimed
half differences. Adding zero classes gives at most 2 log Z
in the Markov test eventually, within budget at δ=1/8.
Using −log(1−h)≥h avoids a growing quadratic error. Subtracting
half of log log W costs (ε/2) log log X, as required.

Each prime contributes at most 1/(p−1) by the geometric series.
On dyads the remainder costs O(P^(−1/4)) per l in total, while
∑_{j≥0}(log P+j log 2)^(−b)≪_b (log P)^(1−b) for b>1.
This gives the fixed and moving estimates at b=3/2. At
b=3/2−ε/2 the list length costs at most (log P)^(1/2−ε),
leaving exponent −ε/2. The uniformity is for fixed F here.

If the list covers all powers, multiplicativity identifies the
mass with log I(w), tending to log 2 for |F|≤P or fixed F.
Taking c_L small makes the moving upper bound strictly smaller
for |F|≤P^c_L. Bounded exponents give a covering list, and odd
almost-perfect numbers are squares by parity of σ. These
arguments bound the least prime under the stated hypotheses
and leave finiteness at fixed least prime open.
