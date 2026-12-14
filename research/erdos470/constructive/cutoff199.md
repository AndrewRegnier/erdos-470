# Packing at a missing excess and the arithmetic of the first cutoff

Ordinary proofs for review. These results neither settle Erdős 470(i)
nor assert publication priority. Write I(n)=σ(n)/n, D(n)=2n−σ(n),
and T_n(x)=∑_{t|n,t≤x}1/t. The digit set includes all divisors unless
otherwise stated. A step at v|n has width v minus the sum of the
digits below v. Positive steps persist as consecutive subset-sum
gaps. Inserting the digits in order, the maximum gap is the largest
step, because each insertion gives the union of a set and its translate.

## One packing bound for two different cutoffs

Let k be the least divisor with T_n(k)+1/k reaching a threshold M,
using either ≥ throughout or > throughout. Set R=lcm{t|n:t≤k}.
Assume I(R)≤M and I(R)→2 along the sequence as k→∞. Then

    R ≤ k^(6+o(1)).

This improves the elementary exponent 1000 in packing198.md. It
applies to deficient strict gaps with M=2 and strict inequality,
since the step at v=n/k exceeds D(n) precisely when T_n(k)+1/k>2.
For a divisibility-minimal deficient example R=n. Here and below
minimality means that no proper divisor has a strict gap.

Here is an application **without assuming any strict gap**. Let N
be primitive odd weird, with every proper divisor deficient, and
E=σ(N)−2N. Let δ≥2 be the width of the gap containing E among
proper-divisor subset sums. Use M=I(N)+δ/N and ≥. Some proper digit
has step at least δ, so k exists. It selects the largest such digit
v=N/k, as T_N(k)+1/k=I(N)+(v−u)/N for lower-digit total u.
Here δ/N≤1/k and I(N)→2: deleting one copy of the prime with
largest full power Q gives E<σ(N/Q)<2N/Q. Thus I(R)→2 too.

* If R=N, then δ≤v≤N^(5/6+o(1)).
* Otherwise R is a proper deficient divisor with a strict gap of
  width at least D(R)+(E+δ)R/N at R/k. In particular k(E+δ)≤N.
  Indeed T_R(k)=T_N(k) and multiplying T_R(k)+1/k−2 by R gives
  the step minus D(R). The bound on E+δ follows from D(R)>0.

There is always **some** step of width ≥δ with u<E. If the first
proper digit above E has preceding total below E, it straddles E
and the endpoints are attainable. Otherwise the digits ≤E already
have total greater than E, and their gap containing E has width ≥δ.
Apply the maximum-step formula to them. The latter argument also
covers absence of any larger digit. For this localized step T_N(k)>2,
so its truncated lcm must be N by primitivity. It may not be the first
step of width ≥δ. Applying the bound to this later k without checking
the earlier thresholds would be unjustified. This is the remaining
obstacle to a direct unconditional bound on δ by this proof.

### Proof of the exponent

The reciprocal mass of divisors of R above k is at most 1/k−(M−I(R)).
For b|R, 1<b≤k, the portion of that mass on multiples of b is

    W(b) = [I(R/b)−T_{R/b}(k/b)]/b ≥ 1/k−[M−I(R/b)]/b.

Indeed use the last divisor through k/b in the earlier threshold
inequality. Consequently the mass **outside** those multiples is
at most [I(R)−I(R/b)]/b. Mark each p^a exactly dividing R by
x=p^ceil(a/2). Distinct marks are coprime and ≤k. Removing x loses
relative index (x−1)/(p^(a+1)−1)≤1/x. For a product b of marks
the available outside mass is therefore at most

    I(R) ∑_{x selected in b} 1/x  / b.                       (1)

Let L=log k.

### A descending selection

Fix 0<ε<1 and process the largest remaining mark x while x>k^ε.
Maintain the product B of the marks accepted so far, with Bx≤k.
If B times all remaining marks fits, accept them all. If it fits
after omitting x, omit x and accept the rest. In the latter case
the total remaining log cost, including x, is at most 2 log(k/B).
Otherwise write y,z,w for the next marks in descending order,
padding with 1 when absent. Use these rules in order:

* If Bxy≤k, accept x.
* If Byz≤k, omit x and accept y.
* Otherwise omit x,y and accept z.

Each acceptance retains room for the next mark. The assertion
Bzw≤k needed in the third rule is proved below. At every decision
all factors already in B are at least x, so their number is at most
1/ε. Constants in this part may depend on ε.

In the second rule take the first product c exceeding k formed
from B by adding y,z,… in order. It exists by the earlier stopping
test, and c≤ky. It is not a multiple of Bx. Comparing 1/c with
(1) gives Bx²≤O(ky), hence x≤O(y²) since Bxy>k. In the third
rule the same comparison with c=Byz gives x²≤O(yz), so all three
marks are comparable. In either case the log cost of omissions is
at most twice the log cost accepted plus O(1).

To verify the third rule suppose Bzw>k. Comparison with (1) gives
x²≤O(zw), so y,z,w are all comparable to x. Write b=Bx. For each
mark t in b with t≤x k^(ε/2), and each pair i,j from y,z,w, the
divisor bij/t exceeds k. Indeed Bij>k. If bij/t≤k, then Bij is
a divisor above k not divisible by bij/t, with ratio t/x≤k^(ε/2)
to it (t=x needs no argument). Applying (1) to bij/t gives a
contradiction, since all its factors are ≫k^ε and their count
is bounded. All these replacement products are distinct and are
not multiples of b. Each has reciprocal at least 1/(bt). The
marks t considered account for 1−o(1) of the reciprocal sum of
marks in b since that sum includes 1/x. Thus (1) implies
3(1−o(1))≤I(R), impossible.

The descending procedure has boundedly many decisions for fixed ε.
Each nonterminal acceptance has log weight at least εL/2−O(1).
If it terminates by fitting all or all but one remaining mark,
total mark weight is at most 3L+O(1). Otherwise let B₀ be its
last product. All remaining marks are ≤k^ε. We show their total
log weight is at most log(k/B₀)+O(√ε L)+o(L), with absolute
constant in the O term.

### Small marks

Fix c=3/2. Start U at the largest remaining mark, at most k^ε.
All marks in B₀ are larger. Use descending bands (P,U] with
P=U^(1/c) until the next lower
endpoint would be below L^(3/(2−c)). Continue with halving bands
down through 1000 L/log L, stopping just before going below that
quantity. The unprocessed marks have total log weight o(L) by
the elementary Chebyshev prime bound, since they have distinct
prime bases and are at most 2000 L/log L.

Start B at B₀. For each nonempty band with largest mark x, discard
the smallest previously selected mark if Bx>k. No discard is needed
in the first nonempty band by the maintained invariant. Later one
discard suffices since previous marks exceed U. Take the largest
number j≥1 of current marks whose product times B fits through k.
In fact **every** j-subset fits. Otherwise on a path
of single exchanges there are products b≤k<b′ with b′/b≤U/P
and b not dividing b′. Its term 1/b′ contradicts (1) since

    I(R) (L/log P) U/P² < 1

uniformly for large k by the choice of cutoffs.

Select the j largest current marks x_i. Write b=B∏x_i and let r
be the number of unselected current marks. For each i and each
pair z,z′ of unselected marks, the product bzz′/x_i exceeds k
by maximality of j. These divisors are all distinct and none is
divisible by b. Each weighs at least 1/(b x_i) since z,z′≤x_i.
With A=∑1/x_i, (1) gives

    binom(r,2) A ≤ I(R) (A + ∑_{t selected in B} 1/t).        (2)

As A≥j/U and prior marks exceed U, r=O(√(L/log U)) uniformly.
Replace B by b. At most one mark from any band is later discarded
since every nonempty band adds a fresh mark. Hence the total log
weight ever selected is at most L plus the sum of log U over all
nonempty bands. The latter is ≤cεL/(c−1)+o(L). Halving bands cost
O((log L)²) here and O(√L (log L)^(3/2)) in unselected weight.
The geometric bands cost O(√ε L) in unselected log weight by
(2) and geometric summation starting at log U≤εL. The discards
cost O(εL)+o(L). This proves the bound for small marks.
Combining both stages gives total log weight at most
3L+O(√ε L)+o(L). Letting ε decrease to zero and using R≤(∏x)²
proves the claimed exponent six.

As a corollary, under Cramér, the construction of unbounded195.md
works on any unbounded sequence of minimal odd strict-gap bases
with D(m)≤m^(1/6−ε) for fixed ε>0. The size inequalities follow
from v=m/k and k≥m^(1/6−o(1)). Existence of such bases is open.
An individual finite base does not guarantee any prime hit.

## Odd obstruction: one and two primes in the cutoff

Now m is odd deficient, minimal under divisibility with a strict gap.
Let k be the first strict cutoff and v=m/k. Then R=m and k>1.
The following restrictions concern the factorization of k, not of m:

1. k cannot be a prime power.
2. Only finitely many such m have ω(k)=2. This argument does not
   enumerate the possible bounded exceptions.

Every proper divisor C>1 of m has maximum gap D(C), since the
last digit gives this gap and strict gaps are forbidden there.
Its gap at the least prime is at least two, so D(C)≥2. This is
specific to odd numbers. In particular no even power-of-two core
satisfies that lower bound. For 2^a the reciprocal threshold at
powers of two is equality, not strict violation. The even weird
70 has the isolated gap with G(10)=D(10)=2, and 6071999710 contains
70, so neither is a primitive odd example of this argument.

Put δ=2−I(v) in this section. In units of 1/k, the tail above k
has mass below 1. Multiples of k consume I(v)−1, leaving less than
δ. Thus if s|k, t|v, s<t and s does not divide t, the divisor
kt/s spends s/t from this remaining budget. Sum these charges
whenever the resulting divisors are distinct.

Let p be the smallest prime of k and v′ the p-free part of v.
Let V be the lcm of v′ divisors ≤p. Then

    ∑_{t|v′, t>p} 1/t < δ/p,       I(V) ≥ T_{v′}(p) > I(v′)−δ/p.    (3)

This uses s=p. Also I(m)>2−1/k and submultiplicativity give
I(v′)≥I(m)∏_{r|k, r prime}(1−1/r), since m/v′ is supported on k.

### A small-divisor observation

Whenever δ<3/p and p≥11, V>p would imply T_{v′}(p)≤1+6/p.
Indeed the least divisor u of V above p is composite because all
prime powers of V are ≤p. By (3), u>p²/3, hence every prime factor
of u exceeds p/3 by minimality. Any prime factor of V at most p/3
would pair with a prime factor of u to give a divisor in (p,p²/3],
a contradiction. Thus every prime of V exceeds p/3. Three distinct
primes would give three distinct pair products above p and below p²,
contradicting (3). No product of two factors in this range fits
under p, proving the observation.

### Prime powers

Suppose k=p^a. Then p does not divide v, as each exact power of m
is ≤k. We have

    δ < (2k+p−3)/(pk−1) ≤ 3/p.

For a=1, p=3,5,7, the number m divides respectively 3,15,105,
whose indices fall short of 2−1/p. For p≥11, V=v. If v>p, the
observation contradicts T_v(p)>2−3/p from (3) and the sharper
δ<3/(p+1). If v<p, the step at v is D(v), and D(m)<D(v) implies
pD(v)<2v. This forces D(v)=1 and the step cannot exceed D(m)≥1.

For a≥2, δ<(2p²+p−3)/(p³−1)≤2/p+1/p². For p=3,5,7 the
lower bound 2−(1+1/p)(2p²+p−3)/(p³−1) on T_v(p) exceeds the
respective upper bounds 1,4/3,23/15. For p≥11, T_v(p)>2−2/(p−2)
by (3). The observation rules out V>p. Otherwise V≤p−2 by
oddness and coprimality, and I(V)≤2−2/V since V>1. Contradiction.

### Two primes

Assume an infinite sequence with k=p^a q^b, p<q prime. Pass to
subsequences as needed. Necessarily k tends to infinity because
R=m divides lcm(1,…,k). If p,q are bounded, consecutive divisor
ratios of k are at most q: from any divisor below k one may multiply
by a missing prime factor. For each prime t|m outside k, take s
the preceding divisor of k. The distinct charges s/t≥1/q force
bounded rank. Bounded-rank odd deficient numbers cannot have index
tending to two: passing to a subsequence, fixed powers give a part
B, diverging bases contribute limiting index one, and fixed bases
with diverging powers give a set P satisfying

    σ(B) ∏_{r in P}r = 2B ∏_{r in P}(r−1).

The largest prime of P cannot divide the right side, or if P is
empty B is perfect, also impossible. When p is fixed and q diverges,
I(v′)≥2−2/p−o(1) and δ≤2/p+o(1). Thus T_{v′}(p) exceeds
2−(1+1/p)(2p²+p−3)/(p³−1) eventually, and the a≥2 prime-power
argument applies verbatim from this lower bound.

It remains to treat p tending to infinity. In this case

    δ<4/p,       T_{v′}(p)>2−4/p.

For the second inequality use (3) with
I(v′)>(2−1/(pq))(1−1/p)(1−1/q) and subtract 4/p².
The resulting expression is minimized at q=p+2 and equals
2−4/p+(1+o(1))/p² there.

We claim V≤p. Otherwise the least divisor u above p exceeds p²/4,
and all its prime factors exceed p/4. No divisor of V lies in
(4,p/4], since pairing it with a prime of u violates (3).
Thus the part supported on primes ≤4 is at most 4 for large p
(take the first product above 4). There are boundedly many primes
above p/4 since each distinct pair contributes at least 1/p² in
(3). Consequently I(V) stays bounded away from two, impossible.
Therefore p/2<V≤p−2 and D(V) is 2 or 3. No higher power of a
prime of V occurs in v: its first omitted power would exceed p²/4,
requiring a prime above p/4 in V, impossible since V divided by
that prime is ≤4 and I(V) tends to two.

Write m=V p^A q^B U with the primes of U above p and different
from q. From the terms t=xy in (3), x|V, y|U, y>1, we get
I(V)(I(U)−1)<4/p². If q/p tends to infinity we can replace 4
by 2+o(1) since δ≤2/p+o(1/p). Now

    I(V)p/(p−1) ≤ 2−2(p−V)/(V(p−1)) ≤ 2−4/p².

Multiplying by I(U)≤1+(1+o(1))/p² and q/(q−1), and recalling
I(m)>2−1/(pq), forces q=O(p²). This bound also holds along
subsequences of bounded q/p.

For any t|v coprime to V there is no divisor s of k strictly between
t and Vt. Indeed consecutive divisors a<b of V have b≤a(a+1)/2+3
by the gap bound G(V)≤3. Combining this with b≤V gives b/a=O(√p).
For the first x|V above s/t we would therefore have tx/s=O(√p).
But s does not divide tx since gcd(s,V)=1 and t<s. The charge
s/(tx)<δ<4/p is impossible.

Now if r is a prime of U, let l<r<z be consecutive divisors of k.
They exist since r≤k. Their ratio is O(p): the p-power lists
scaled by successive q powers have internal ratio p and between
disjoint lists the ratio is q/p^a. A charge with t=r gives
r/l>p/4, while the preceding paragraph gives z/r≥V>p/2,
a contradiction. Hence U=1.

Saturation now gives

    2−I(m) ≥ 2[(p−V)q−V(p−1)]/[V(p−1)(q−1)].

Since 2−I(m)<1/(pq), this implies q<V[(p−1)+(p−1)/(2p)]/(p−V)
and in particular q<pV/2. If q|v the distinct charges with
s=p and t=qx for x|V give p I(V)/q<δ, impossible because
p I(V)/q>2I(V)/V>4/p. If p|v, take t=p and s=q in the
forbidden interval (t,Vt). Thus v=V.

Finally the step at V is D(V) since all other primes exceed V.
If D(V)=2 then V is nonsquare, m is nonsquare, and d=D(m) is
positive even. If D(V)=3, the least prime of V is at most four
by its gap bound, so 3|V and 3|σ(V), whence 3|d. Both cases
contradict D(V)>d. This proves finiteness, not an explicit upper
bound on the largest possible two-prime cutoff.

## Finite check on the desktop

The Ubuntu WSL run of cutoff199.cpp used GCC with -O3 -std=c++17
-fopenmp and OMP_NUM_THREADS=12. The final traversal through 8000
visited 3,212,148,852 prefixes in 624.49 seconds elapsed (3107.61
user CPU seconds). No equality or violation occurred. This proves
the strict inequality T_m(k)+1/k<2 for every odd deficient m and
every divisor 1<k≤8000, conditional on this computation. There is no
bound on m. At 1000 and 3000 the visit counts agree with the separate
earlier Python rounded traversal. The larger cutoffs have no full
independent replay.

For reproducibility, run the executable separately with arguments
1000, 3000, 5000 and 8000. For a given K, truncate each prime power
to its largest power ≤K, discarding primes >K. This preserves all
digits through K and deficiency. Traverse the retained powers in
increasing prime order. At n retain a lower bound on I(n) in units
of 10⁻¹⁸ by rounding down at each multiplication. Stop at a power
when that lower bound reaches two. All reciprocal terms round up.
For a new prime at least p, the added truncated mass is at most

    T_n(K/p) · (2/I(n)−1),

because the new coprime multiplier has index below 2/I(n), and
each nonunit multiplier divisor is at least p. Thus we can stop
the prime loop if even the upper bound on T_n(K)+1/p plus this
quantity is below two. Previously tested k<p cannot change.
The first two prime selections are split into parallel jobs with
the same test. This pruning is for finding violations, not for
optimizing the smallest positive slack.

All totals fit the declared types. At each retained node the index
rounding error in scale units is bounded by the number of
powers times the true index, since each error propagates through
a subproduct at most the full index. Hence I(n)<2/(1−K/10^18).
Even adding one further odd prime power multiplies by at most 3/2.
The 64-bit unsigned totals remain below 5·10^18, and cross-products
are below 10^38 in unsigned 128-bit arithmetic.

The following are the least rounded slacks encountered among visited
nodes, evaluated exactly afterward. None is a qualifying R. Thus
there is no empirical growth curve for genuine strict-gap examples.

| K | visited prefixes | truncated R | k | exact 2−T(k)−1/k | log R/log k |
|---:|---:|---:|---:|---:|---:|
|1000|93745|33705|963|44/33705|1.517514|
|3000|10513391|449295|2723|233/449295|1.645547|
|5000|148745334|449295|4279|188/449295|1.556596|
|8000|3212148852|78730155|6879|20737/78730155|2.057613|

The script check199.py checks source hashes, the reported prefixes,
their exact slacks and the absence of flagged nodes in the logs.
