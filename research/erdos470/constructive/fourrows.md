# Two initial supports for an odd weird number of rank at most seven

Subject to the inputs in [nonsquare.md](nonsquare.md), an odd weird
number with at most seven distinct prime factors must have exactly seven.
Writing its primes in increasing order and E = σ(N) − 2N, its initial
primes and excess must now be among

| Initial primes | E |
|---|---|
| 3,5,17 | 2 |
| 3,7,13,19 | 2,6,18 |

This is a computer-assisted implication with arbitrary exponents and size.
The four remaining equations are open. The computations here have no Lean
certificate. The initial primes in the table do not prescribe the other
prime bases.

## Eight exclusions

Use the prior [nonsquare argument](squareclosure.md) including the
proper-divisor deficiency input. The remaining second-prime-5 cases start
at 3²·5²·P with the exponent of 5 even. For E=2, take P=11,13,19,23,29.
For E=22 take P=11,23,29. A fresh prime exceeds 11 and cannot divide E.
At E=22 when P>11, 11 is absent from N. Hence 11 cannot divide σ(N).
The code omits this extra test at P=11. All the rows have 3 dividing N
and 3 not dividing E, so a prime q ≡ 2 modulo 3 has even exponent.

[Completed counts](finals/closures.csv) give the two traversals. The
primary uses fastfive.cpp with fastpair.hpp, or nineteen.cpp with
pair19.hpp at P=19. It uses the power-of-two residue test in nonsquare.md
and the exact determinant bound at a fixed five-prime prefix. The replay
uses checkfive.cpp or second19.cpp, with separate exponent traversal,
unit steps, no determinant or residue shortcut, and its own sieve. They
share the mathematical bounds, GMP, and the reduction inputs. Neither
timing nor an incomplete run counts as an exclusion.

For P=19 number the visits which enter two-prime enumeration, starting
from zero. Each process runs the same ordered prefix tree, assigning the
enumeration and its descendants by this number modulo the process count.
No descendant can reenter two-prime enumeration because adding the next
prime leaves only one fresh prime. The assignment does not depend on the
outcome of earlier enumerations. All eight primary and nine replay residues
are required, with identical visit totals within each traversal. Prefix
node counts therefore include repeated visits. finalize.py checks each
completion and partition record. The sieved span sums long integer
intervals with multiplicity. It differs from the earlier census because
the traversal splits more powers before prime enumeration.

### Integer enclosure for the two-prime step

Let n,s be minimum product and sum, d=2n−s>0, U/V the upper index from
saturating open powers, α=2n/d and β=2V/(2V−U) when U<2V. Let q<r
be the two new primes. S,D denote the new minimum sum and deficiency
after inserting q once in the linear case or twice in the repeated case.
Write L=1+S/D and H for the corresponding saturated upper radius.

| exponent of q | L | H |
|---|---|---|
| one | αq/(q+1−α) | βq/(q+1−β) |
| at least two | α(q−1)/(q−α+(α−1)/q²) | β(q−1)/(q−β) |

The fast test only operates for q above the rounded upper β, hence
D≥d in both cases. In the repeated case this follows from
D/d=q²−(α−1)(q+1)>1. For a linear r put z=r+1. Minimum excess
S−Dr≤E and saturation give L≤z+E/D and z<H. For repeated r put z=r.
Then S+r(S−Dr)≤E and saturation give L≤z+(1+E/D)/(r+1) and z<H.
Thus in either case some integer z>q satisfies

    L ≤ z + (1+E)/min(q,d),     z < H.

Round α down and β up in fixed point. For repeated q replace
(α−1)/q² by an upward approximation of 1/q or 1/(q+1), both larger
than the true correction. This gives a lower bound on L and an upper
bound on H. Test whether the integer part of the upper bound can meet
the lower bound with the stated slack. The replay may enlarge 1+E to
32. All survivors are checked with exact GMP bounds. No q below or at
the rounded upper β is removed by this test.

In the first seven rows the scales are 2^40 and 2^43. Long-interval
endpoints are asserted below 2^39 and 2^40 respectively. Scaled
numerators therefore fit in unsigned 128 bits. Products by the integer
upper bound have explicit overflow guards which retain uncertain cases.
In the 19 row endpoints are below 2^32. The scales are 2^31 and 2^32.
The primary widens the repeated correction to the reciprocal of the
largest power of two at most q. When d≥q, the scaled lower denominator
is at most q times the scale, hence slack at most three times the scale.
The primary skips filtering when d is below the interval endpoint.
The replay handles small d with the direct denominator formula.
Floating point only proposes a nonnegative integer R. Rejection requires
the exact integer comparison (R+1) times the upper denominator strictly
above the upper numerator. Otherwise the prime survives. R is guarded
below 2^62 or 2^61 and scaled denominators fit within 64 bits, so these
products and the slack sums fit. In this row linear q ≡ −1 modulo 5 or 19
is also impossible since both primes divide N and neither divides E.

[Arithmetic controls](finals/controls.log) exercise the native predicates
on 17,412 synthetic exact equalities, including 7,158 on the 19 filters.
They have arbitrary n,s with 2nq^b r^c + E = s σ(q^b) σ(r^c) using
geometric sums. They need not be actual divisor-sum pairs or primes.

## The large E=2 intervals beginning 3,7,13,19

The following is separate from the eight exclusions. Extract the
intervals of width at least ten million from the original census with
top2.py. Exactly 15,698 have fixed

    M=3^7·7^3·13^4·19^3=146952546135759,  S=σ(M)=293904846080000.

They account for 1,721,462,504,623 out of 2,224,985,133,375 integer
positions. Write N=M t^a q^b r^c with t<q<r, m=M t^a, s=σ(m),
d=2m−s. Each box supplies a prime t and either a fixed a or a progression.
The span is a cost measure, not the number of integers N.

### Both final primes linear

Set U=S t, V=M(t−1), G=2V−U>0. For every a≥a₀ the lower bound Q for q
comes from q>s₀/d₀ at a₀ and q odd, q>t. The upper bound is
H=1+floor((2U−1)/G). Once 2VQ>U(Q+1), the linear r satisfies

    r ≤ R = floor((U(Q+1)−1)/(2VQ−U(Q+1))).

For p^e exactly dividing N, write F=σ(N/p^e). Multiplying the
equation by p−1 shows p^e divides F+2(p−1). For the three tail
primes F is even, so 2p^e ≤ F+2(p−1). If e≥2, then p^e≥2p,
hence p^e ≤ F−2. At e=1 use p | F−2 directly, with F>2.
Thus t^a₀>S(H+1)(R+1)−2 excludes
every a≥a₀. jump2.py finds this threshold for each t with an explicit
error if unavailable. For smaller admissible a, require gcd(m,s)=1 and
s≡2 mod 3 since both q,r must be 1 mod 3. As gcd(d,s)=2,

    dqr=s(q+r+1)−2,     q+r ≡ (s/2)⁻¹−1 modulo d/2.

Near the pole q=s/d, sum2.py tests the few smallest q by divisibility.
Above this cut the decreasing function (s(q+1)−2)/(dq−s) bounds r
from above by its value at the cut. Enumerate the possible sums up to
this bound plus the upper bound on q. Each sum determines the product,
so the discriminant must be a square. No match occurred in 20,853
integer tests across 17,197 powers requiring nonlocal tests.
[Result](finals/sum2.log). This avoids relying on partial factorizations.

For even b,c, −m must be a square modulo S/2 since m(q^(b/2)r^(c/2))²
is −1 there. Checking modulo 8,5,41,181,30941 in both possible parities
of a excludes this class over 1,714,296,778,160 positions.

### Arbitrary positive exponents

For each box use the exact fifth index for a fixed a or its saturated
upper U/V for a progression. Put β=2V/(2V−U). For q≤β, bounded2.py
checks every odd prime in range and finds that its square already makes
the minimum prefix nondeficient. Only linear q can then occur. At such q
the upper bound on r is floor((2Vq−1)/(2Vq−U(q+1))) with a checked
positive denominator. For q>β use the decreasing β(q−1)/(q−β)
at the first possible integer. This gives a uniform bound R for r.
Let L,H be the lower and upper bounds on q. The checks include
R≤(tL)². Throughout these boxes t exceeds one million.

Here is the argument bounding all exponents without a search cutoff.
For any nonempty subset I of the three tail primes let P be the product
of the actual powers outside I in the tail. Put X=σ(MP)∏ pᵢ and
Y=MP∏(pᵢ−1), with both products over I. Saturation gives the
positive integer

    Δ = X−2Y = X(1−∏(1−1/pᵢ^(eᵢ+1))) + 2Y/N.

Write Z=min over I of pᵢ^(eᵢ+1). Since σ(P)≤2P, the first term is
at most 6SPtHR/Z. For at least two primes in I the product of their
powers is at least Z, by taking the smallest base. Hence the second term
is at most 2tHR/Z. For one prime p in I, the second term is bounded by
2p²/Z, and p²≤PtHR since p≤R≤(tL)² and P contains the other two powers
(the case p=t or q follows directly from the ordering). Therefore

    Z ≤ K P,    K=(6S+2)tHR.

Remove the minimizing power, which is ≤KP/t. Starting at P=1 the bound
on Z updates by B ↦ floor(B²/t) twice. In detail, given B≥KP, the
new KP is at most B²/t. All three p^(e+1) are at most the final bound.
The largest resulting exponent caps are 32 on t and 23 on q,r.

classes2.py tests every exponent triple within these caps. It requires
gcd(m,s)=1, and q^b r^c ≡ −1/m modulo S/2. For the 2-part it enumerates
unit power images modulo 1024. At the odd prime powers 625,41,181,30941,
cyclicity gives the image test using gcd(b,c,φ). Modulo 81,49,169,361
the two geometric sums must multiply to 2/s. The code enumerates the
unit images for each exponent, independently at each modulus.

subbounds.py then tests all one-prime divisibilities by requiring the
power to be at most the maximum possible complementary sum minus two.
For two saturated primes, 8 divides Δ since 2^11 divides S and both
pᵢ−1 are even. The second term is at most 2, so some X/pᵢ^(eᵢ+1) is
at least 3. With all three saturated, 16 divides Δ, so some such term
is at least 4. These tests use upper bounds on all other powers and a
lower bound on the denominator. Finally modextra.cpp checks the full
equation at twelve more small primes using arbitrary unit residues.

Of 71,655,599 exponent triples counted across boxes, 864,963 survive
these necessary tests. **All 15,698 boxes still have survivors.** No
whole interval is removed when all exponent patterns are allowed.
The masks in finals/masked2 have bit 23(b−1)+c−1 set for surviving
pairs at the indicated t,a. These are neither existence tests nor a
claim about intervals below the extraction threshold.

## Reproduction

Use the 64-bit GMP setup in squareclosure.md and a Python interpreter
with python-flint. Run with assertions enabled. Use a clean output
directory for replay since the launchers refuse to overwrite run logs.
The primary and replay programs must both exit successfully.

~~~sh
mkdir -p finals
python3 fastfive.py
python3 checkfive.py
python3 runfive.py fastfive 7 11,2 11,22 13,2 23,2 23,22 29,2 29,22
python3 runfive.py checkfive 3 11,2 29,2 23,22 11,22 29,22 13,2 23,2
python3 nineteen.py
python3 run19.py 8 8 nineteen
python3 run19.py 9 9 second19
python3 paircontrols.py
python3 finalize.py
python3 top2.py >finals/top2.log
python3 jump2.py
python3 sum2.py
python3 bounded2.py >finals/bounds2
python3 classes2.py
python3 subbounds.py
python3 -c "from maprows import build;build('modextra')"
/tmp/r7build/modextra <finals/filtered2 >finals/masked2
python3 checkmasks.py
~~~

The initial direct factorization experiment runjump.py was superseded
by sum2.py. Its partial results are not used. Source and result hashes
are in fourrows.sha256.
