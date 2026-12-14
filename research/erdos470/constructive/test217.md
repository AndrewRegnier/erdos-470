# Run 217 — The single exceptional prime in the squarefree short fringe

Let N be squarefree odd with least and greatest prime factors P,Q
and 0<E=σ(N)−2N<Q. Put C=N/Q and D(t)=2t−σ(t).
A floor passes at p if for U=N/p we have D(U)>0 and
⌊2U/D(U)⌋=p+1. Merely having an even floor is weaker.

**Every p<Q passes. All primes pass if and only if E<D(C),
equivalently Q(Q+2)E<2N.** This needs no asymptotic hypothesis.
There are examples on both sides, including at equality.

## Proof

No odd squarefree integer is perfect. For a nonunit the largest
prime cannot divide any prime factor plus one, since the primes
are odd. Thus it cannot divide σ. If C were abundant then
E=Q(σ(C)−2C)+σ(C)>Q. Hence C is deficient. Removing Q costs
the least index among all single deletions, so N is primitive.
For any p the identity

    2U = (p+1)D(U) + E

shows that the floor passes precisely when E<D(U), equivalently
(p+2)E<2U. The simultaneous size test reduces to its largest
prime because p(p+2) is increasing.

For p<Q let M=N/(pQ). Two odd primes alone cannot be abundant
since (4/3)(6/5)<2. Thus M>1 and D(M) is even and positive,
so I(M)≤2−2/M. If p≥2M−1 then

    I(N) < (2−2/M)(2M/(2M−1))² < 2,

as 4M(M−1)<(2M−1)². Consequently p+2≤2M and
(p+2)E<2MQ=2U. Only the largest prime can fail.

For example N=442365=3·5·7·11·383 has E=D(1155)=6, so the
largest floor is 385. Conversely N=724239285=3·5·7·11·619·1013
has E=150<D(C)=1410. Every floor passes and 150=1+5+21+33+35+55.
The example N=77967015, Q=1409, E=690, D(C)=78 has even largest
floor 1418 yet fails the equality.

## How expensive is the exceptional case?

For P tending to infinity, necessarily log C≥(1−o(1))P².
Indeed I(C)>2Q/(Q+1)≥2−O(1/P). Among products of any given
number of primes ≥P, the initial consecutive primes have the
greatest index and smallest product. For every fixed 0<b<1 the
product over all primes from P through bP² has index
2+log b/log P+o(1/log P), too small. Here we use partial summation
and the classical prime number theorem with zero-free-region error
as in [Run 214](cubes214.md). The log product is (b+o(1))P².
Let b increase to one. Failure at Q implies 2C≤(Q+2)E<Q(Q+2),
forcing log Q≥(1/2−o(1))P².

A stronger bound holds with the [Run 215](cubes215.md) shifted-prime
input. Suppose also E≤exp(P^(1+η)) for sufficiently small fixed η>0.
Take X=P for ordinary abundance, or X=max(P,E) if N is weird. Then
for absolute c,δ>0,

    ∑_{t|C prime, t>X^(2+c)} 1/t ≥ δ,
    log C ≫ X^(2+c) log X.

In particular failure at Q requires log Q ≫ X^(2+c) log X.
These quantitative prime-size conclusions require the extra small-E
hypothesis, except for the earlier bound with constant 1/2.

For X=P, apply the weighted edge inequality of [Run 215](cubes215.md)
to C. The collision term is at most

    W ≤ log E / (P^1.045 log(P^1.045)) = o(1),

because gcd(C,σ(C)) divides E, and we can choose η<0.045. Let U
be the reciprocal mass of primes missing from C in [X,X²]. Since
all exponents are one, the edge inequality κ≤(1+C₀)U+C₀W implies
U≥μ>0 for an absolute μ. For X=E>P in the weird case apply the
same argument to the part of C supported on primes >E. It has
no collisions at all. As in [Run 216](run216.md), the discarded
primes ≤E contribute at most log(1+η)+o(1) to log I(C), by the
missing-value bound and Mertens. In either case

    log 2−o(1) ≤ log I(C)
       ≤ log(1+η)+log(2+c)−μ+o(1)+∑_{t|C prime, t>X^(2+c)} 1/t.

Choose η,c small enough that log(1+η)+log(1+c/2)<μ/2. The
last sum is bounded below by μ/3 for sufficiently large P.
Each prime counted contributes at least X^(2+c) log(X^(2+c))
times its reciprocal to log C, as claimed. This is a bound on
the cofactor size and on Q in the exceptional case only. It does
not show simultaneous passing is impossible.

## Serial desktop test

[Python search](test217.py) and [log](test217.log) cover each
specified least prime through the inclusive size bound. One
implementation, run with assertions enabled on WSL at nice +15.

| P | Bound | First crossings | E<Q | All pass | E=D(C) | E>D(C) |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 10¹³ | 6,286,323 | 313 | 24 | 1 | 288 |
| 5 | 10¹⁷ | 84,959 | 0 | 0 | 0 | 0 |
| 7 | 10³¹ | 61,759 | 0 | 0 | 0 | 0 |
| 11 | 10⁵⁷ | 304 | 0 | 0 | 0 | 0 |

All 313 short crossings were repaired by actual proper-divisor
sums. Of the 288 strict failures, 44 still had even largest floor.
The positive all-pass example above is the smallest such squarefree
odd abundant input, by the least-prime 3 sweep and the larger-prime
bounds in [Run 216](small216.md).

For reproduction run

    python3 -B test217.py 3:13 5:17 7:31 11:57

The recursion starts with P and a deficient squarefree prefix c.
Writing s=σ(c), d=2c−s, a larger prime q gives first crossing for
q≤s/d, and lies in the short interval precisely if s/(d+1)<q<s/d.
The program checks the largest admitted endpoint for strict positivity
and visits every prime in that short interval. Any later first factor
must be followed by another larger prime. Pack consecutive primes
starting at that factor up to the size bound. If even this packed
index stays below two, all later starts fail by monotonicity.
The prime table raises an error on exhaustion. All squarefree short
inputs occur at a first crossing by the primitive argument above.
For each short input the code checks all floor and size conditions
and uses an exact bitset of sums truncated at E over divisors of C.
