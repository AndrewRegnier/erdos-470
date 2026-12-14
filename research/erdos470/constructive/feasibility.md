# Constructive feasibility and the persistent-hole obstruction

## A limit on local tests, even at the first abundant product

Fix **any odd deficient M>1**, S=σ(M), any positive integer C,
any ε>0 and any prescribed lower bound for the fresh primes.
There are primitive abundant odd N=Mt with t squarefree, all primes
of t above both that bound and 2M, satisfying

    0 < E = σ(N)−2N < εN,    gcd(t,σ(N))=1,
    E ≡ 2M mod 2M S C σ(t₀),

where t₀ is an initial segment of t with arbitrarily many primes.
The target 2M cannot be represented by distinct proper divisors:
all usable divisors sum to S<2M. Moreover for any fixed J we can
force every target

    2M + j·2M S C σ(t₀),     1 ≤ j ≤ J,

to be missing too. These higher targets exceed σ(Mt₀) and lie
below every subsequent prime. The modulus can thus include the
entire divisor sum of an arbitrarily long actual prefix, even
though the eventual tail may be much larger still.

This is a local feasibility result. It does not assert equality or
even a small absolute error. A method based only on the sign and
relative smallness of E, minimal abundance, coprimality of t with
σ(N), and agreement modulo an arbitrary **fixed** modulus cannot
separate E from the first gap. Neither does discarding holes below
an absolute size cutoff repair the issue. It leaves open tests whose
moduli depend on the later primes, and especially exact divisibility
at the final prime.

### Construction

Take a fixed finite string of successively large primes congruent to
1 modulo 2MSC and all previous primes. Make them large enough to keep
the product Mt₀ deficient, and start above all prime divisors of 2MSC.
Then gcd(t₀,2MSCσ(t₀))=1. Put K=2MSCσ(t₀). Choose a prime r with

    r ≡ −1/t₀ mod K,    r ≡ 1 mod t₀.

These are compatible unit classes. Take r so large that Mt₀r remains
deficient and r exceeds every higher target specified above. Since
t₀≡1 mod 2MC, we have 2MC dividing r+1. Hence K divides
Sσ(t₀)(r+1). If later primes are 1 modulo K, then t≡−1 mod K,
proving the excess congruence. Dirichlet's theorem supplies the
individual prime choices. The choice r≡1 mod t₀ maintains coprimality.

To reach abundance while maintaining coprimality, use successive
disjoint blocks of primes in [X,X²), with X arbitrarily large at
each step. Select primes 1 modulo K and different from −1 modulo
each previously used tail prime l. None of these l divides K.
By the prime number theorem in arithmetic progressions and partial
summation, as X tends to infinity with the previous primes fixed,
the sum of their reciprocals tends to

    log(2)/φ(K) · ∏_l (1−1/(l−1)).

Until abundance, ∏(1+1/l)≤2, so the product here is ≥1/4:
1−1/(l−1)≥(1+1/l)^(-2) for l≥5. Thus each block can supply a
uniform positive reciprocal mass for fixed K.

Within a block, connect p<q when p divides q+1. Each q has at most
one smaller neighbor because two would have product ≥X², whereas
(q+1)/2<X². Greedy two-coloring therefore works. Keep the color
with larger reciprocal sum. Append in increasing order, stopping
at the first abundance. A later prime cannot divide an earlier
prime plus one, so the invariant holds. Without crossing, the
positive mass per block forces the index to diverge, a contradiction.

There is no perfect intermediate product since every fresh prime
is coprime to the divisor sum. At the crossing prime q the index is
less than 2(1+1/q). Deleting any earlier fresh prime decreases the
index even more than deleting q. Deleting one copy of a prime of M
multiplies the index by a fixed factor strictly below one. Start
the whole construction sufficiently far out for each such deletion
to give deficiency and for 2/q<ε. This proves primitivity and the
relative bound. The construction uses no assumption about odd
almost-perfect numbers.

For D=2M−S=h=gcd(2M,S), put b=S/h. The exact target E=2M is
equivalent to bσ(t)=(b+1)(t+1). In particular t≡−1 mod b and
σ(t)≡0 mod b+1 are necessary. Writing t=vq with q the last fresh
prime, the outstanding equality is

    [ (b+1)v − bσ(v) ] q = bσ(v) − (b+1).

The construction above does not control this moving modulus.
For example, wall.py checks a primitive abundant product over 315
with tail 647,661,673,709,733,757,769. Its excess is
19965953064016190070, agreeing with 630 modulo 1935360.
This is a finite illustration of local agreement, not a near witness.

## Quantitative tests

For a deficient m with s=σ(m), d=2m−s, a fresh prime q has excess
s−dq. For p<q fresh the excess is s(p+1)−(dp−s)q. Given a target
0<E<s this requires p>s/d and p<2s/d+1. Thus a second prime
introduces a growing modulus. A wider guaranteed gap s<E<p
instead requires more than d distinct new primes, even allowing
arbitrary exponents. Indeed k primes starting at p have index
strictly below (p+k−1)/(p−1) by telescoping, so d(p−1)<ks.
For two primes this forces d=1. Odd m would then be an odd
almost-perfect square. Conditional on such an m, fresh primes
2s−j and 2s+j give E=s+j² in the gap whenever 0<j and j²+j<s.
This explains why a large gap could be valuable and why such a
base cannot simply be assumed.

For the final row with prefix m, put g=gcd(s,d). Reject g not
dividing E, then set A=(s−E)/g and B=d/g. The raw heuristic is
1/(B log(A/B)). Condition on A modulo each prime r≤31. If exactly
one of A,B is divisible by r, a prime quotient above 31 is impossible.
If neither is divisible multiply by r/(r−1), and if both are divisible
use factor one. This models uniform lifts modulo B times the wheel
and prime density among wheel units. The actual divisibility tests
are deterministic. These weights are heuristic scores, not measured
probabilities or independent trials.

For any fixed positive E the pair score summed over first primes
starting at p₀>s/d and ending by p₀+2J is at most

    (W/φ(W)) E/log(p₀) · [1/f + log(1+2dJ/f)/(2d)],  f=dp₀−s,

where W is the wheel product. Indeed the new gcd must divide E,
and summing over every odd candidate gives the displayed integral
bound. Only an exceptionally small first denominator can evade
the harmonic cost. If 3 divides m and 3 does not divide E, every
fresh linear prime must be 1 modulo 3, forcing E≡s(−1)^k mod 3.
This kills the entire five-prime A job and target 22 in the
five-prime B job.

The initial compiled run took 6.36 seconds wall time. Among
21880201 candidate target rows, 1748400 were at or below the
10²¹ size floor, 6896908 passed size and gcd, 211469 passed the
wheel, and zero gave integer quotients. The score was 1.2894·10⁻⁶.
The smallest recorded positive absolute miss was 5695384 at
target 22. All 12 absolute and fractional records had representable
actual excess, checked independently by interval unions in verify.py.

The 360 selected three-prime-power seeds in expanded.txt took 1.53
seconds. Of 6045037 rows, 1685309 were below or at the floor,
1486783 survived size and gcd and 613680 survived the wheel.
Zero integer completions. The score was 2.7820·10⁻⁵. Grouped by
v₂ of the starting divisor sum, the scores were 7.62·10⁻⁷ at zero,
zero at one, 2.13·10⁻⁸ at two and 2.70·10⁻⁵ above two. The sample
does not support a low-valuation advantage. These are selected
jobs and can overlap earlier runs.

The best score 2.349714·10⁻⁵ came entirely from the prefix
m=3²·7·11³·19·31·73=3605427441 and target 6. Dividing the
two-prime equation by the common factor 6 gives

    (1787p−1201807360)(1787q−1201807360)
       = 1444343078179920133 = 2502719·577109566907.

Both factors on the left must be positive. Neither 1 nor 2502719
is 176 modulo 1787, so there is no completion at any size. replay.py
independently checks the prime factors and enumerates the winning job.

The rough pilots in feasibility.log use holes through 512 and fresh
primes above 512. The nine-base least-prime-5 seed scored 5.90·10⁻¹²
for one prime and 9.79·10⁻¹³ for two. The 19-base least-prime-7
seed scored zero and 1.90·10⁻³⁵ respectively. These figures concern
the generated examples only.

### Replay and scope

Run feasibility.py, jobs.py and expand.py with Python to generate
the pilot output and job lists. Compile close.cpp with C++17 and
-O3, then feed jobs.txt and expanded.txt separately on standard
input. The input lines specify m, s, the strict lower prime limit,
the number of increasing intermediate primes, their ceiling and
the target list terminated by zero. Single and pair closures follow.
The pair's first prime is capped at 2000000, clipping nominal ranges
on 29 and 7 bases respectively. No candidate exceeded the final
64-bit prime limit. The exact size test uses the floor of the forced
quotient. Run verify.py and replay.py with python-flint, and wall.py
with ordinary Python. No Lean verification is claimed.

## Exact small targets and the growing power of two

Take (M,b)=(3,2) or (15,4). Write t=vx with x a final linear prime,
A=bσ(v), d=(b+1)v−A. The equation forces dx=A−(b+1), and in
particular vx+1≡0 modulo the full 2-part of A. The latter test
is a consequence of the former, so multiplying their inverse moduli
as independent probabilities would be incorrect.

Build rough.cpp with clang++ -O3 -std=c++17 and supply rough.txt.
The ordered jobs use b, rank of t, bound for the first rank−2 primes,
and exponent cap for those primes. Their product with powers is capped
at 2^86. The final two primes are linear, the first ≤2000000 and
the last forced. Saturation bounds the next prime. An upper estimate
from the smallest available primes is checked in fixed-point arithmetic
before pruning. Coprimality of t with σ(t) follows since all its
primes exceed b+1. The size floor here is t>10²¹.

Omitting the smaller overlapping boxes (2,8,120), (2,9,80),
(4,13,130), the b=2 jobs had 67848111 rows, 63819284 above the size
floor, 19200988 after local filters and 84773 floor quotients passing
the necessary 2-part test. For b=4 the corresponding counts were
3929685, 3929685, 2181718 and 1. Zero integral completions.
The heuristic scores before the dependent 2-part test were
4.55·10⁻⁵ and 3.84·10⁻¹⁶. The full batch including overlaps took
56.73 seconds. There were 59 and 1 clipped pair ranges respectively
in the retained boxes. No global exclusion follows.

### Passing the valuation test at arbitrary prescribed precision

For any fixed r≥1 and any prescribed modulus, one can get primitive
abundant Mt with exactly r odd exponents in t, gcd(t,σ(Mt))=1,
the target congruence modulo the prescribed modulus, and the exact
equality of 2-adic valuations. The following argument uses the
prime number theorem in short intervals in **fixed reduced residue
classes**, in intervals of length X^θ for θ=.585>7/12, and
Brun–Titchmarsh. These analytic inputs are external assumptions
of the argument here. The finite examples below are independent.

Write the prescribed modulus as a divisor of 2^a H with H odd
divisible by 15 and a>r+6. Choose r−1 arbitrarily large linear
primes 1 modulo 8H and all earlier primes. Keep the index below
the target. Append squares of fresh primes −1 modulo H and all
the initial linear primes. Such primes are 2 modulo 3, hence
cannot divide any other square factor's local sum q²+q+1, whose
prime factors other than 3 are 1 modulo 3. The initial linear
primes also do not divide those sums. By divergence in that
progression we can stop just before crossing. For the current
product v let P=bσ(v)/((b+1)v−bσ(v)). A new square at q crosses
exactly when q²≤P(q+1). Thus the next available prime at the
first crossing is below P+1. Equality of indices is impossible
by coprimality.

Now append any prime square in the same progression with base in
[1.2P,1.3P]. All starting primes can be taken sufficiently large for
this and all later choices. The next P is P(q²+q+1)/(q²−P(q+1)),
more than 4P. Repeat for an arbitrarily long sequence, obtaining
geometric growth. Finally choose a square prime base p in
[P+P^θ,P+2P^θ] in the same progression, also imposing vp²≡9 mod 16.
This is possible since v≡1 mod 8. Replace v by vp². The new
threshold Q is comparable to P^(2−θ).

Choose x in [Q−2Q^θ,Q−Q^θ] with

    x ≡ (A−(b+1))/d mod 2^a,     x ≡ −1 mod H,

where A,d use the new v and d is odd. The odd congruence works
since v≡1 mod H. The identity d(x+1)≡(b+1)(v−1) mod 2^a gives
v₂(x+1)=3. Thus v₂(bσ(t))=v₂(b)+r+2<a, so the valuation on
the other side must agree. The new x is 2 modulo 3 and exceeds
all previous primes. To avoid prior primes dividing x+1, impose
x≡1 modulo all primes in a fixed initial segment of v, leaving
only a geometric sequence of later primes l. For the resulting
fixed modulus W, Brun–Titchmarsh counts at most
O(Q^θ/(φ(W)(l−1)log Q)) forbidden primes for each l≤Q^.2.
Make the reciprocal tail sufficiently small by the initial cut.
The O(log Q) larger primes cost O((1+Q^(θ−.2))log Q) by counting
integers alone. This leaves admissible x by the short interval input.

The relative overshoot is O(Q^(θ−2))=o(P^−2), since
(2−θ)²=2.002225>2. Removing one copy of any earlier prime lowers
the index by a relative amount at least 1/(p²+p+1). Removing x
restores deficiency. This proves primitivity and also exhibits why
small relative errors still leave the exact equation open.

Run tuning.py with python-flint. The six examples at r=1,2,4
satisfy the 32-bit congruence for both targets. Running
`from tuning import solve; solve(2,1,128); solve(4,1,128)`
gives 1516-bit and 1403-bit primitive abundant numbers respectively
satisfying the 128-bit congruence. The script verifies every maximal
proper divisor by its index, and uses the 2-adic test only for these
examples. It does not implement arbitrary odd moduli.

### Pure square tail

If t is an odd square then v₂(t+1)=1 and σ(t) is odd. This excludes
b=4. For b=2, since 3 does not divide t, the equation requires
exactly one factor of 3 in σ(t). Every other prime divisor must
be 1 modulo 4 because it divides a square plus one. Consequently
each local divisor sum is 1 modulo 4, except the one containing
3, which must be 3 modulo 4. Also gcd(t,σ(t))=1.

Run square.py with argument 5 or 6. Four or fewer primes cannot
suffice even by saturating 7,11,13,17. The rank-five run used
3931 nodes and the rank-six run 181021, with no hit or unresolved
box. The largest primes considered were 61 and 3343 respectively.
Each exponent is tested exactly at 2,4,...,20. The final branch
starts at 22 and represents all even exponents from there onward,
multiplying the minimum index by the ratio of the saturated local
index to the minimum. An overshooting minimum cannot return since
the index increases and the required 3(1+1/t)/2 decreases. The
largest possible remaining index uses the smallest available primes.
An open box surviving both endpoint tests would raise an exception.
The tests on fixed local sums only use necessary conditions, and
the minimum of an open exponent is never used as a fixed local
divisor sum for pruning. This is a targeted computational check,
not an extension of the earlier broad six-prime benchmark to all
seven-prime integers.
