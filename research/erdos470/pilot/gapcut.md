# A reciprocal test for the gap of every odd deficient integer

For every odd deficient w, regardless of size, and every divisor
1<k≤3000 of w,

    Σ_{j|w, j≤k} 1/j + 1/k < 2.                              (1)

Consequently if D=2w−σ(w)≥w/3000 then G(w)<D, where G(w)
is the largest gap between consecutive subset sums of distinct
proper divisors (zero for w=1). Indeed the [sorted gap formula](../six_distinct.md)
takes the maximum over weights w/k of that weight minus all smaller
weights. The inequality that this expression be below D is precisely
(1). For k>3000 the weight alone is below D.

This also implies every deficient odd number with G(w)≥D has a
divisor k>3000 with k≤w/D violating (1) at that k. No such example
is asserted. The criterion supplies an input to [smallpart](smallpart.md).

## Finite reduction

Let K be the cutoff. Drop every prime power above K in the following
sense. Replace each exponent by the largest exponent no greater than
the original with p^a≤K. This keeps exactly the same divisors through
K and preserves deficiency by monotonicity of the divisor index.

Traverse increasing primes, placing each selected prime to a
positive exponent up to this cap. Stop raising its exponent when
the prefix becomes nondeficient. At every prefix n compute (1) at
every divisor k in (1,K]. For a possible next prime ≥p, cases k<p
have already been tested. Put

    s=σ(n),   T(z)=Σ_{j|n, j≤z} 1/j.

In a deficient completion nv, the sum of 1/b over b|v, b>1 is
strictly below (2n−s)/s. Each such b contributes at most T(K/p)/b
to the truncated sum. Thus a sufficient stopping condition is

    T(K)+1/p+T(K/p)(2n−s)/s < 2.

It persists for larger p. Alternatively charge every added divisor
to a prime l≥p dividing it. Dividing out l leaves a divisor of nv,
so each charge is at most 2/l in total. One may therefore replace
the final term by twice the sum of reciprocals of primes from p
through K. Each test merely bounds branches and does not assert a
global minimum for the slack.

## Reproduction

Run with Python assertions enabled and argument 1000.

* [Exact DFS](gapcut.py) uses a common denominator equal to the
  least common multiple of odd numbers through K and both pruning
  tests. [Output](gapcut.log) records the smallest visited slack
  only, with a decimal approximation for display.
* [Separate replay](gapreplay.py) uses an iterative stack, a sieve,
  upward rounding to units of 10⁻²⁴ and only the first pruning test.
  [Output](gapreplay.log). The traversals visit 92,880 and 93,745
  prefixes respectively.

This is a computer-assisted argument. Both implementations use the
same finite reduction and have no Lean verification.


## Extended range

The [rounded replay through 3000](gapreplay3000.log) completed
10,513,391 prefixes with all strict tests passing. The [exact traversal](gapcut3000.log) also passed on 10,507,953
prefixes. The counts differ because the exact traversal uses the
additional prime-tail test and avoids rounding. The two counts
above refer to the smaller control at 1000.
