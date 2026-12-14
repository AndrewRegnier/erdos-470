# A forced gap in the small-prime divisor sums of primitive weird numbers

Here primitive means every proper divisor is deficient. The least odd weird number, if one exists, is primitive. Write Y=√(log X log log X), and put P=P⁺(n), the largest prime factor. Except for at most

    X exp(−1.043 Y)

integers n≤X, for all sufficiently large X, every primitive odd weird n satisfies all of the following.

1. exp(.73Y) ≤ P ≤ exp(1.37Y), and E=σ(n)−2n exceeds n/P^1.09.
2. There is no prime divisor in [P^.37,P^.91]. Write n=mQ with m the full part below P^.37. Then Q is squarefree and has at least two primes.
3. With T=σ(m)−m and R=⌈P^.65⌉, some integer in **[R,T−R]** is missing from the subset sums of distinct proper divisors of m. Here m≥P^.909 and T≥.99m. This is an internal gap even though m contains all the smaller prime powers.

This is an exceptional-set statement. It gives no lower bound on the number of primitive weird numbers, and it allows every such number to be exceptional. In comparison, Avidon's upper bound for all primitive abundant numbers has coefficient 1−o(1) in place of 1.043, as summarized by [McNew and Setty, section 2](https://arxiv.org/abs/2507.23041). The improved coefficient here applies to the excluded classes only. The proof combines a divisor-sum ratio count with a [prescribed-divisor residue lift](residuefeed.md). The latter is the step that uses weirdness.

## First, the deterministic obstruction

Suppose n has properties 1 and 2, and assume the following condition for every ordered pair of distinct prime divisors r,q of Q:

    |br−aq| > P^.30 for every integer a and 1≤b≤P^.30.               (G)

Since log n≤log X=P^o(1), the reciprocal sum of the primes of Q is at most P^(−.91+o(1)). By abundance and saturation, 0<2−I(m)≤P^(−.91+o(1)), where I(u)=σ(u)/u. Hence m≥P^.909 by integrality, and T≥.99m. Suppose for contradiction that every integer in [R,T−R] is a sum of distinct proper divisors of m.

Put L=⌈P^.71⌉. For any two intervals of L consecutive integers, A+rB with A,B in the respective intervals attains every residue mod q. Indeed Dirichlet approximation gives coprime a,b with 1≤b≤L−1 and |br−aq|≤q/(L−1). Then b>P^.30 by (G). The first b shifts of B, multiplied by r modulo q, approximate a translated grid of spacing q/b within q/(L−1) on the circle of circumference q. Thus all successive circular gaps are at most q/b+2q/(L−1)=o(L). Adding the A interval covers the circle.

Retain s=P and any other r in Q. Start at the excess E. For each remaining q in Q, choose A,B in [R,R+L−1] to match the current residue modulo q and replace the target by (target−A−rB)/q. The terms subtracted represent actual proper divisors of n after scaling by the product of previously processed primes. Within each step the layers are disjoint by r. They avoid q, while every later layer includes q. These facts use gcd(m,Q)=1 and squarefreeness of Q.

The surviving target e differs from E rs/Q by at most (1+r)(R+L)/(P^.91−1)=O(P^.80), summing a geometric series. Since n/s is deficient, E<2n/s. Consequently

    .5mrs/P^1.09 ≤ e < 2mr.

If e>1.5mr use the additional divisor mr (in surviving units) and put e′=e−mr. Otherwise put e′=e. Then .5mrs/P^1.09≤e′≤1.5mr. Choose A in [R,R+L−1] and B in L consecutive integers centered to within one of e′/(2r), with A+rB≡e′ modulo s. Set C=(e′−A−rB)/s. The B and C centers e′/(2r), e′/(2s) lie between .25P^.729 and .75m. Their errors are O(L), since r≤s. Thus A,B,C all belong to [R,T−R]. The sets of divisors from the proper m digits scaled by 1,r,s are disjoint and omit mr. We have represented the excess, so taking the complement in the proper divisors represents n, a contradiction.

### Finite controls

[splitlift.py](splitlift.py) directly checks the circular gaps in place of asymptotic condition (G). It tests the subtraction, disjointness, exact sum, and primitivity on 155 successful choices of parameters, including both final shift cases. These are parameter choices, not necessarily distinct integers. [Output](splitlift.log). The tests do not verify the asymptotic count.

## A counting tool for narrow divisor-sum ratios

Call an integer y-smooth if its prime divisors are ≤y. Use P also for a dyadic base scale when counting, so that largest primes are in [P,2P); constant factors in thresholds are harmless. Put λ=log P/Y. Uniformly for λ in a fixed compact subinterval of (0,∞) and 0≤d≤5, the number of 2P-smooth u≤X with rad(u)≤X P^(−d+o(1)) is at most

    X exp(−(dλ+1/(2λ)−o(1))Y).                                 (1)

To prove this, put D=log X, ε=1/Y and α=(log D)/(2 log(2P)). Weight by u^(−ε) rad(u)^(−1+α). The Euler product is

    ∏_{p≤2P} (1+p^(−1+α)/(p^ε−1)) = exp(o(Y)).

Indeed its log is at most ∑ log(1+Y p^α/(p log p)). For p≤√Y this costs O(√Y log Y). From there through exp(1/α) it costs O(Y/log Y) by Chebyshev and partial summation. Above exp(1/α) the cost is O(Y∫_{1/α}^{log(2P)} exp(αv) dv/v² + Yα), by the same estimate, or by grouping primes in intervals [exp(j),exp(j+1)). This is O(Yα(1+√D/(log D)²))=o(Y), since ∫₁ᵁ exp(t) dt/t² ≪ exp(U)/U² for U≥2. Multiply the product by X^ε(X P^(−d+o(1)))^(1−α) to obtain (1). Without smoothness we may drop the 1/(2λ) term using [the unrestricted radical sum](radicalmesh.md).

We also need the following complementary version of the interval selection in radicalmesh.md. Suppose u is n or an initial segment of its full powers in increasing prime order. At each p^a of u allow either the interval [0,(a−1)log p] or the singleton a log p. The resulting sums form the union over unitary factors V of u of

    [log V, log V + log(w/rad(w))],    w=u/V.

The largest gap is at most log(2 log₂ X). Indeed the previous maximum is log of the preceding prime-power product v. The two new copies are separated by at most log(p/v), and p≤2v log₂ X by deficiency of v and abundance of n. Thickening a copy cannot enlarge its internal gaps. Hence for 1≤H≤u² we can take

    V≤√H,      V w/rad(w) ≥ √H/(2 log₂ X).                       (2)

When I(u) is known to be within O(1/H) of 2, fixing w leaves O(1) possible rational values I(V) by spacing of distinct fractions with denominators ≤√H. Each has at most exp(O(log H/log log H)) preimages by Wirsing's uniform bound for a fixed divisor-sum ratio, as summarized in [Kwan and Miller, introduction](https://arxiv.org/abs/2406.06892v2). For H=P^O(1) with log H comparable to Y this is exp(o(Y)). This controls possible V given w, even when some selected primes also have high exponents. The integer w satisfies rad(w)≤2u log₂ X/√H.

## Counting all exceptions

We can discard n≤√X. Deleting the largest prime once gives I(n)−2<2/P. Thus (2) with H=P gives (1) with d=1/2, up to exp(o(Y)) factors. In particular the rate coefficient is λ/2+1/(2λ), at least 1.049 outside [.73,1.37]. For λ below .4 apply (1) at λ=.4 with d=0 by smoothness alone. For λ above 3 use (2) with H=exp(3Y) and the unrestricted radical sum, giving coefficient 1.5. The endpoints of the dyadic bins affect coefficients by o(1).

Inside [.73,1.37], the lower-excess exception in property 1 allows H=P^1.09, giving coefficient at least √1.09 by (1). For a squared prime ≥P^.91, summing over the base and counting the remaining smooth factor gives coefficient at least .91λ+1/(2λ). More explicitly on a base scale Z there are O(Z) choices and the remainder is ≤X/Z², so (1) applies with d=2 log Z/log P before multiplying by Z.

For a prime base in [P^.37,P^.91], take a dyadic scale Z=P^β of such a prime p and fix its exponent a. If aβ≥2.5 then multiples of these powers alone cost O(X Z^(1−a)) up to a harmless constant by using the lower endpoint, which suffices. Otherwise a is bounded. Let u be the full part on bases below Z, so u is deficient and

    0<2−I(u) ≤ 2(log₂ X)/Z

by deleting all bases at least Z. By integrality u≥Z/(2 log₂ X). Take H=Z/(2 log₂ X) in (2), and write n=Vw p^a f where all primes of f are ≥Z. The product wf determines w and f by the cutoff. Its radical is at most X P^(−aβ−β/2+o(1)), and wf is 2P-smooth. For fixed wf there are exp(o(Y)) possible V. For each, I(p^a) lies in an interval of length O(1/P) since 2<I(n)<2+2/P. As the derivative of 1+1/x+⋯+1/x^a has magnitude at least 1/x², at most O(1+Z²/P) bases work. Thus the net saving exponent d in (1) is at least

    1.5β−max(0,2β−1) ≥ .545−o(1).

This gives coefficient at least √1.09. No independence of the two ratio tests is needed.

In both remaining counts, use (2) on m with H=P^.91/(4 log₂ X), allowed by the reciprocal estimate for Q. This contributes a further saving of P^(.455−o(1)) as follows.

If Q contains only the largest prime, fix that prime in O(P) ways. Write m=Vw as in (2). Then rad(w)≤X P^(−1.455+o(1)), and w is (2P)^.37-smooth. Applying (1) at this smaller smoothness scale with d=1.455/.37<5, and then counting V at cost exp(o(Y)), gives coefficient .455λ+1/(.74λ)≥2√(.455/.74).

Finally, if (G) fails, there are at most P^(1.69+o(1)) ordered pairs of offending bases. Choose q, b, the integer error br−aq and then a residue of r modulo q (b<q). There are O(P^.09) choices within that residue. Their product is at least P^1.82. For the remaining integer w·Q/(qr), its radical is at most X P^(−1.82−.455+o(1)) and w is uniquely recovered as the part on bases below P^.37 (the gap between P^.37 and P^.91 absorbs all dyadic endpoint factors). Apply (1), and count V as above. The net saving d is at least 1.82+.455−1.69=.585, giving coefficient at least √1.17.

All these coefficients exceed 1.043. Polynomially many choices in log X of dyadic bins, exponents and distinguished positions cost exp(o(Y)). The deterministic obstruction completes the assertion. This is an ordinary asymptotic argument, without a Lean check or an effective starting X.

## Consequence for a covered divisor of m

Outside the same exceptional set, m cannot have a unitary divisor U (so m=Uv, gcd(U,v)=1) with all three properties below. Write H=σ(U)−U.

* H≥U/2.
* The proper divisor sums of U contain [C,H−C] for some integer 1≤C≤R.
* H−2C+1≥P^.37(C+1).

Indeed their maximum successive gap is at most C+1 by coverage and the two endpoints 0,H. For each divisor z>1 of v in increasing order, add all proper U digits scaled by z. The translates join since for any prime p|z the already processed scale z/p has contributed H z/p to the total. The available length is at least H z/p−2C+1≥(C+1)z since p<P^.37. Afterward the interval length is Hσ(v)−2C+1. If v>1 this exceeds Uv/3 since H≥U/2 and σ(v)≥v+1. Thus every remaining digit U times a proper divisor of v fits, as v is odd. This gives [C,T−C] for m, contradicting the gap. The case v=1 is immediate. In particular, even a local interval on one eligible divisor suffices to rule out this entire configuration.
