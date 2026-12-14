# A growing logarithmic exponent for small excess

Write L=log X, D=log L, T=log log D, all natural. For X sufficiently
large and uniformly in Y≥1 the count of abundant n≤X without a
perfect divisor and with σ(n)−2n≤Y is at most

    Y √X exp(−D (T−log T)/(2 log 2) + O(D)).                  (1)

In particular this holds for weird numbers of either parity and for
all odd solutions of σ(n)=2n+2. The coefficient 1/(2 log 2) is
approximately .72135. Here T is the fourth iterated logarithm of X.
The exponent in the denominator as a power of log X now grows
explicitly, improving the arbitrary fixed powers of [logpowers](logpowers.md).
For instance, for each fixed c<1/(2 log 2) the sum over odd excess-two
solutions n sufficiently large of

    exp(c (log log n)(log log log log n)) / √n

converges by dyadic summation. None of these estimates rules out a
single example. The rate is asymptotic and the onset may be enormous.
Ordinary argument for review.

## Uniform part of the divisor selection

First restrict to X/2<n≤X with all proper divisors deficient.
Put a=T, so a→∞, aD=o(L). Take H to be the full product of
prime powers of exponent at least two, k the number of linear
primes (exponent one), and B≤H<2B a dyadic bin. Recall the
completion count for a unitary divisor d and fixed b|σ(n/d):

    Y(1+X/(b d²)).                                            (2)

Indeed only multiples of gcd(2d,bσ(d)) occur as excesses, and each
determines n/d modulo bσ(d) divided by that gcd.

Use the reduction and two thresholds in logpowers with this growing
a. Here are the uniformity details. In the following preliminary
cases the cost is at most Y√X exp(−aD+O(D)) in total.

* H≥√X costs O(Y X^.4 L²) by the powerful-divisor count there.
* For L^(200a)<B<√X use the binary crossing at √(XB)L^(−a).
  The estimates per scale tuple in logpowers, divided by Y√X, are
  O(L^(−a)), O(L^(101a)/B) and O(L^(9+a) P^(−.15)) for the
  unit term, small crossing primes and large crossing primes on
  scale P≥L^(100a)/2 respectively. The proof of [multishift](multishift.md)
  estimate (3) uses only P>L^200, ω(n)=O(L), and at most O(L)
  bins per size or exponent. There are O(L³) scale tuples.
* For smaller B and k≥20aD the same threshold gives the unit term
  above and second term O(L^(a+1) K 2^(−K)) per bin and doubling
  group K≤k<2K beginning at 20aD, by the mean divisor bound.
  The thresholds remain between H and n since aD=o(L).

Thus H≤2L^(200a) and k<20aD. Saturation at H times successive
linear primes gives n≤(2kH)^(2^k), since the next prime is at most
2k times the product so far. Taking two logs gives

    k ≥ (D−O(log D))/log 2.                                    (3)

In binary order on subsets of the linear primes (smallest prime
the low bit), multiply each subset product by H. Let V be the value
before the first crossing of √X L^(−a), and group subsets into blocks
with the choices above R=L^(5000a) fixed. Each upward step has ratio
at most 2Hk by the same saturation inequality. If the maximum F in
the block of V is below √X L^a, the short-block proof of logpowers
costs O(Y√X L^(−96a)) per scale: F contains every linear prime ≤R,
so 2−I(F)≤2k/R, and its squarefree subproduct of size between
L^(300a) and L^(803a) is recoverable from the rest by rational
spacing and uniqueness of the squarefree index. These inequalities
are uniform since k<20aD and 2·803<5000.

Otherwise the same block contains U, the first subsequent value
reaching √X L^a. Put t=n/V and u=n/U. All four sizes are within
factors L^(204a) of √X. V and U have the same linear primes above R.

## Divisors of the shifted primes

Let S be all primes through √D, Q their product. For an integer d
write j(d) for its number of linear primes and put

    M(d)=∏_{r>R linear in d} ∏_{ℓ∈S, ℓ|r+1} ℓ.

Then M(d)|σ(d), and M is multiplicative on coprime arguments.
Each M arising from a unitary divisor of n has at most
(1+20aD)^√D=exp(o(D)) possible values in total. If M(t)>L^(600a)
count by V using (2) with b=M(t). If M(V)>L^(600a) count by u
with b=M(U)=M(V). In both cases the prescribed factor is at most
√X L^(−a), and the second term after summing over it costs at most
Y√X L^(−396a) per b up to a constant. These cases again suffice.

In the rest we know the invariant

    M(n) ≤ L^(1200a).                                          (4)

In particular it holds for every unitary divisor, even after
changing the binary crossing.

## Balancing a second crossing

Cross √(XB) in the same full binary order, independently of the
first crossing. Denote the previous and next values by V₀ and U₀.
Their ratio is at most 2Hk. Use either

    d=V₀   or   d=H(n/U₀).

Both are unitary divisors because H|U₀ and the quotient n/U₀
is a product of linear primes only. Both satisfy

    √X/(8k√B) ≤ d ≤ 2√(XB).

Indeed V₀≥√(XB)/(2Hk), U₀≤2Hk√(XB), and n>X/2.
The second choice keeps H on the prescribed side, so the same
powerful-number saving applies to either choice. Write d=Hm.
The two possible m together count at least k−1 linear primes
with multiplicity: the upward step turns on one prime and turns
off zero or more. Hence at least one choice has

    j(m) ≥ (k−1)/2 ≥ D/(2 log 2)−O(log D),    M(m)≤L^(1200a).   (5)

This avoids losing the full width of the earlier threshold interval.

## A uniform weighted estimate

Put λ=1/T and z=(log D)/T. Use the nonnegative multiplicative
weight f(m)=z^j(m) M(m)^(−λ). We claim that for Z≤X,

    ∑_{m≤Z} f(m) ≤ Z exp(O(D)).                               (6)

By the Euler product for the reciprocal sum it suffices to show
∑_{r≤X prime} f(r)/r=O(D), since f(r^i)=1 for i≥2.
Primes through R cost O(z log log R)=O((log D)²)=o(D).
For larger primes use Brun–Titchmarsh in each reduced class modulo Q.
Here log Q=O(√D) by Chebyshev and R≥Q² eventually. Thus uniformly
for x≥R each class contains O(x/(φ(Q) log x)) primes through x.
Partial summation from R to X bounds the reciprocal sum per class
by O(D/φ(Q)). The mean weight on these classes by CRT is

    z ∏_{ℓ∈S} (1−(1−ℓ^(−λ))/(ℓ−1))
      ≤ z exp(−∑_{ℓ∈S} 1/ℓ + ∑_{ℓ∈S} ℓ^(−1−λ))
      ≪ z ζ(1+λ)/log D ≪ 1.

The first sum uses Mertens, and the second is at most log ζ(1+λ)
by its Euler product. This proves (6) with absolute constants.
Only an upper sieve is needed for the growing modulus.

For (5), log z=T−log T and λ log M(m)≤1200D. Consequently

    log f(m) ≥ D (T−log T)/(2 log 2) − O(D).

On a dyadic scale W for d, sum (6) with Z=2W/H over powerful H in
the bin B. The number of such d is therefore at most

    (W/√B) exp(−D (T−log T)/(2 log 2) + O(D)),

since there are O(√B) powerful H. Multiply by (2) with b=1.
Both W/√B and X/(W√B) are O(k√X) by the balanced bounds.
The O(L²) bins and factor k cost exp(O(D)). This proves (1) on
the primitive dyadic interval.

## Summation and checks

For intervals below √X apply the primitive dyadic result at each
smaller scale with the saving discarded, for total O(Y X^(1/4))
after enlarging the constant for bounded arguments. Between √X and
X, D varies by O(1), changing the exponent by O(D) at most.
For general abundant n without a perfect divisor use a minimal
abundant divisor v and n=tv. Then E(n)≥tE(v). Sum at X/t,Y/t
with weights t^(−3/2) as in logpowers, dropping the saving for
t>√X at a cost O(Y X^(1/4)). Weird numbers have no perfect divisor.

balancedrank.py checks both choices in the second crossing on
primitive abundant examples of both parities, the mass transfer,
finite CRT products, and an enclosure of 1/(2 log 2). See
balancedrank.log. These are local controls. The analytic proof
and the earlier dependencies are outside Lean.
