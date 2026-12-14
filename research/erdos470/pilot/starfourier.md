# Exact intervals from two families of prime layers

This is an asymptotic ordinary argument for review. It addresses one obstacle in [the split lift](splitlift.md) without assuming an interval of subset sums for the small part. A final translation lemma below uses an additional bound on the number of primes of m.

## Proposed counting consequence

Let W(X) count odd weird integers through X whose proper divisors are all deficient. The argument below gives, for sufficiently large X,

    W(X) ≤ X exp(−1.001 √(log X log log X)).

Compare the coefficient 1−o(1) in Avidon’s general upper bound for primitive abundant numbers, quoted in [McNew and Setty](https://arxiv.org/abs/2507.23041). The extra saving comes from explicitly representing the excess using distinct divisors. This comparison of upper bounds does not establish the ratio of the actual counts. It gives neither an effective starting X nor an exclusion of even a single possible least witness below that threshold. Priority has not been established.

For an alternative to the tiny-prime count below, apply [the cluster argument](clusterlift.md) after excluding ω(w)>.02D/log D. It gives the same truncated divisor estimate on the entire range needed for translation, without bounding ω(V) separately.

## Statement and probability model

Let P tend to infinity, D=log P and H=exp(D^.3). Fix an integer m≥P^.90 for which the increasing list of divisors from 1 to m has adjacent ratios ≤D^5. This mesh condition follows for a full small-prime prefix of a primitive abundant integer n with log n≤D³. Indeed each successive base p is at most 2v log₂ n for the preceding full prefix v by the deficiency bound in splitlift. Adjoining translates of the previous log divisor set by j log p then gives the stated gap bound.

Take .25D/log D ≤ k ≤ D³, with each of k primes drawn independently and uniformly from primes in a specified dyadic interval [Z,2Z), P^.995/2 ≤ Z ≤ P. The intervals may coincide. Write Q for their product. With failure probability ≤P^(-.007), the primes are distinct, and subset sums of proper divisors of mQ contain an interval of consecutive integers

    of length ≥ Q P^(-.3) H^(-12), inside [0, Q P^(-.3) D^5],

provided gcd(m,Q)=1. More precisely we bound the probability of repetitions or of failure with gcd(m,Q)=1. The same proof applies to independent reciprocal-prime weights proportional to 1/r in each bin since the per-coordinate probability bounds only change by a constant. Bins are fixed before sampling. This is a conditional counting ingredient, not a claim about the distribution after conditioning on abundance or on the product.

## Digits and Fourier convention

Write e(x)=exp(2πix). For each cap B below, choose the divisor 1, then repeatedly the least divisor of m at least three times the last chosen, stopping before exceeding B. All caps are ≤2P^.705. Successive ratios are between 3 and 3D^5 and the last digit exceeds B/(3D^5). In any subinterval [L,HL] of [1,B] there are ≫log H/log D digits. Their subset sums are distinct, and differences between unequal subset sums of these digits have absolute value between L/2 and 2HL, by geometric summation.

For each prime r take a separate fair independent Bernoulli choice on each selected digit. The transform of the sum at frequency x is the product over digits d of (1+e(dx))/2. Its modulus is at most that for any sublist. For the latter the squared modulus is the average of e(Δx) over ordered pairs of subset sums with difference Δ.

Use two disjoint pools of at least .04D/log D primes each. In the bottom pool use the sum of terms r times the digit sum with cap B=P^1.7/Z. In the top pool use the sum of terms 1/r times the digit sum with cap B=Z P^(-.3). Denote their conditional transforms given the primes by F(θ), G(β), respectively. Their support lengths are at most 4kP^1.7 and 2kP^(-.3), starting at zero. All derivatives of order one on the real frequency axis are bounded in modulus by 2π times these support bounds.

## Bottom estimate

First fix θ modulo one and choose coprime a,b, 1≤b≤P^.2, with θ=a/b+δ and |δ|≤2/(bP^.2) by Dirichlet. Call the arcs of radius H⁴/P^1.7 about rationals of denominator <H the narrow arcs.

Outside these arcs the expected squared modulus for each r is smaller than every fixed inverse power of D. To see this, replace a prime average of the nonnegative squared modulus by O(D) times the full integer average by the prime number theorem.

* If b≥H, use digits up to H^.25. Every nonzero difference has |Δ|≤2H^.25 and hence ||θΔ||≥1/(2b), where ||·|| denotes distance to the nearest integer. The geometric progression bound for the average over r is O(b/Z).
* If b<H, put L=max(1,1/(Z|δ|)). Use digits in [HL,H³L], possible because |δ|≥H⁴/P^1.7. Then |δΔ|≫H/Z and |δΔ|≤2H³max(|δ|,1/Z)=o(1/b). Whether or not b divides Δ, the distance ||θΔ|| is ≫H/Z, giving average O(1/H).

In each case the diagonal fraction is exp(−Ω(log H/log D)). By independence, Markov's inequality for the squared product gives probability ≤P^(-100) of |F|>P^(-10) at each such frequency for all sufficiently large P. Take a net of spacing at most P^(-15) on the complementary arcs with points in the complement, including limiting endpoints by continuity. There are O(P^15+H²) points. The derivative bound gives |F|≤2P^(-10) throughout the complement outside a negligible exceptional event.

On a narrow arc about a nonzero rational a/b, the digit 1 suffices. Set η=D^(-.25). Call a prime bad if ||ar/b||≤η. When b<1/η no prime in the bin is bad. Otherwise at most 2ηb+1 residue classes can be bad. By Brun–Titchmarsh each reduced class has probability O(1/φ(b)) as b≤H, and nonreduced classes contain no primes in the bin. The standard estimate b/φ(b)≪log log(3b) gives bad probability ≤D^(-.25+o(1)). For a pool of size h, the probability of at least four fifths bad is at most

    2^h D^((−.25+o(1))4h/5) ≤ P^(−.008+o(1)).

This permits a union over O(H²) rationals. Since r|δ|=o(η) on each arc, the good factors give |F|≤exp(−Ω(hη²))=o(H^(-100)) there.

Let μ(j) be the probability mass at integer j conditional on the primes. Some j has μ(j)≫P^(-1.7)/k. By Fourier inversion the difference |μ(j+u)−μ(j)| is at most

    O(|u| H⁸/P^3.4) + o(H^(-90) P^(-1.7)) + O(P^(-10)).

Here the first term integrates 2π|uθ| on the arc at zero and the second sums the remaining narrow arcs. Thus all |u|≤P^1.7 H^(-10) occur in this support after translation by j.

## Top estimate

For H⁴P^.3 ≤ |β| ≤ P^1.6 set L=max(1,Z/|β|) and again use digits in [HL,H³L] inside the top cap. For each nonzero difference, M=|βΔ|/Z lies between a constant times H and P^.62 for large P. The derivative of βΔ/x on [Z,2Z] has monotone magnitude between M/(4Z) and M/Z=o(1). The first derivative exponential sum estimate thus bounds the integer average of e(βΔ/r) by O(1/M). With the same diagonal, prime comparison, independence, and net argument, |G(β)|≤2P^(-10) throughout this range outside a negligible exceptional event.

Convolve this probability measure with a fixed nonnegative smooth probability density supported on [−1,1] rescaled to radius ρ=P^(-1.5). Its transform is bounded by 1 and by O_N((ρ|β|)^(-N)) for every fixed N. The new density attains a value ≫P^.3/k somewhere. Differences of the density at distance u are bounded by

    O(|u| H⁸ P^.6) + O(P^1.6 P^(-10)) + O(P^1.6 P^(-.1N))

by Fourier inversion on the low, middle and high ranges. Taking N=100 gives positivity throughout an interval of radius P^(-.3) H^(-10) around the maximum. Every point there lies within ρ of an attainable top sum.

## Joining the layers

Index the primes in any order fixed before sampling. Put l=floor(k/2), use the last ceil(.04D/log D) primes for the bottom pool and the first ceil(.04D/log D) for the top pool. Let t_j be the product of the first j primes and u_j of the last j, with empty products one.

Use the bottom sum multiplied by t_j for 0≤j≤l−1 and the top sum multiplied by Q/u_j for 0≤j≤k−l−2. Each summand is now an integer divisor of mQ. The number of distinct Q primes in each divisor is j+1 on the bottom and k−j−1 on the top, giving disjoint degrees across all layers. Within a layer the chosen or omitted prime and the m digit uniquely determine the divisor.

Starting with the bottom interval, add each subsequent bottom layer in increasing j. An integer interval of width W added to a progression of spacing ≤W+1 gives an integer interval, and the successive t ratios are ≤2P. Hence the last width is ≥t_(l−1) P^1.7 H^(-10). Next take top layers in decreasing j. Each offers integer sums within radius ρQ/u_j of every point of an interval of width 2P^(-.3)H^(-10) Q/u_j. Consecutive available sums chosen across that interval have gaps ≤2ρQ/u_j, and their span is at least the interval width minus twice the radius. At the first join,

    Q/(t_(l−1) u_(k−l−2)) ≤ (2P)³,

so the bottom width exceeds 2ρQ/u_(k−l−2). Subsequent ratios are ≤2P, smaller than the ratio of available span to twice the radius. This proves the claimed interval length. Geometric summation of the support bounds gives the claimed upper endpoint bound, and repeated primes have probability O(k²D/P^.995).

## Translation by unused layers

Now assume the largest prime of Q is in [P,2P) and that n=mQ is primitive abundant, E=σ(n)−2n satisfies E/n≥P^(-1.005), m≥P^.994, and all prime factors of m are ≤P^.37. Suppose also

    k≥.435 D/log D,    ω(m)≤.39 D/log D,

where ω counts distinct primes. These are additional assumptions for this step. Put K=.392 D/log D.

For every prefix v of m in increasing prime order, with next prime p, one has p≤K σ(v) for sufficiently large P. To see this use the integer deficiency d=2v−σ(v)≥1 and

    d/(2v) < 1−1/I(n/v) ≤ ω(m)/p + 2k/P^.995.

If p≤K the claim holds trivially. For p>K the actual reciprocal sum over prime divisors of n/v tends to zero uniformly. Indeed at most O(D/log D) bases in m lie above K and at most O(AK/log K) are in [K,AK] for each fixed A by Chebyshev. The remainder contributes O(1/A), and the Q term tends to zero. Hence 2v/σ(v)=1+o(1). Now p/σ(v)≤(2v/σ(v))(ω(m)+o(1))/d≤K, using p≤P^.37.

It follows for 1≤z≤m that

    ∑_{d|m, d≤z} d ≥ z/K.

Induct from 1 by adjoining p^a to v. Take the least j≥0 such that z/p^j≤v. If z/p^j≥1 use the previous estimate at z/p^j and scale by p^j. Otherwise j≥1 and z>v p^(j−1), so the entire layer p^(j−1)σ(v) is available and exceeds z/K.

The only star terms of Q-degree k−1 are from the top pool at j=0. Thus for every prime r outside that pool, all divisors Qd/r with d|m are unused. Their number of prime choices is greater than K. In units divided by Q let W be the width of the interval already obtained. Its upper endpoint is below E/Q by the assumptions and its width exceeds 2P^(-.995). For W≤y≤2m/P each unused r contributes to the sum of weights d/r at most y a total of at least y/K. Indeed yr≥1, so use the last estimate if yr≤m, and otherwise m/r≥m/(2P)≥y/4 suffices. Summing over all these primes gives more than y. The same lower bound y times the number of unused primes divided by K holds for weights strictly below y when y>W, by taking the left limit.

Add all these weights up to 2m/P in increasing order. Each fits within the available interval width, by the preceding estimate or by the original width. All calculations are on the lattice of spacing 1/Q. The final width is at least 2m/P. Since deleting the largest prime gives E/n<2/P, the interval contains E/Q. Thus the excess is represented by distinct proper divisors, excluding weirdness.

The probability assertion above bounds failure of the interval, before imposing these extra arithmetic hypotheses. It requires a separate global count to discard inputs violating them. No Lean check is claimed.

## Counting checks for the extra assumptions

Here is my calculation for integrating this argument with splitlift. Write L=log X, Y=√(L log L), λ=D/Y. It suffices to treat .95≤λ≤1.05, n≥X^.999. Outside this range the initial bound in splitlift gives coefficient at least min((.95+1/.95)/2,(1.05+1/1.05)/2)>1.001. We use the following tightened thresholds from the same proof.

* Reject E/n≤P^(-1.005) at coefficient √1.005.
* Reject an intermediate prime in [P^.37,P^.995] at saving exponent min(1.5·.37,1−.995/2)=.5025, hence coefficient at least √1.005. Reject a repeated prime ≥P^.995 by the easier square count there.
* For remaining m,Q we have 0<2−I(m)≤O(L/P^.995), m≥P^.994. Apply the complementary selection of splitlift with scale J=P^.995/(10L), writing m=Vw. Thus V≤√J, V w/rad(w)≥P^(.4975−o(1)). Once w is fixed, the number of choices for V is exp(o(D)), independently of Q, by the cited rational spacing and Wirsing estimates.

We may first discard n/rad(n)>P². Indeed the sum over n≤X of (n/rad(n))^.75 is O(X), by domination by the nonnegative divisor convolution formed from successive prime-power differences of this multiplicative function. The average Euler product converges since the first nontrivial term at each prime is O(p^(-1.25)). The discarded count is O(X/P^1.5).

Set α=(log L)/(2 log(2P)) and ε=D^(-.01). For w,Q as above use the weight

    W=(wQ)^(-1+α) (w/rad(w))^(1−α−ε).

Each counted pair contributes at least X^(-1+α) P^(.4975−o(1)) by the selection and the repeated-power restriction. For definiteness (2P)^α=√L=D^(1+o(1)). The Euler sum over w on bases ≤P^.37 remains exp(o(D)) even after inserting either D^(.5ω(w)) or w^(.5α). Indeed with a fugacity F on each distinct prime and an extra exponent b on w the local increment is

    F p^(-1+α+b)/(1−p^(−ε+b)).

For (F,b)=(D^.5,0) or (1,.5α) the sum of increments is bounded by O(F D^.01 (P^.37)^(α+b) log D)=o(D), by the prime harmonic sum and b=o(ε). For squarefree Q the sum of prime weights p^(-1+α) for p≤2P is o(D) by partial summation, for example O(log D + √L/(αD)). Thus both Euler sums cost exp(o(D)).

Consequently ω(w)>.02D/log D pays an extra P^.01. Also m>X^.03 gives w≥X^(.03−o(1)) so pays an extra X^(.015α−o(α)). The two respective coefficients are at least √1.015 and √(.995·1.015), both >1.001. Otherwise k≥(.969−o(1))L/D≥.435D/log D since λ≤1.05.

It remains to bound the number of tiny primes hidden in V. Let B be the full part of m on primes ≤D^1.5. For B≥P^.035 we use a fresh selection. On a dyadic scale Z for B the number of choices is ≤Z^(1/3+o(1)) uniformly there, by Rankin with exponent 1/3+1/√log D and the Euler product on those tiny primes (the log product is o(D)). For B≥P^.8 we need no selection at all, since summing B^(-1+α) then saves P^(.8·2/3−o(1)) and the remaining smooth Euler sum costs exp(o(D)).

For B<P^.8, use the complementary intervals of splitlift on m/B. Their largest log gap is ≤log(2BL/log 2) since the missing B multiplies the prefix bound by B. Choose the interval nearest log √J, which lies between 0 and log(m/B) unless m/B<√J. In the latter case use the rightmost endpoint, whose distance to log √J is also ≤.5 log B+o(D) since m≥P^(.995−o(1)) and B≤P^.8. Write m=B V' w'. If the chosen point lies below the target we have V'≤√J and V'w'/rad(w')≥√J B^(-1/2) exp(−o(D)). If above, V' is the left endpoint in multiplicative units and √J<V'≤√J B^(1/2)exp(o(D)). If the target itself is in an interval take that point and use the first case.

For fixed B,w', the spacing count for V' in a dyadic bin of size A is exp(o(D))·O(1+A²/J), since I(V') is restricted by I(m) and its denominator is at most 2A. In the first case the weight W for w',Q gains a factor B^(1/2)exp(−o(D)) over the previous baseline, before counting B. In the second it gains BA/√J up to exp(o(D)), and dividing by the spacing cost retains at least B^(1/2)exp(−o(D)). Thus after counting B we save the further factor Z^(1/6−o(1)), at least P^(.035/6−o(1)). The resulting coefficient is ≥√(2(.4975+.035/6))>1.001. All dyadic choices here cost exp(o(D)).

Hence B<P^.035 may be assumed. Its distinct primes number at most (.035+o(1))D/log D by the factorial lower bound on their product. The primes of V above D^1.5 number at most (.4975/1.5)D/log D by V≤√J. Adding ω(w) gives ω(m)≤.39D/log D.

Finally fix w and then V, with the original selection. For each k expand the weighted Q count into ordered prime tuples divided by k!, permitting repetitions for upper bounds. Partition [P^.995,2P) into full dyadic bins with the bottom one extended if needed, ending at 2P. In every assignment of bins the interval failure probability bound applies also to probabilities proportional to r^(-1+α), by the same constant-factor per-coordinate comparisons used above. Every weird integer satisfying the remaining assumptions must fail for every ordering, by the translation lemma. After summing bin assignments and k, the unrestricted tuple weights total at most exp(∑_{p≤2P}p^(-1+α))=exp(o(D)). Thus the savings exponent for this last count is .4975+.007, giving coefficient at least √1.009.

These estimates together would give at most X exp(−1.001Y) primitive weird integers through X for sufficiently large X. The result concerns the number of integers with this property. It does not resolve the existence question, and the analytic argument still needs independent review.

## Elementary replacement for the ratio-fiber estimate

In the application of [splitlift](splitlift.md) here, each selected V is deficient and all its divisors are deficient. The same holds for V′. In the initial whole-number selection the selected divisor is proper because n≥X^.999 and the selection cap is exp(O(Y)). For any prescribed rational value of I(V) with V≤exp(O(Y)), there are exp(o(Y)) such V by the following decoding argument.

The reduced denominator of I(V) divides V. Unless V=1, this denominator exceeds one since 1<I(V)<2. Choose its least prime p deterministically. Record the exact positive exponent a of p in V and divide the ratio by I(p^a). Repeat with the remaining factor, stopping at ratio one. The list of exponents and initial ratio recover all primes and hence V. The list has length O(Y/log Y) by the factorial bound, and sum O(Y). There are exp(o(Y)) such lists by counting compositions. This gives the uniform saving used above without an external fixed-fiber theorem.

## Finite check

[starcheck.py](starcheck.py) · [exact output](starcheck.log). For m=45 and Q=29·31·37·41·43·47 the bottom integer interval starts at 897 and ends at 3426. Joining the two kinds of layers gives [163402789,2216093582]. The target excess 4343419890 is still out of reach. Translating by unused divisors extends the upper endpoint to 4453562540. Backtracking gives 52 distinct proper divisors of 124029244935 with exactly the desired sum. This checks the mechanism in a finite example with explicitly chosen digit sets. It does not test the asymptotic probability or Euler product estimates.
