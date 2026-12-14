# Where the first strict divisor gap can occur

Write S=σ(m), d=2m−S>0. At a divisor v let u be the sum of all
divisors strictly below v. A strict gap means v−u>d. This includes
every way in which the maximum consecutive difference of divisor
subset sums can exceed d: inserting sorted digits bounds it by the
largest digit minus the sum before it, and each positive such step
persists. All divisors, including m, are allowed in this definition.

## A polynomial bound for the first reciprocal cutoff

Let k be the **least** divisor of m for which

    T_m(k) + 1/k > 2,        T_m(x) = ∑_{e|m, e≤x} 1/e.

This is exactly the strict gap condition at v=m/k, by replacing a
divisor by its complement. Define R to be the least common multiple
of divisors of m through k. Then, for all sufficiently large k,

    R ≤ k^1000.

In particular if m is minimal under divisibility among deficient
integers with a strict gap, m=R. For odd m one can equally take
minimality among odd deficient integers. Indeed R divides m, is
deficient, and has exactly the same truncated reciprocal sums through k.
The bound is independent of rank and exponents. The exponent 1000
is a loose bookkeeping choice. The older elementary truncation only
gives R dividing lcm(1,…,k).

### Proof

Work with R throughout. Write I(n)=σ(n)/n. The reciprocal weight of
divisors of R above k is strictly below 1/k, and I(R)>2−1/k.
For each full prime power p^a of R mark x=p^ceil(a/2). These marks
are distinct, pairwise coprime, at most k, and R≤(∏x)². Removing
a mark from R loses relative index (x−1)/(p^(a+1)−1)≤1/x.
Thus for any product b≤k of selected marks,

    2−I(R/b) < 1/k + 2∑_{x selected} 1/x.

The weight W(b) of divisors above k that are multiples of b satisfies

    W(b) = (I(R/b)−T_{R/b}(k/b))/b
         ≥ 1/k − (1/k + 2∑_{x selected} 1/x)/b.             (1)

Indeed T_{R/b}(k/b)≤T_R(k/b)≤2−b/k, by taking the largest divisor
of R through k/b and using minimality of k. For b=1 use only the
trivial lower bound W(1)≥0 instead of that intermediate T inequality.
Also W(b) and W(c) overlap in weight at most 2/lcm(b,c).

Put L=log k, and start bands at P₀=100L/log L. Below P₀ the sum
of log x is at most P₀ log P₀≤100L for sufficiently large L.
Use bands [P,U) with U=2P until the first endpoint at least L³,
then U=P^(4/3), always using each upper endpoint as the next lower
endpoint. Use only nonempty bands, in **descending** order.

Maintain a product B≤k of selected larger marks, initially 1.
When BU>k and B>1, discard its smallest mark. One discard suffices
because this mark is at least U. There is room for at least one
current mark, including when B=1 and U>k. Among n marks in the
band let j≥1 be the largest number whose product times B can fit
through k. Put

    J=j+P∑_{x selected in B} 1/x ≤ L/log P.

The inequality follows since all factors of a fitting product are
at least P. We show n≤12H where H=j+U∑_{t selected in B} 1/t.

All j-subsets fit. Otherwise, along a path of single exchanges
between a fitting and a nonfitting j-subset, consecutive products
including B would have b≤k<b′ with b′/b≤U/P. The divisor b′ is
not a multiple of b. Its weight plus W(b) exceeds 1/k by (1),
since

    (1/k + 2J/P) U/P < 1.

In the doubling bands J≤L/log P≤P/50 eventually. In the higher
bands P≥L³ and J≤L. Both bounds are uniform.

If n>j take b using the j largest marks **except** the largest y,
that is, ranks 2 through j+1 in descending order, together with B.
Write x for the smallest of the j. Both b and b′=by/x fit. Put
J'=j+x∑_{t selected in B}1/t ≤ H. In each of the two selections
the sum of reciprocals is at most J'/x. If bx>10J'k, then (1)
gives each weight greater than (1−1/b−0.2)/k ≥ 0.79/k for large k,
and their overlap is at most 2/(by)<0.2/k. This contradicts the
tail bound. Thus bx≤10J'k. Every remaining smaller mark z gives
k<bz≤bx by maximality of j. These are distinct divisors, so the
tail bound gives n≤j+1+10J'≤12H. The same conclusion is immediate
when n=j.

Select j fitting marks and multiply B by them. Every discarded mark
comes from the immediately preceding nonempty band because at least
one new mark is selected at each step. Hence the total log weight
discarded is at most ∑ log U≤6L eventually. Indeed the doubling
bands cost O((log L)²) and the higher band sum is at most
(16/3)L by geometric summation. Total selected log weight, including
discards, is thus at most 7L.

Finally ∑ j log U is at most twice the total selected log weight.
A previously selected mark t contributes to the remaining terms of
∑ H log U at most ∑ U log U / t ≤ 2 log t over subsequent bands:
their upper endpoints start at most at t and decrease at least
geometrically by two. Therefore ∑ log x≤100L+12·4·7L=436L.
Doubling this to bound log R proves the claim.

## Consequence for unbounded rank

Under Cramér's prime-gap conjecture, any unbounded sequence of
divisibility-minimal strict-gap odd deficient m with d≤m^(1/1001)
gives infinitely many primitive odd weird numbers. Indeed k→∞
along the sequence, v=m/k≤m^(1−1/1000), and therefore both
vd log²m=o(m) and d² log⁴m=o(m). Apply the two-prime construction
in unbounded195.md. The same conclusion holds when m=R without
minimality. Existence of such a sequence is not proved. In particular
nothing here bounds the deficiency d for all minimal m.

The cutoff bound itself is combinatorial and works in either parity.
The construction needs odd m. For minimal m the separate odd
rigidity conditions of unbounded195.md also follow. At 70 the base 10 has gap equal to deficiency,
and 6071999710 has an abundant proper divisor. Neither example tests
this strict-gap construction.

### A further restriction from each full power

For minimal odd m, fix any p^a exactly dividing it and put C=m/p^a.
By the first-wide-gap argument of unbounded195.md, K=2C−pD(C)>0.
In fact

    2C = pd + K σ(p^a),      p^(a+1) d < 2m.

This follows on substituting d=D(C)−Kσ(p^(a−1)). Replacing p^a
by **any** smaller fresh prime t makes Ct abundant because
t≤p−1<S(C)/D(C). Every larger fresh prime leaves Ct^b deficient
at every positive exponent, by the saturated index bound. If
4|S(C), K is a multiple of twice gcd(2C,S(C)) since the normalized
2C and D(C) are both odd. This last doubling need not hold for
even C.

For p dividing k, v still divides m/p and deleting one p can only
decrease the sum of smaller divisors. Minimality therefore gives
D(m/p)≥v−u. As pD(m/p)=d+S(C)<d+2C, this forces

    p^(a+1) (v−u−d/p) < 2m.

The restrictions isolate allowed primes but do not forbid all of
them at once.

## Exact final-prime geometry

Suppose p is a fresh odd prime and r=dp−S>0. In the p-scaled
layer, sums using only digits smaller than vp weigh at most up.
Consequently (B,C)=(pu+S,pv) is a missing interval for mp if
its endpoints are ordered. Put A=S(p+1). A fresh odd prime q>p
has excess E=A−rq. For the direct certificate B<E<C and E<q,
the exact open window is

    max(p,(A−C)/r,A/(r+1)) < q < (A−B)/r.

Before intersecting with q>p the width is the minimum of

    1+p(v−u−d)/r,   [p(S−(r+1)u)−rS]/[r(r+1)].

A nonpositive width means an empty interval. The first term exceeds
one exactly for v−u>d, including v−u=d+1. At equality it is one.
If v−u<d, then E>S and q>E require r< p since rq=A−E<Sp.
This makes the first width negative. Thus a strict gap is the
threshold for a wide first interval. It is not alone sufficient.
In particular, S≤(r+1)u rules out the direct certificate regardless
of gap width. Under Cramér a sufficient asymptotic condition in the
strict case is (u+d)d log²m=o(m), by replacing v by u+d+1.

Even when E≥q a refinement is possible. Let j<l be consecutive
subset sums of all divisors of mp. Intersect q>p with

    max((A−C)/r,A/(r+l)) < q < (A−B)/(r+j).

Then E<C and E<lq, so any contributing q-layer has coefficient
at most j. The residual would still be in (B,C) since E>B+jq.
This certifies weirdness, though now primitivity needs a separate
check. For j>0 one needs r(C−B)>j(A−C), which need not hold.

## Desktop test of the bases

Each grid uses a fixed core, then four distinct primes from each
of two disjoint 130-prime pools. The pools alternate eligible primes
in increasing order. The initial powers, greedy core extension counts
and exact eligibility rule are in gap198.c. The tested jump and its
smallest positive deficiency permitted by the local conditions are
given below. Other jumps are outside the search claim.

| Fixed core before eight new primes | (u,v) | required d | least positive d found | mod-60 adjusted proxy |
|---|---|---:|---:|---:|
| 3·11·13·17·19·23 | (4,11) | 6 | 3795282280266 | 1.39e−12 |
| 75·13·37·43·61·67·97 | (9,13) | 2 | 8847494716746897958226 | 2.31e−21 |
| 81·7·19·31·43·67·73 | (4,7) | 2 | 143614121196941741774 | 2.04e−19 |
| 183627828090535819133247290725 | (1,5) | 2 | 2405903204620528933282703986918586058974 | 5.62e−39 |

Every tested σ(m) is divisible by four, so d≡2 mod 4. The first
core also forces 3|d. No tested jump admitted a qualifying base.
There were 129024154854400 pairs per grid, 516096619417600 total.
The four processes ran in parallel on desktop Ubuntu WSL for 12.55
seconds wall time. Use GCC 15 with -O3 -std=c23 and assertions on,
then run the binary with arguments 0 through 3 separately.

For the fixed core c and halves x,y, deficiency divided by y equals
2cx−σ(c)σ(x)I(y). Sorting by decreasing index permits a monotone
scan to the first strictly deficient pair for each x. Once the scaled
deficiency times the minimum right denominator reaches the larger of
the running minimum and the gap width, later pairs cannot improve the
minimum or qualify. Each half sum and product is at most 10000⁴.
Sorting uses 128-bit cross-products. Even the stopping comparison
uses fewer than 280 bits since c<2^110, so 320-bit integer arithmetic
suffices. The floating-point sums are diagnostic only.

The raw score sums L/(4cxy) over |d|≤2cxy/L, modelling each pair
as uniform on its own symmetric band. The two widths L=10⁵ and
10⁶ agree to within 0.1 percent in each grid. For the tighter band
the table multiplies this by 60 times the exact fraction of *all*
pairs meeting the target residue modulo 60. The fraction is computed
by dynamic programming on products and divisor sums modulo 60.
This extrapolation assumes residue frequencies transfer to the narrow
band and ignores higher local correlations. It is neither an exact
probability nor an upper bound on other constructions.

check198.py recomputes the four minimizing pairs and modular counts.
Its direct comparison with small198.log uses every tenth prime of
each pool, starting at position zero, instead of all 130. The reduced
binary uses n=13, N=715, still generates all 260 pool entries but
stores only positions 0 and 1 modulo 20, indexed by their quotient
by 20. Deficiency counts and minima matched on 2,044,900 pairs.
No full second traversal or formal verification is claimed.
