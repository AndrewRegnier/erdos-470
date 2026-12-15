# Run 224 — Large deficiency and the relative fringe can coexist

Let R=σ(m)−m, D=m−R and H=R−2B, where B is the radius of a
covered proper-sum interval. At a failed insertion pB>H+1 put
N=mT, E=σ(N)−2N, k=ω(T), and λ=(E/N)m²/(BD).

## Finite controls

[Serial desktop code](test224.py) and [ledger](test224.log) start
from m=3^a 5^b. Exact bitsets for the proper divisors give the least
central radius B=23 in all rows. We append consecutive prime powers
with exponent t starting at the first prime p>5 with pB>H+1.
Stop at the last deficient prefix. Replace the next prime by the
largest one still giving abundance. This uses monotone binary search
on the real-valued index factor 1+1/q+⋯+1/q^t with integer arguments,
then trial division. The binary block search checks the immediately
following prime explicitly. Deleting the largest full power leaves
a deficient number, and deleting any earlier full power decreases
index still more. Indeed all tail exponents agree and even the
factor at 5 exceeds the final factor.

| (a,b,t) | D | p | Q | k | λ |
|---|---:|---:|---:|---:|---:|
| (4,2,2) | 299 | 79 | 919 | 8 | 0.005131 or less |
| (4,2,4) | 299 | 79 | 929 | 8 | 0.001872 or less |
| (4,4,4) | 6749 | 1907 | 7459 | 175 | 0.005025 or less |
| (6,6,6) | 1433867 | 432907 | 1492969 | 44714 | 0.000035 or less |

The four rows are minimal under full-power deletion only. The
[second search](primitive224.py) varies the initial p and tests
each single-copy deletion exactly. It gives two **primitive**
examples, again with B=23 and pB>H+1. In both cases T contains
the squares of every prime from p through q and the square of Q.

| m | p | q | Q | k | λ |
|---|---:|---:|---:|---:|---:|
| 3⁴5² | 101 | 137 | 151 | 9 | 0.048055 or less |
| 3⁴5⁴ | 1949 | 3347 | 8779 | 178 | 0.000395 or less |

[The second ledger](primitive224.log) records the integer checks.
Every 3⁴5⁴ and 3⁶5⁶ row satisfies D>100(1+log k) although λ<1.
The finite examples have P=3 and do not meet B≤P^1.05 or the
low-rank hypothesis. They are pseudoperfect. Indeed the proper
digits of each base have maximum step 2, as follows by sorting the
digits and subtracting the sum of all smaller digits. Thus p·2≤H+1
permits the first insertion by the actual spacing, preserving B.
Further copies and later primes satisfy the ordinary B test since
already pR−2B>QB in each row. All actual excesses exceed B.

## Controls with growing least prime

There are also examples with P tending to infinity and a genuine
small radius. Fix a=2,4 or 6. Take m to contain every prime in
[P,P²/2] to exponent a. By Mertens with the classical prime number
theorem error,

    I(m)=2−log(2)/log P+o(1/log P),    log m∼aP²/2.

The covered-prefix argument of [Run 222](audit222.md) through
P^1.04, with any fixed log-index threshold below log(1.04),
gives B≤P^1.04 at a prefix containing a rich block and hence larger
than every power of P. All subsequent prime powers up through m
fit by ordinary propagation since their bases are at most P².
Set Y=2m/B and append every second prime strictly above Y to
exponent a until first abundance. The first prime fails pB≤H+1.
No prefix is perfect since the input is an odd square. The crossing
occurs by Y² because the selected reciprocal mass up to Y² is
(log 2)/2+o(1), while the deficit in log index is Θ(1/log P).
On the other hand even all primes from Y to Y(log P)^3 have
reciprocal mass O(log log P/log Y)=o(1/log P). Replace the crossing
prime q by the preceding skipped prime Q. This preserves abundance
and full-power minimality. In particular Q≥Y(log P)² eventually,
and the entire first dyad of selected primes is retained.

By deleting Q^a we get E/N<2/(Q−1). Hence λ≪Y log P/Q=o(1).
Here D≫m/log P dominates both P^1.09 and 100(1+log k), since
k≤Y². The rank is extremely large, already ≫Y/log Y from the
first dyad. The absolute excess exceeds every fixed power of Y.
Indeed replacing q increases the index by at least 1/Q−1/q≥1/Y⁴,
and N contains ≫Y/log Y primes above Y.

These examples are again pseudoperfect by the proof of [Run 214,
result 3](run214.md) on the first dyad [Y,2Y). The sole primitive
deletion estimate needed there can be weakened to E<2N/(Q−1),
since the distinct block primes supply ≫Y/log Y earlier digits
of size at least N/Q in the final stopping test. All other
hypotheses follow from Q≤Y² and the size of the block. Thus the
relative fringe itself cannot be discarded by comparing D against
log k and P alone. The low-rank or missing-sum information is essential.

Both scripts use standard Python 3 with assertions enabled. The
large control is a written construction. No odd weird witness is
claimed. See [digests](test224.sha256).
