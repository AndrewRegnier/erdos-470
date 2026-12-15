# Run 226 — A thin prime block with independent divisor coefficients

Let N=mT, with m and T coprime, and let h distinct primes of T lie
in [X,2X). Let X,h tend to infinity. Assume the subset sums of
distinct proper m-divisors cover [B,R−B], where R=σ(m)−m,
R≍m and B=o(m). Write G=max(1,B). For the seedless case m=1
use the **full** digit set {1}, R=1, B=0, G=1 instead. In both cases
spacing of the coefficient sums is ≤G by the interval and endpoints.

## Theorem

Fix an integer j≥1. Suppose

    m h² / X ≫ log³(2mh)   with a sufficiently large constant,
    m h^j / (GX) → ∞.

The constant in the first condition can depend on the constants in
R≍m. Define

    L_j = X^(j−1) (B h X + X² log(2m)/h).

Then the following assertions hold.

* If e is missing from proper N-sums and h≥64 log e/log X,
  then e≪_j L_j. There is **no bound on the largest prime** here.
* If N is primitive weird and h≥64 log Q/log X, where Q is its
  largest prime factor, and either j≤2 or Q(h/X)^(j−1)→∞,
  then E=σ(N)−2N≪_j L_j. This remains true if
  deleting the full Q-power leaves a deficient number and N is weird.

For j=2 with B=X^o(1), m=X^(β+o(1)) and h=X^(θ+o(1)), the
density conditions hold whenever β+2θ>1 and θ>0. In particular
the exponent θ can be strictly below 1/2. If β+θ>1 take j=1.
For instance β=0.8 and θ=0.2 permit j=2 and E≤X^(2.8+o(1))
under the displayed Q test. For larger B the choice of a larger
fixed j allows the spacing condition to be met at the expense of
a larger absolute cutoff. These are conditional statements about
an actual covered m. Arbitrary copies of a prime are not available
without such a coefficient source.

## Initial window

Reserve j−1 of the h primes, leaving a set A of h′=h−j+1 primes.
For each a∈A the proper m-divisor block multiplied by a independently
supplies any coefficient from B through R−B. Translate by B∑A.
The available sums then include the subset sums of a multiset
with H=R−2B copies of each a. These copies encode the choices of
a coefficient, never duplicate a divisor of N.

For [Bringmann–Wellnitz, Theorem 4.2](https://arxiv.org/html/2010.09096#S4.Thmtheorem2)
the multiset size n=h′H, multiplicity H, maximum below 2X and
total U=H∑A give

    n²/(2XH) ≍ h²m/X,
    H U/n² ≪ X/h.

The density cost is O(log(2n) log²(2H)). Every integer greater
than one misses at least H(h′−1) entries, larger than the
almost-divisor threshold O(log(2H) X/h). The theorem gives an
interval with radius O(X² log(2m)/h)=o(U), since log(2mh)→∞.
Translating back yields radius O(B h X+X² log(2m)/h) against the
full total R∑A and width ≍m h X.

For each reserved prime b successively use the b-multiple of the
entire window built so far. The old width exceeds b, so translating
by each consecutive scaled coefficient gives an interval with
radius and diameter multiplied by 1+b. The initial scales used
are exactly a times products of subsets of the reserved primes.
Unique factorization, and coprimality with m, ensure disjointness.
All scales are proper T-divisors since h>j. The resulting window
has radius L≪_j L_j, diameter ≍_j m h X^j, and L=o(m h X^j).
Every unused proper scale z can now be inserted by its whole
coefficient block without raising L whenever the diameter is ≥Gz.
Indeed successive translates differ by at most Gz. The diameter
increases by Rz.

## Stopping at a missing target

Assume e≥L. Insert all unused products of up to j distinct block
primes. All fit since G(2X)^j=o(m h X^j). Proceed by degree to

    J=max(j,⌈log(2e)/log X⌉).

Here J≤h/8 eventually by the count hypothesis, so all new scales
are proper. After each degree i≥j the total processed mass is at
least R binom(h,i) X^i, and the diameter is at least half this
quantity since the initial mass dwarfs 2L. It pays G(2X)^(i+1):
indeed (h/(2i))^i≥(h/(2j))^j on this range by monotonicity, and
m h^j/(GX)→∞. At the last degree the upper endpoint exceeds e.
This proves the first assertion.

## Stopping at the actual excess

Suppose E≥L. Process the unused proper T-scales z in increasing order.
Those below (2X)^j fit by the initial diameter. For each larger z
write u=T/z. If u<X then every T/a for the original h primes a is a
proper earlier scale. Their total after applying the coefficients
is at least h R T/Q≫h N/Q. Since E<2N/(Q−1) by full-power deletion,
the interval already contains E.

Otherwise at least r≥h/2 block primes are absent from z or at least
that many are present. In the absent case take a divisor d of z by
multiplying prime factors up to the first crossing of (2X)^j,
so d<(2X)^j Q. Replace d by each product of i=⌊log d/log(2X)⌋
distinct absent primes. In the present case take a divisor t of u
by multiplying factors through X^(j−1), and remove i=⌊log t/log X⌋+1
present primes in exchange for t. For j=1 use t=1. For j>2
perform this construction only if u≥X^(j−1).

In both exchanges i≥j and i≤j+log Q/log X≤r/8 eventually. The
images are distinct earlier scales and have total at least

    z (r/(2i))^i/(2X) ≫_j z h^j/X.

Their coefficient blocks give diameter at least half their mass
since the initial mass dominates 2L. This pays Gz. In the remaining
range X≤u<X^(j−1) for j>2 take all products d of j−1 distinct block
primes. Every T/d precedes z. Their total coefficient mass is at
least R T binom(h,j−1)/(2X)^(j−1)≫_j N(h/X)^(j−1). By the additional
Q condition this exceeds 2E, so the interval already covers E.

If all proper scales fit, their mass is at least h R T/Q as in the
first stop. This completes the second assertion. The stopping
logic is the one in [Run 214](run214.md), with coefficient blocks
in place of single digits. One does not need the omitted top digits.

## Scope without a growing coefficient source

At m=1, j=2, it suffices that h≥K√(X log X) for a sufficiently
large absolute K, with the respective logarithmic count condition.
The resulting upper bound is O(X³/h). Thus even ordinary
multiplicity one beats X/log²X for this purpose. The old
X/log²X threshold had advantages for the radius, and the
[endpoint trades](lit214.md) can improve it in that denser case.

For any fixed θ<1/2 there is also a barrier to inferring a
nontrivial central interval from the unscaled primes alone.
Take h=⌊X^θ⌋ and choose a power of two d with 2h<d≤4h.
By the prime number theorem and pigeonhole some reduced class
modulo d contains ≫X/(h log X)>h primes in [X,2X).
Select h of them. Their subset sums occupy at most h+1 classes
modulo d according to the cardinality selected. No interval of
d consecutive integers is covered, even though the total is ≫hX.
This is a barrier only to the initial prime-only argument.
It does not preclude a more elaborate construction using other
divisors. The multiset improvement above requires an actual
covered cofactor and cannot pay for a target below the least prime.
