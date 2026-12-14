# Building a proper-divisor window without the common-divisor seed

Let Y be a sufficiently large integer and A the greedy prime sequence
of [Run 211](seedless211.md), starting at Y and rejecting q if some
earlier accepted prime divides q+1. Fix 0<ε≤1/2 and put

    Q = Y (1+⌊log₂ Y⌋),    B = ⌈(3+ε)Y⌉,    m = ∏_{p∈A, p≤Q} p.

Write R(u)=σ(u)−u. The following are asymptotic statements.

* Multiply m by consecutive further members of A until first abundance
  at N. The proper-divisor sums of every prefix u starting at m,
  including N, cover [B,R(u)−B]. Thus if this N is weird, its excess
  is less than B.
* Instead take every second further member of A, beginning with the
  second, until first abundance at Cq. Replace q by the skipped member
  a immediately before q. **Ca is primitive abundant, seedless in the
  sense of Run 211, and pseudoperfect.** This gives infinitely many
  such numbers, with arbitrarily large least prime.

Both arguments use the divergence and the uniform two-prime sieve
estimate proved in [Run 211](seedless211.md). We also use the classical
Vinogradov three-primes estimates and Bombieri–Vinogradov below.
No effective starting Y is claimed.

## A window from the primes

Up to Q only o(Y) primes ≥Y are rejected. Indeed each rejection is
kp−1 for a prime p≥Y and even k≤(Q+1)/Y. By the two-prime estimate
their number is O(Q log log Y / log² Y). By the prime number theorem
there are n ≍ Y accepted primes through Q, their sum is ≫Y² log Y,
and m is deficient since even the sum of all prime reciprocals in this
range is o(1) by Mertens. Below 2Y the only possible rejection is
2Y−1.

Put H=⌊5.8Y⌋. The digit 1 and accepted primes below 2Y cover [B,H].
Indeed every odd integer t in [B−1,H] is the sum of three distinct
primes between (1+ε/10)Y and 1.97Y, for Y sufficiently large.
For precision, the form of Vinogradov's theorem used here is the
circle-method estimate with prime weights log p on this interval.
The weighted ordered triple count equals

    𝔖(t) Y² ∫∫ 1_J(x) 1_J(y) 1_J(t/Y−x−y) dx dy + o(Y²),

where J=[1+ε/10,1.97]. The ordinary ternary singular series is
bounded below uniformly for odd t (the factor at 2 is 2 and each
odd prime l contributes at least 1−1/(l−1)²). The integral is bounded
below in terms of ε since t/(3Y) stays in the interior of J away
from its endpoints. To see the interval restriction, subtract the
two endpoint sums in Vinogradov's minor-arc bound with arbitrarily
large logarithmic saving, using logarithmic major arcs at scale Y
(enlarge the logarithmic exponent to cover both endpoints).
Parseval costs O(Y log Y) for the other two sums. In the standard
major-arc calculation Siegel–Walfisz and partial summation replace
the sum at a reduced fraction r/d plus β by μ(d)/φ(d) times the
integral of exp(2πiβx) over YJ, with error O(Y/log^A Y) for any
fixed A. Summing over r gives the usual singular series, absolutely
convergent by ∑1/φ(d)²<∞. The scaled integral has integrable cubed
decay, giving the convolution above by Fourier inversion. Repeated
primes cost O(Y log³ Y). Adding 1 supplies the even targets.

Append the remaining accepted primes in increasing order. A new digit
at most the interval width plus one extends the upper endpoint by
that digit. The starting width exceeds 2.2Y. There are ≫Y/log Y
accepted primes in [2Y,2.2Y] by the same sieve bound, so after these
the width exceeds Q. Write U for 1 plus the sum of all n primes.
The resulting upper endpoint exceeds U/2 because the primes below
2Y sum to O(Y²/log Y). Reflection by complement now covers [B,U−B].

## Filling the composite digits

Insert every composite proper divisor d of m in increasing order.
If the earlier digits sum to V, we need d≤V−2B+1. In fact the
following estimates give V≥d+2B.

* For two factors with d≤4Y² use U. Otherwise the larger factor
  exceeds 2Y. Replace it by any accepted prime below 2Y except
  the other factor. This gives ≫Y/log Y smaller digits each
  at least dY/Q.
* For 3≤j≤Y^(3/5) factors, fix three of them to remove and insert
  any two unused primes of m. There are ≫Y² distinct results, each
  smaller than d since Q²<Y³ and each at least dY²/Q³.
* For j>Y^(3/5) choose one prime of m missing from d, and replace
  any two factors by that prime. There are ≫j² distinct results
  smaller than d since Q<Y² and each at least dY/Q².

In each replacement case the sum divided by d tends to infinity.
This proves the window at m. The [serial test](dynamic212.py)
checks explicit sufficient inequalities for three [finite blocks](dynamic212.log),
using a truncated bitset for the starting interval and testing all
3≤j<n. The logged B is one above the last hole through H in that
bitset. These checks concern the initial block only.

## Controlling gaps after the initial block

In either sequence, let C be a deficient prefix starting at m and q
the next selected prime. Then q≤√C for all sufficiently large Y,
uniformly in the prefix. To prove this let P be the twentieth largest
prime of C and X=P¹⁰. Suppose q>X. There are at most 39 accepted
primes in (P,X] since at least every second one is used. The 19
selected primes after P are allowed to exceed X.

For the set F of accepted primes through P put s=∑_{p∈F}1/(p−1).
Since selected primes divide C, their reciprocal sum is at most
log 2+O(1/Y), by expanding log(1+1/p) and bounding the sum of
squared reciprocals. The skipped reciprocals through P sum to at
most the selected sum plus 1/Y, pairing each skip after the first
with the preceding selection. Thus s≤2 log 2+O(1/Y).

Count primes in (X/2,X] avoiding −1 modulo all p in F. Third-order
Bonferroni gives a lower bound, and Bombieri–Vinogradov replaces
each count for a nonempty intersection by the prime integral over
that interval divided by φ of the product modulus, with total error
o(X/log X). Indeed the squarefree moduli occur once each and are
at most P³=X^0.3. The resulting lower bound divided by the prime
integral is at least

    1−s+s²/2−s³/6−o(1),

using ∑1/(p−1)²=O(1/Y). The polynomial is decreasing and positive
at 2 log 2. The at most 39 additional accepted primes above P
exclude at most 39(X/P+1) candidates. All remaining primes must
be accepted, contradicting the count in (P,X]. Hence q≤X≤√C.

## Completion

Divergence holds also on the even positions of the tail by monotonicity
of the reciprocals. Every nontrivial subproduct u has gcd(u,σ(u))=1
by the exclusions, so no prefix is perfect. For a new selected q or
the final substitute a, write t for the appended prime. We have
R(C)≥C/Q from deleting the least prime, t≤√C and t>Q. Consequently

    t B + 2B − 1 ≤ R(C),    t R(C) ≥ C.

The first inequality holds uniformly since C≥m≥Y^n. The proper
window at C gives spacing at most B by including 0 and R(C).
Thus [Run 210 sparse insertion](run210.md) applies. Explicitly,
translating the window by t times each proper sum yields the interval
[B,(1+t)R(C)−B], and inserting C finishes the proper window since
tR(C)≥C and R(C)≥2B. This proves the claimed induction.

For the substituted last prime, a is larger than every prime of C,
so deletion of a leaves the largest proper index. Since C is deficient
and Cq abundant, D(C)=2C−σ(C)<σ(C)/q, giving

    E(Ca) = σ(C)−aD(C) > σ(C)(q−a)/q ≥ C/q ≥ √C > B.

Thus Ca is primitive abundant. As in Run 211 every nontrivial divisor
u has gcd(2u,σ(u))=2, excluding a qualifying seed. For either final
number with excess E≥B, the proper window contains E because the
other endpoint distance is the number itself. Complement gives a
representation of the number by distinct proper divisors. This
argument does not settle the small excess case for the unmodified
greedy sequence, or the odd weird number problem.
