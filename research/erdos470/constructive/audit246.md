# Run 246 — Independent audit of Run 245

**Pass.** The bounds for the original N in [Run 245](run245.md),
including the positive gaps above 2 for squares, follow from the
[covered divisor argument](squarefree245.md) and the
[deletion and stability argument](squares245.md). This is a written
review. I ran no builds or numerical checks. Below I give the
intermediate estimates needed when using the earlier results with
a different starting divisor or a smaller radius.

Write H=log w, S=σ(w), R=S−w and D=2w−S. Throughout, P is the
original lower bound on the primes. A representation by distinct
proper divisors scales to every multiple. Thus there is no perfect
divisor, and an abundant divisor with a proper window of radius B
smaller than the divisor has excess below B by complementation.
In particular the lower index requirement on w and B=o(w) imply
R=(1+o(1))w **before** estimating any omitted mass.

## Choice of w and arbitrary omissions

The [shifted descent](run237.md) with base 1 works at Y=P.
The dyadic discard sum is at most
4Y^(−1/3)/(1−2^(−1/3))+O(1/Y). Cuts above the cutoff cost at
most 2/(Y−1) in total by successive squaring backwards. These
estimates and the [block](eight234.md) require only large Y here.
A failed complementary divisor strictly between 1 and P is
impossible. The surviving block has at least 4X^(2/3) primes,
so its loss below X³ is below the fifth power of the log size.
For every fixed 0<t<1 the saturated log index through tP² starting
at P is log 2 + log t/(2 log P) + o(1/log P) by the classical PNT.
The retained index forces more distinct primes than in that
interval. The lightest such support has log product ≥(t+o(1))P².

Maximize the support count once, with the chosen switch P³ or
P^2.01. Both budgets are increasing with an upward jump, and
H⁵≤exp(H/log P) throughout H≥P²/2 for large P. Every enlargement
uses disjoint full powers, so both size and index increase.
An improved radius b on w is available whenever it meets the same
budget. The [fresh-prime test](run236.md) works in any order.
Indeed qR>w and (q+2)b≤R+1 give σ(w)≥q−1, and multiplication by
q^j plus σ(w)(1+⋯+q^(j−1)) pays q^(j+1)b+2b at copy j+1.
Thus all unused primes exceed w/(2b), even if smaller than some
prime already used. No assertion about a prefix of N is needed.

For the original radius B, an omitted dyad below w³ with
h≥(1+BX/w)H³ gives wh²/X≥4BH⁶. In the [multiset start](dense226.md)
there are R−2B copies per prime, encoding integer coefficients
from distinct proper layers. The density cost is O(H³), and
the almost-divisor test follows since each integer >1 misses
at least (R−2B)(h−1) entries against a threshold O(HX/h).
The symmetric loss O(BhX+X²H/h) is o(whX) and ≤w⁸.
The prime sum of reciprocals is ≥h/(2X)≥2B/w. The completion
below applies and log(wW)≫H⁴ passes either switch and pays w⁸.
Summing the resulting count bounds over O(H) dyads costs
O(BH⁴/w) in log index. Start at the least omitted prime in
range to keep 1/X≤2B/w.

For the remote part T, the descent acts on wT alone. All base
primes are below w³, and every surviving tail r consists of full
powers. If log I(T)>(21+2b)/w, the loss budget at Y=w³ leaves
log I(r)>2b/w. At a failure with complement below Y all digits
outside r times the proper w-digits have already been used. They
weigh K=σ(w)(σ(r)−r)>2br. Deleting mass J from the scaled set
leaves gaps at most rb+J by rounding down in the full set and
dropping used digits. The span K+J−2L pays these gaps since
r>2L by the retained block. The new loss L≤log⁵(wr) qualifies
even across the switch. This applies with b=B and again after
improvement. Omitting intermediate primes in forming wT is valid
precisely because eligibility uses support count and full powers.

Consequently log I(N/w)≪BH⁴/w. If deficient, D<2w log I(N/w)
by abundance of N. Otherwise −D<B. Multiplicativity now gives
E/N≪BH⁴/w, so log(N/E)≥(1−o(1))H uniformly. For H≤P³ the
nonzero defect bounds gcd(w,S) by O(P³⁰). For all odd exponents
each q+1 divides σ(q^a), so the present receivers of present
sources in the [edge estimate](audit221.md) divide this gcd.
There are O(1) such receivers and their reciprocal mass is o(1).
The audited strict surplus over log((161/80)/2) survives the
o(1) index error, giving ≫P^(161/80) primes above P^(161/80).
For H>P³ the size alone suffices.

## Restart and the omitted bands

Use the smaller switch for squares and suppose H≤P^2.01. The
index remaining below P^1.05 exceeds .01 in logarithms by
log 2−log(2.02/1.05)>.01 and the o(1) high-prime cost.
The [restart](audit222.md) needs only two crossings below that
supply, for instance at .002 and .004. Its missing-integer
step uses [Run 214 (1)](run214.md) for arbitrary inputs.
The retained block in [descent](descent215.md) ensures log u≫√P
throughout propagation. At first failure p≫u/b and up≤w.
Explicitly, with t=w/u, 1−1/I(t)≤Σ_{q|t prime}1/q≤n/p.
Thus

    |2u−σ(u)| ≤ (u/w)|D| + u I(w)n/p ≪ 1+nb,

since u/w≪√(b/w) and |D|≪P³⁰. This is o(P^3.06) using
n≤P^2.01/log P. It gives exponentially small index error
regardless of the sign. If there is no failure then b≤P^1.05
qualifies on w. Only the deficient case still needs work.

In the lowest band write Y=w^1.5. Mass A>bP^.1/w forces more
than P^.1/2 primes and Y<p² for the least prime p>w/(2b).
If p≤R−2b the first two central intervals merge and bY=o(wp).
Otherwise p≥(1−o(1))w, so reserving p and dropping one unpaired
prime per dyad costs O(1/w). The [short differences](run227.md)
apply since wp/Y→∞. At the first crossing of 10000/w the mass
is O(1/w), giving O(Y/w) pairs and prime sum O(Y²/w).
Each pair q<r<2q contributes at least wp/(400r) to the residue
surplus, and 1/q+1/r≤3/r. Thus the surplus exceeds p.
The perturbations cost O(√w) coefficients at p and at most
⌊w/100⌋ at either end of each paired layer. The resulting width
exceeds half w times the processed scale sum, and the radius
is O(Y²). The baseline shifts and all other prime layers fit.
Here log(wW)≫P^.1 H≫P^2.01 and log(wW)/log P≫H.

For the six upper bands take α=1.5+j/4 for 0≤j≤5. A band of
mass >100b/w has a possibly truncated dyad with
h≫bX/(wH), X≥w^α. Hence h≫b√w/H and wh²/X≫b²√w/H².
These pay both multiset tests above, and the loss relative to
whX is O(b/w+XH/(wh²))=o(1). The loss is ≤w⁸ as h≤2X≤2w³.
Only the initial interval from Run 226 is invoked. Its later
j=1 spacing hypothesis wh/(bX)→∞ need not follow here.
Instead the largest remaining prime costs at most bXw^.25
in spacing, and whX/(bXw^.25)→∞. Thus the unscaled and all
remaining prime layers of the **whole band** fit. Log size
≫hH passes the switch and pays w⁸.

In each construction let W include the full powers of the chosen
support. All primes are below the square of the least, since
α+.25<2α in the upper bands. For every composite z|W, including
W, [Block225.pay](Block225.lean) gives

    w Σ_{d|W, d<z} d ≥ 2bz

from wA≥2b using the entire chosen support. The interval width
is at least w/2 times the processed scale sum and increases by
Rz at insertion. After scale W all missing tops wd for d<W fit
as wd≤wW/p. Coprimality keeps all layers disjoint. This proves
the contradiction in each band, also with B replacing b in the
original dyadic argument. Together with the remote bound it gives
log I(N/w)≪bP^.1/w and D≪bP^.1. Thus the required square V
exists in every small-H branch.

## Stability and the forbidden top dyad

For F=σ(V)−2V, odd and nonzero, the conductor is ≤8|F|≤P^3.07.
The [Run 222 character argument](review222.md) through the
construction of forbidden primes uses only this conductor and
the even squarefree part of −2F. The Burgess length exponent
.78 exceeds 3.07·101/400, and 2 log(1.56/.98)<1 leaves positive
mass after removing large split factors. A receiver ℓ<P with
χ(ℓ)≠1 cannot divide σ(V), since then −2F≡(2√V)² is a nonzero
square modulo ℓ. This also treats χ(ℓ)=0. Select a bounded
positive reciprocal mass of such ℓ≡1 mod 3 through P^.98.
For x=P² the two order-three classes per receiver give
≫x/log x hits by Bombieri–Vinogradov. Pair moduli ≤P^1.96
give O(x/log x) for the second moment by Brun–Titchmarsh.
Thus ≫P²/log P distinct primes in (P²/2,P²] cannot have
exponent two. For exponents 2 modulo 6 all hits must be absent
since Φ₃ divides the divisor sum at every such exponent.
The same margins work down to x=P^1.98. Summing full disjoint
dyads there gives constant omitted reciprocal mass and hence
the asserted rank and size gain by Mertens.

For unrestricted squares, saturation first gives H≥(2−o(1))P².
Along a putative sequence H=(2+o(1))P², V divides w and has
log index ≥log 2−o(1/log P) by the exponential error above.
The stability identity in [squares245](squares245.md) is exact
by expansion. Its signed term is ≥−o(P²) since λ∼P² log(P²).
All remaining terms are nonnegative and sum to o(P²).
Outside a fixed relative shell of P² the missing-prime penalty
dominates a fixed multiple of λ/p and the extra-prime penalty
dominates a fixed multiple of log p. Shrinking the shell after
the limit gives (2) there. In particular at most

    P² Σ_{missing} 1/p + Σ_{p^e∥V}(e−2)log p / (2 log(P²/2))
      = o(P²/log P)

primes in the top dyad are absent or have exponent above two.
This contradicts the distinct hit count. Excluding every such
sequence gives a fixed positive gap, preserved after reducing
it to absorb the o(1) relative loss in log(N/E).

## Deletion, the companion classification and survival

Iterating the single-copy identity through h deletions leaves
E>σ(C)σ(p^(h−1)) when N/p^h is abundant. Removing M as in the
companion note costs o(1/log P) in log index along with the
remaining p-part. The stability lower bound on C/M gives both
deletion inequalities. At log E≤(2+o(1))P² any abundant deletion
forces equality in size for C, hence log max supp(C)=o(P²).
[Run 236](run236.md) forces p=Q and log Q>P²/2000.
An abundant C would give E≥Qσ(C), impossible. The two stable
bands supply the [Run 236 seed](bands236.md) on the part through
P². All other primes through P² fit by the seed size, then
log max supp(C)=o(P²) pays the rest. The resulting B<P² must
fail at Q because E>B. Hence Q>C/(2B) and QD(C)<2C by
saturation. This puts C directly in the same forbidden dyad
contradiction without an exponent cap. The sequential argument
again gives an absolute gap.

For the conditional bounded-exponent calculation the
[Run 240 sieve](run240.md) applies with least prime ≥P.
Once D≥5 and D<4B, Q≫B and Q≤2C/5. The shifts 0,Q,C
overlap at both joins. If CQ is deficient, c=2C−QD≥1 gives
E(CQ²)=c(Q+1)−D>B and E(CQ²)≤σ(C)−Q, inside that interval.
Thus CQ is abundant with 0<x<B, and any even exponent ≥4
violates the size comparison. In the final two-layer test,
x+jQ at 1≤j<D stays outside the central gap about C by oddness
of D and Q≫B. The endpoint choices require x itself and the
interior choices test exactly x+1 through x+D−1. The first two
bands build gaps ≤p₀−1 past B, and reflection and the window
finish the gap estimate. This verifies the conditional deductions
even though the regime has already been excluded asymptotically.

Finally if log(N/E)>T and a log p≤T then E<C=N/p^a.
Thus pD(N/p)=σ(C)−E>0. Every divisor losing even one copy
divides N/p and is deficient by monotonicity of I. For
(a+1)log p≤T we have E<C/p and (p+2)E<2C for odd p,
as required by [Rigid213.rigid](Rigid213.lean) with parameter
a−1. A bound on log Q alone gives the stated primitivity
ranges for exponents one or two after adjusting the constant.
The unrestricted odd-exponent conclusion concerns full powers.
