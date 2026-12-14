# Counting three and four odd exponents at excess two

Let N≤X be odd and σ(N)=2N+2. With no restriction on the number
of even exponents, the following upper counts hold.

| Number of primes at odd exponent | Previous exponent | New exponent |
|---|---:|---:|
| At most three | [9/22](smallkernel.md) | 5/14 |
| At most four | [12/25](crossmesh.md) | 13/28 |

An exponent θ means at most X^(θ+o(1)) integers. Every such N
would be weird, by complementing proper-divisor sums and observing
that 2 is missing. These bounds still permit isolated examples and
infinite families. Ordinary proof for review, outside Lean.

## A uniform count of nearly perfect squares

Put I(n)=σ(n)/n and d=3/14, w=1/14. For fixed positive C and K,
the number of odd m≤M≤P^C with

    gcd(m,σ(m²))=1,     0<2−I(m²)≤K/P

is at most M P^(−d+o(1)) as P grows. This improves the uniform
saving 1/6 in [window10](window10.md). We use only that earlier
saving on a smaller factor, avoiding a circular argument.

Use scales to base P, ignoring o(1) from dyadic endpoints and
polylogarithmic choices of sizes and exponents. A block is a full
prime power of m. Fixing u=m/V, where V is a product of blocks,
restricts I(V²) to an interval of length K/P. Recall three
estimates from [primewindow](primewindow.md) and the extension to
bases at most P^(3/14) in [window10](window10.md).

1. A block q^a of prescribed exponent with base of scale x has
   O(1+P^(2x−1)) possible bases, by differentiation.
2. A product V of scale z has at most
   P^o(1) (1+P^(2z−1/2)+P^(3z−1)) possibilities by rational
   approximation with square denominators. This uses the reduced
   denominator V², provided by the gcd hypothesis.
3. Two blocks with bases of scales x≤y≤d and prescribed exponents
   have at most O(1+P^(2x/3)) possible pairs by curvature. The
   required strict inequalities are 3y<1 and 2x+y<1.

In each case the number of unrestricted u is at most O(M/P^z)
for removed scale z. Any remaining u inherits coprimality by
multiplicativity and is deficient by monotonicity. Its distance
from 2 increases by at most a constant times the sum of reciprocals
of removed bases, by the geometric-series bound.

### Bases below P^d

First prove the assertion when every base is below P^d. Any block
of scale ≥d gives the saving directly by estimate 1. Any product
of scale in [d,d+w] works by estimate 2, since the saving is

    min(z, 1/2−z, 1−2z) ≥ d.

Assume neither occurs. Since m²≥P/K by integrality, there are
at least three blocks. If the two largest have total scale t≥d,
then t>d+w. Write x≤y for their base scales. Estimate 3 costs
2x/3. If x is bounded away from zero, deleting the pair leaves u
within O(P^(−x)) of perfect in index. Apply the earlier uniform
1/6 saving at parameter P^x, since M is polynomial in P^x.
The net saving is at least t−x/2≥3t/4>d. To avoid any need for
uniformity as x vanishes, for x≤w just use t−2x/3>d instead.

Otherwise t<d. The third largest block has scale at least w:
if smaller, add blocks in descending order until reaching d, which
cannot skip the allowed interval. The top three therefore have
total scale greater than d+w since 3w=d. In particular
t>2(d+w)/3. All blocks below w have combined scale v<d−t,
since otherwise appending them to the top pair would reach the
interval. Thus v<1/42 and 2v<w. At least four blocks have scale
≥w because the top three sum to at most 3t/2 and
3d/2+1/42<1/2.

At least one block of scale ≥w must have exponent ≥2 in m.
Otherwise deleting those blocks leaves a product U of scale v with

    1/U² ≤ 2−I(U²) ≪ P^(−w),

since only O_C(1) bases were deleted, all at least P^w. This
contradicts 2v<w. Reserve one such repeated block and select
any three other blocks of scale ≥w as V. Then d≤z≤3d/2.
The remaining u is divisible by a powerful integer of size ≥P^w,
saving w/2 in the exponent. Indeed powerful integers through Y
number O(√Y) by writing them as squares times cubes of squarefree
integers, and summing reciprocals dyadically gives O(P^(−w/2)).
Estimate 2 now suffices since 3d/2<1/2 and
1/2−3d/2+w/2=d.

### Removing the base restriction

The argument just proved extends to bases of scale at most 1−d:
a base in [d,1−d] already saves d by estimate 1. Otherwise we
are back in the small-base case.

If larger bases occur, discard the case of any base in [d,1−d]
as before. Remove all blocks with base above P^(1−d), of which
there are O_C(1). Let Q be the dyadic lower endpoint of the
smallest removed base, q, and put T=min(Q,P). The remaining u
is within O(1/T) of perfect in index. Its bases are below P^d,
hence below T^(1−d) eventually since d/(1−d)<1−d. The preceding
restricted result at T saves T^d.

For clarity, fix the product B of all removed blocks other than
q^a and the exponent a. We have u≤M/(BQ^a). Once u is chosen,
estimate 1 at the original precision gives O(1+Q²/P) choices for
q, also trivially O(Q). Thus relative to M/B the cost is at most

    T^(−d+o(1)) min(Q,1+Q²/P)/Q^a ≪ P^(−d+o(1)).

For Q≤P use Q≥P^(1−d)/2 and Q^(1−d)≤P^(1−d).
For Q>P use T=P. Summing 1/B costs O(log(2M)). This finishes
the uniform estimate.

## Applying the saving across squarefree parts

Work dyadically with X≤N<2X. Write f for the product of the bases
at odd exponent and s for its scale to base X. By [cubeaggregate](cubeaggregate.md)
we can assume s≥1/3 and exactly k=3 or 4 odd exponents, using
the three-prime result first when proving the four-prime one.

If any odd exponent is ≥3, remove all such powers. For the remaining
square factor m² enumerate m. Enumerating each removed base costs
no more than the saving from its exponent beyond one in the bound
for m. More explicitly, if the removed bases have scales b_i and
exponents a_i, the combined exponent is at most

    (1−s)/2 − ∑ (a_i−1)b_i/2 + ∑ b_i ≤ (1−s)/2.

Here m² includes just the full powers at even exponents. At most
k−1 linear primes remain. For k=4 and three linear primes enumerate
the smallest, costing at most s/3. One or two remaining primes
are recovered up to X^o(1) choices by the linear equation or the
two-prime factorization in cubeaggregate. Thus the exponents are
at most 1/3 for k=3 and 4/9 for k=4, as required.

It remains to count N=m² f with f a product of k linear primes.
Let b be the smallest of their scales, so 0≤b≤s/k. The square
is deficient since a proper abundant divisor forces excess at least
three and a perfect divisor contradicts gcd(N,σ(N))=1. Also

    0<2−I(m²)≤2k X^(−b)

by saturation. The uniform estimate bounds the count of m by
X^((1−s)/2−db+o(1)). For b tending to zero use the trivial count
instead. Formally one may work with b≥ε, then let ε decrease to
zero, paying at most dε in the other range.

For fixed m there are two bounds.

* The congruence m²f≡−1 modulo σ(m²) leaves one class because
  σ(m²) is odd and coprime to m. Its cost exponent is max(0,2s−1).
* Guess the smallest k−2 primes, then recover the final pair. The
  last two scales sum to at least 2(s−b)/(k−1), so this costs
  at most s−2(s−b)/(k−1).

When s≤1/2 the first bound yields at most 1/3 overall since
s≥1/3. For s≥1/2 the total exponent is bounded by

    (1−s)/2 − db + min(2s−1, s−2(s−b)/(k−1)).

For fixed b the two affine bounds meet at
s₀=(k−1+2b)/(k+1). The first increases with s and the second
decreases for k=3,4. If b≤1/(k+2), use their value at s₀,
increasing in b since 3/(k+1)>d. Otherwise s≥kb≥s₀ and the
second bound at kb decreases with b since k/2−2−d<0.
The worst scales are therefore b=1/(k+2), s=k/(k+2). Substitution
gives 5/14 and 13/28 respectively.

## Controls and limitations

Run `python3 -B oddgroups.py`. [Code](oddgroups.py) · [Output](oddgroups.log).
Rational checks cover the scale optimization on a grid, and the
deletion and congruence identities are tested with actual signed
offsets. The finite controls do not verify the analytic estimates
or establish existence. The argument does not give a power saving
over the square-root exponent at k=5.
