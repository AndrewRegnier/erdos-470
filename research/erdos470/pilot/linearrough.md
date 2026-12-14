# Linear absolute excess near the least possible size of a rough weird number

Let B grow, fix ε>0 and let N be weird with all prime factors at least B and every proper divisor deficient. This includes a least odd weird number if it meets the size and roughness hypotheses. Write E=σ(N)−2N. There is an absolute constant C such that, for sufficiently large B depending on ε,

* if log N ≤ (3−ε)B², then **0<E≤CB**,
* if log N ≤ (4−ε)B², then **E≤CB or E/N≤exp(−(2−o(1))B²)**.

In the second statement an exception to E≤CB requires N=mqr with distinct primes q<r, q≫m/B, log m≥(1−o(1))B², and even deficiency 2≤2m−σ(m)≪B. There is no fixed bound on the number or exponents of the primes in m. All logs are natural. **Without any minimality or primitivity hypothesis**, log N ≤ (2−ε)B² still implies E≤CB, since no insertion can fail in that range. If log N ≤ (1+o(1))B² then E≤(3+o(1))B by the [three-prime argument](roughthree.md). These are ordinary asymptotic arguments and no effective starting B is claimed.

The scale matters. Abundance already implies log rad N≥(1−o(1))B², as shown below. The [unrestricted rough bound](rougherror.md) controls the *relative* excess without the size hypothesis. Neither bound excludes excess two.

## A linear radius for the prime digits

Take any set of at least cB/log B primes in [B,8B], c>0 fixed. Their subset sums contain [R,S−R], where S is their sum and R=O_c(B) is a positive integer.

Use only the smaller half in value for the construction, setting aside a further third of this half for residues. In the rest let a(n) count unordered pairs of distinct primes of sum n. We have

    ∑ a(n) ≫_c B²/log² B,     ∑ a(n)² ≪ B³/log⁴ B.

Here is a sieve justification of the second bound. For n≤16B the pair count is at most the number of x in [B,8B] avoiding the classes 0,n modulo each odd prime l≤z=B^(1/10), with ν(l)=1 or 2 forbidden classes. Apply the elementary [Selberg square and product estimate](../split_tail_sieve.md) with local density ν(l)/l. Its proof by expanding the square uses only the CRT counts for these classes. The product truncation at z keeps at least half the product over l≤z^η for a sufficiently small fixed η, giving

    a(n) ≪ (B/log² B) ∏_{odd l|n prime} (1+1/(l−2)) + z⁴.

Indeed the generic product of 1−2/l through z^η is O(1/log² B) by Mertens, with the indicated correction when l|n. The squared correction has bounded mean by expanding over squarefree divisors, since each local increment is O(1/l) and multiples of l have density at most 1/l in an initial integer interval. This proves the estimate.

Hence ≫_c B distinct integers n have a(n)≥c'B/log² B for a small fixed c'>0, by discarding the unpopular values and using Cauchy–Schwarz. Call this set A, with minimum a and diameter d≍_c B. Put g=gcd{n−a:n∈A}, so g=O_c(1). The image U of A−a modulo d generates the subgroup of multiples of g and has cardinality ≫_c d. By Kneser's addition theorem a bounded number k=O_c(1) of positive summands from U covers that subgroup. Indeed if kU has stabilizer H and does not fill the subgroup then |U+H|≥2|H|, so |kU|≥k|U+H|−(k−1)|H|≥k|U|/2, impossible for large enough k.

Choose a constant integer L≥k such that (L−k)d≥8B(g−1)+10B, rounding up as necessary. The bounds on k, g and B/d allow L to depend only on c. Using k summands then padding by L copies of either endpoint, the sums of k+L members of A contain (k+L)a plus every multiple of g from kd through Ld. Each residue first has a representative between 0 and kd, and padding adds any of 0,d,…,Ld. Repeated pair sums are allowed because for each n all its pairs are mutually disjoint and we can avoid the bounded number of primes already used. Select g−1 reserved primes. Their subset sums meet all residues modulo g since adjoining a unit strictly grows a nonempty proper set of residues by union with its translate. Their total is at most 8B(g−1). Taking L large enough therefore gives an ordinary integer interval of length at least 10B with lower endpoint R=O_c(B). Append every prime from the larger half as an optional weight. Each fits the current length. The upper endpoint now exceeds S/2, so reflection in S gives the asserted interval.

## Coverage through the polynomial primes

Let C₀ contain the full powers of primes of N up to B³, let I=σ/n denote abundancy, and let T(n)=σ(n)−n. Primes above B³ cost O(1/(B log B)) in log index because log N≤4B². Thus I(C₀)≥2−o(1/log B). For fixed positive constants a,b the saturated product from aB to bB² equals log(bB²)/log(aB)+o(1/log B), by the prime number theorem with classical error and partial summation.

It follows that log rad C₀≥(1−o(1))B². Otherwise for some fixed η>0 the log cost would be below that of all primes in [B,(1−η)B²], whose saturated index is smaller than 2 by a constant times 1/log B. Taking the smallest primes maximizes the saturated index at a given log budget. Similarly all primes above 8B cost at most the saturated index of [8B,5B²], since their log budget is at most 4B². This forces ≫B/log B distinct primes in [B,8B]. Further, the log-index cost above 5B² is O(1/log B). Thus the primes of N in [B^1.1,B^1.2] must supply at least log(1.2/1.1)−o(1) in log index, since all of [B,5B²] supplies log 2+o(1). In particular there are ≫B^1.1 such primes.

Take M the full powers from [B,8B]. Start with the preceding prime interval of radius R=O(B). Append the primes of the auxiliary range [B^1.1,B^1.2] individually. The initial length ≫B²/log B suffices, and the new length ≫B^2.2 exceeds (8B)². Append all other proper M divisors, including 1, in increasing order. For t>(8B)² the [earlier-divisor replacement argument](../rough_pair_digits.md) applies directly. If half the band primes have spare exponent in t, delete three factors and insert two spare primes in ≫(B/log B)² ways. Otherwise append a spare prime and delete two distinct full ones in ≫(B/log B)² ways. These are distinct smaller divisors of size ≫t/B. Their total exceeds 2t eventually, so the radius loss 2R is harmless. This also bounds the maximum gap of subset sums of the proper M divisors excluding 1 by O(B²), by comparing each weight to the sum of all smaller ones.

Put V=C₀/M. For each divisor v>1 of V in increasing order insert the proper M digits excluding 1, scaled by v. The available interval length already exceeds v times their gap. In fact for p|v the preceding scale v/p contributes (T(M)−1)v/p to the total, p≤B³ and T(M)≫M/log B, with log M≫B. The possible overlap with auxiliary digits was avoided by excluding 1. Translates therefore join, preserving R. Add the still unused v digits from V, then M times each proper divisor of V. Their sizes are at most max(V,C₀/B), while the available length is ≫C₀/log B. This gives all proper C₀ digits with interval [R,T(C₀)−R].

## The first failed insertion

From m=C₀ append remaining primes in increasing order with full powers. For a fresh q write W=T(m)−2R+1. While W≥q(R+1), lift the proper m digits through every power of q. Their maximum gap is at most R+1 by central coverage and reflection. Scales join as above, using the immediately preceding scale. The missing weights m q^i below the new number fit after these lifts since T(m)≥0.9m. Radius R persists. If no insertion fails then E<R, since T(N)−E=N>R and a representation of E complements to one of N.

Otherwise the first failing q satisfies q≫m/B. As log m≥(1−o(1))B², at most two primes counted with multiplicity remain under the bound (4−ε)B², and at most one under (3−ε)B². Put s=σ(m), D=2m−s>0, T=m−D. Saturating at most two primes gives Dq<4m by Bernoulli, so D=O(B). Odd D would make m a square and log m≥2 log rad C₀≥(2−o(1))B², impossible since q≫m/B. Thus D≥2 is even.

For N=mq one has E=s−Dq. The full m digits cover [R,T−R] and [m+R,s−R]. If E≥R is missed then E=m+O(B) and q≤m/2+O(B). Consequently E−q lies in [R,T−R], giving a representation by adding q, impossible.

For N=mq² let H=Dq−s>0 by deficiency of mq. Then E=s−qH. The case D=2 gives q>m−1 and H≥2, impossible. Otherwise positivity gives H<s/q<D, so Dq=s+H<2m and q<2m/D≤m/2. The same two intervals and subtraction of q apply.

## Two distinct remaining primes

Let N=mqr with q<r. Then r≤m^(2−ε/2) eventually by the log bound and q≫m/B, so rB=o(mq). We show E=O(rB). Write

    E=s(q+1)−(Dq−s)r,    Dq−s>0.

If q≤T−2R+1, the proper m intervals at scales 1 and q join to cover [R(1+q),(T−R)(1+q)]. Its length is asymptotic to mq. Add all m divisors scaled by r. Their unscaled gap is O(B) by the two intervals above, so the translates join. The upper endpoint exceeds s(q+1)>E. Thus E<R(1+q).

For q>T−2R+1, if D≥4 or q≥s−2R, then 4m−Dq=O(B) by Dq<4m and D=O(B) (when D≥4 the lower bound q≥m−O(B) forces D≤4 eventually). Hence

    E ≤ s(q+1)−(Dq−s)q = (2s−Dq)q+s = O(Bq).

Only D=2 and m≤q<s−2R remain, since q> s/D=m−1. The interval [R,s−R] covers every residue modulo q since q<s−2R. Deleting its central gap of D+2R−1 integers, the two unscaled full m intervals miss at most K=D+2R+3 residues. For every consecutive block [j,j+K] in either interval, the K+1 distinct shifts r(j+i) modulo q ensure that every integer has the residue of some such shift plus a full m digit. The full digit is between 0 and s≤2q, so adding q times a proper m sum covers

    [(j+K)r+(R+2)q, jr+(T−R)q].

The three scales are disjoint. As j runs through all possible starts, even the break between intervals costs only O(B) steps. The intervals overlap since Br=o(mq). Their union starts at O(Br) and ends at (s−O(B))r+(T−R)q>s(q+1). Thus E=O(Br) also here.

Dividing by mqr gives E/N≪B/(mq)≤exp(−(2−o(1))B²). This proves both statements.

## Finite controls

[linearrough.py](linearrough.py) computes exact subset sums on five prime bands [B,8B], and checks the cyclic sumset for the popular pair sums in each. At B=1024 the radius is 3130. On 228 synthetic two-prime examples it checks the residue and interval statements for 59,916 consecutive blocks by exact bitsets and translations. The examples use the stipulated intervals, with no assumption of actual weird numbers realizing them. These finite controls do not certify asymptotic estimates. [Output](linearrough.log)
