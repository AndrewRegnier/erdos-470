# Few missing divisor sums for rough deficient numbers near perfection

Let B tend to infinity, A₀=2^.5577, and fix ε>0. Take U>1 with
all prime factors ≥B and

    log U ≤ (4A₀−ε) B²,        0 < d=2U−σ(U) ≤ U^(1/4).

Write H(U) for the number of missing integers in [0,σ(U)] among
subset sums of all divisors of U. Then

    H(U) ≪ B U^(3/4).

In particular, under this size ceiling for U, a primitive odd weird
N=U p^h q^a with p<q fresh primes satisfies

    N ≤ 10⁶ U^(26/3)

for sufficiently large B. This second assertion does not assume the
bound on d. Indeed [primitivepair](primitivepair.md) leaves only (4,2)
in case of violation. Then [fourdigits](fourdigits.md) forces
d<2U^(1/18) and H(U)>U^(7/9)/150. The index σ(U)/U tending to two
forces log U≥(1−o(1))B² by the prime product estimate, so the two
hole counts contradict each other.

Also at most H(U) fresh primes l can make Ul weird under the first
hypotheses. The excess σ(U)−dl must be positive and missed by the
U digits, and is different for each l. This can leave individual
exceptions even if the fraction is small.

## Counting via sparse translates

For integer sets X⊆[0,T], Y⊆[0,V] containing both endpoints of
their respective intervals, let a,b count their holes. For every
positive integer r the holes of X+rY in [0,T+rV] number at most

    (3+2rV/(T+1))a + 2rb + V max(0,r−T−1).                 (1)

Put k=max(1,floor((T+1)/r)). Keep the endpoints 0,V and a residue
class modulo k in [0,V] with at most b/k missing digits by averaging.
This selects at most V/k+3 indices, with steps at most k. Start with
full [0,T] translates at these indices times r. They cover the target
interval unless r>T+1, in which case all indices were selected and
the final term accounts for all gaps. Removing the unavailable
translates loses at most (T+1)b/k more values. Removing holes in X
costs at most (V/k+3)a. Use 1/k≤2r/(T+1).

## Stopping at the first prime too large for interval insertion

Use the initial part of [separated](separated.md) and the underlying
[prime band argument](linearrough.md) on U. Here is why the change
from abundant to deficient is allowed. The size ceiling is below
6B² in logs and the starting index is at least 2−U^(−3/4).
Since U≥B, the error is o(1/log B), sufficient for the same
saturated comparison with the primes through 7B². The small-prime
part through B³ still has index ≥2−o(1/log B). Thus it has
log radical ≥(1−o(1))B², ≫B/log B primes in [B,8B], and the
auxiliary primes for the interval construction. The construction
and subsequent lifts only use divisors. They give a prefix m
of full powers whose proper sums contain [R,m−D−R], R=O(B),
D=2m−σ(m)>0. All divisors of a deficient number are deficient.

If m=U, two copies offset by U give H(U)≤4R+d, sufficient.
Otherwise the next prime r satisfies r≫m/B by the failed width
test. Write v=U/m. The size bound and log m≥(1−o(1))B² leave
O(1) primes with multiplicity. Saturation gives

    D ≤ 2m(1−1/I(v))+d/v ≪ m/r + m^(1/4) v^(−3/4) ≪ B,

where I(v)=σ(v)/v and v≥r. Thus H(m)≤4R+D=O(B).
The common divisor gcd(m,σ(m)) divides D and has at most one
distinct prime factor eventually. The [near-abundant divisor
estimate](roughglobal.md) with [shiftpair](shiftpair.md) yields
log m≥(A₀−o(1))B². Each remaining prime costs at least
log m−O(log B) in logs. Hence v has at most two prime factors
counted with multiplicity. With two factors D≥2 since odd D makes
m a square, forcing log m≥(2−o(1))B² and log U≥(6−o(1))B².

## Cost of the final layers

Put s=σ(m). The full sum set of mr is X+rX for X the full sum
set of m. Formula (1) gives

    H(mr) ≪ Br + m max(0,r−s−1).

For v=r we have Dr=s+d. Hence r≤2m+d, which implies r=O(m)
since d≤(mr)^(1/4) and r≥m times a constant divided by B.
If the gap term is positive, m<r, so md≤√U d≤U^(3/4).
Also r=O(√U), as required.

For v=rt with r≤t (allowing equality), D≥2 and

    Drt ≤ s(r+t+1)+d,   hence   r≤s+(s+d)/(2t).

Here s/t=O(B) and d/t≤m^(1/4)t^(−1/2)=o(1). Thus r=O(m).
In the positive gap case m<r, so H(mr)=O(Br) in either case.

If t>r, put s₁=σ(mr). The identity (2mr−s₁)t=s₁+d implies
t≤2mr+d, hence t=O(mr) by d≤(mrt)^(1/4). Applying (1) to
the two copies of the mr digits gives

    H(U) ≪ Brt + mr max(0,t−s₁−1).

A positive gap costs O(√U d) as before. Moreover U=O(m⁴), so
rt=U/m=O(U^(3/4)). If t=r, use X+rY with Y the mr sum set,
giving precisely the three independent layers at 1,r,r².
Now V=s(r+1) and (1) gives O(Br²), since in the positive gap
case V=O(r²) and r−s=O(B). Here U=O(m³) suffices.

## Scope and checks

[Exact controls](holegrid.py) · [Output](holegrid.log). The tests
check the actual sparse construction including both loss bounds on
161,290 exhaustive endpoint-set triples and 2,000 seeded random
ones. These check (1) only. The asymptotic result relies on the
linked prime-distribution and interval arguments, has no effective
starting B, and is outside Lean. It gives no universal bound when
U has small primes or exceeds the log budget.
