# A size bound from the reduced denominator, for all excesses

Let n be odd and weird with every proper divisor deficient. This
includes the least odd weird number if any exist. Write

    e=σ(n)−2n,  g=gcd(n,e),  K=n/g,  h=e/g,  b=2K+h,
    X=2n/e=2K/h,  L=log₂ X,  D=log₂ b.

Then

    log₂ n ≤ 524288 L X^(1/8) + (L³ + 7L²)/2 + L + 3LD + D + 2.     (1)

In particular log n = O(K^(1/8) log K). Equivalently, as n grows,
K ≫ (log n / log log n)^8. This is independent of the least prime,
number of prime factors, and absolute excess. The proof uses the
earlier elementary prime-band construction and an additional restriction
on exponent-two primes. No Lean verification of (1) is claimed.

## A cap on each prime band

The [deletion lemma](../PrimitiveExcess.lean) gives e<2n/p^a for
every p^a exactly dividing n. In particular X exceeds every full power,
X>3, e<n and b<3K. Also h≥2 since otherwise e is a proper divisor
and represents itself, so X≤K.

Suppose n>X^51. For P=2^j, j≥1, write d for the number of distinct
prime bases in [P,2P) dividing n. We claim

    d < max(65536√P, 5+L/j).                               (2)

Otherwise P≥2^32 since d≤P, and P<X. Apply the elementary
[iterated gap construction](../iterated_band_digits.md) with degree
16. The explicit threshold details are below. For M the product of
the full powers of the band and T=σ(M)−M, sums of proper divisors
of M contain [R,T−R] with R≤P^50, and the largest gap is ≤4P².

Here T≥M/(2P)≥P^(d−1)/2≥XP⁴/2. Also d≥65536√P ensures
T≥4P^50. Thus T−2R≥4P²X. Set v=n/M. Lift the interval using
each divisor of v in increasing order as scale. Each scale z>1 has
an earlier scale z/r for some prime r|z with r<X. The accumulated
width is at least (z/r)(T−2R), enough to bridge all gaps of the
proper M sums multiplied by z. Each such step adds zT to the width.
All weights are distinct proper divisors by coprimality. Thus we
obtain [R,Tσ(v)−R]. But

    Tσ(v)−e = M(2v−σ(v)) ≥ M > R,
    e=2n/X > 2X^50 > R.

This represents e, a contradiction proving (2).

## Making the threshold explicit

In the notation of the linked construction use u=j+1. The initial
disjoint pairs have N₀≥d/12 and H₀≤15P/d, so Q₀=N₀/H₀ satisfies
Q₀/96≥2^16. Each update keeps at least one eighth of the blocks,
doubles their support sizes and gives Q'/96≥(Q/96)². Since Q≤P,
fewer than ceil(log₂(u/16)) updates occur. At termination the most
frequent gap h₀ occurs on r≥h₀ blocks, each using at most 4u primes,
and

    r² ≥ N ≥ 4096 d/(96u³) ≥ 16² P^(1/3).

The last inequality holds at j=32 and persists since
2^(1/6)>(34/33)³. Degrees 1 through 16 therefore provide a progression
of step h₀ and span at least (r/16)^16≥P^(8/3). Indeed the signed
product of i blocks gives a choice differing by h₀^i, with
binom(r,i)≥r copies for i≤16. Unique factorization keeps their
divisor sets disjoint. Reserve h₀−1 untouched primes for residues,
of total weight below 2P². Their subset sums meet every residue
since every prime is a unit modulo h₀≤H₀<P. The resulting interval
has width >4P² and both endpoint losses at most

    2P² + ∑_{i=1}^{16}(8uPr)^i ≤ P^50

using 8u≤P and r≤P. At least d/3 primes remain untouched because
H₀≤d/6. For every proper divisor t of M above 4P², the
[replacement argument](../rough_pair_digits.md) supplies at least
binom(⌊d/6⌋−3,2)>8P earlier proper divisors of size ≥t/(8P)
using an untouched prime. Thus the other proper weights attach in
order and the unrestricted gap bound also follows. These estimates
use only the band count, with no assumption on primes outside it.

## Coupling exponent two to the other exponents

Let B be the product of all full powers except those of exponent
exactly two. The number of odd exponents is at most D, since each
contributes a factor 2 to σ(n)=gb and g is odd. Every even exponent
in B is at least four and hence has base below X^(1/4). Summing (2)
over 1≤j≤L/4 and bounding L/j by L gives

    log₂ B ≤ L (D + 262144 X^(1/8) + (5+L)L/4).

Here the geometric sum of √P is at most four times the last term.

For p² exactly dividing n with p≡1 mod 3, the factor 1+p+p²
consumes a factor of 3 in σ(n). Their number is ≤D+L since
v₃(g)≤v₃(n)≤L. The prime 3 itself contributes at most one more.
For the remaining primes p≡2 mod 3 let C be the product of their
exact squares. No such p divides any q²+q+1 for a prime q, by the
order-three condition (at q≡1 only 3 can occur). As n divides
Kσ(n), we conclude **C divides Kσ(B)**. This bounds the combined
size of the remaining squares even when individual incoming factors
are repeated or come from cycles. Since σ(B)≤3B,

    log₂ n ≤ 2 log₂ B + L(D+L+1) + D + 2.

Substitution gives (1). For n≤X^51 the first term of (1)
already suffices.

## Scope and checks

Applied to [the normalized extension](normalized.md), K=y²p^a.
Its finite set of denominators therefore gives only finitely many
possible **primitive** n. Finiteness alone also follows directly
from the deletion lemma by enumerating all full powers below K.
The improvement here is the growth rate and applicability to all
primitive odd weird numbers. Arbitrary weird multiples can have
abundant proper divisors and are outside the proof.

Run python3 -B denomgrowth.py with assertions enabled. The checker
tests threshold arithmetic and the divisibility and deletion steps
on all odd numbers from 3 to 99999 and 3125 further exponent vectors.
The examples are controls, not an exhaustive check of (1).

## What would approach this bound?

There is a more restrictive necessary pattern. Along any sequence in
the theorem with log n / (K^(1/12) log K) tending to infinity, put
U equal to the product of exact squares with bases 2 mod 3 and
1 mod 5, and V equal to the product of exact fourth powers with
bases 1 mod 3 and not 1 mod 5. Omit 3 and 5 from both products.
Then

    log U = (1/2+o(1)) log n,    log V = (1/2+o(1)) log n.

Indeed the product Z of all other powers except exact squares and
fourth powers has log Z = O(K^(1/12) log K) by the same band sum
with j≤L/6 and the odd-exponent bound. The squares at 1 mod 3 and
fourth powers at 1 mod 5 have combined log O((log K)²) by charging
3 and 5 in σ(n), and powers of 3 and 5 are harmless. An exact
square outside U still unaccounted for has base neither 1 mod 3
nor 1 mod 5. Such primes cannot divide any divisor sum of an exact
square or fourth power, by orders 3 and 5. The same holds for the
remaining fourth powers outside V. Their combined product divides
Kσ(Z), so for W=n/(UV) we have log W=o(log n).

Finally U divides Kσ(V)σ(W) and V divides Kσ(U)σ(W) since each
rejects its own divisor sums collectively. Taking logarithms and
using the bound 3 on every divisor's index gives the claim. Thus
any further improvement past the exponent 1/12 has to address the
two directions of divisibility simultaneously, unless the band
estimate itself is strengthened.
