# Saving every fixed power of the logarithm at small excess

Let E(n)=σ(n)−2n. For every fixed A>0, uniformly for X≥3, Y≥1,

    #{n≤X : 0<E(n)≤Y, n has no perfect divisor}
        ≪_A Y √X / (log X)^A.

In particular this applies to all weird numbers, of either parity,
and to every odd solution of E(n)=2. For the latter, complementation
would represent 2 by distinct odd proper divisors, which is impossible.
This extends [multishift](multishift.md) beyond its A<1/2 restriction.
It is an ordinary proof draft for review. No priority or effective
numerical threshold is claimed.

Two consequences for every fixed C≥0:

* The sum of (log n)^C/√n over weird n with E(n)≤(log n)^C
  converges. Sum the dyadic bounds with A>2C+1. In particular
  the reciprocal square roots of odd excess-two solutions sum
  to a finite value.
* For any fixed K>0, the count through X of weird n with
  E(n)≤√n (log n)^C is O_{C,K}(X/(log X)^K), by taking A=C+K.

This does not imply finiteness or exclude isolated solutions. For
excesses larger than √X by a fixed power of X the bound is trivial.

## Reduction to a short range of repeated factors and prime counts

Work on X/2<n≤X with every proper divisor deficient. Write L=log X,
D=log L and a=A+5. Constants below may depend on A. Use the notation
and elementary estimates (1)–(3) of multishift. In particular for
any unitary divisor d with b|σ(n/d), a fixed positive integer, the
number of completions is at most

    Y(1+X/(b d²)).                                             (1)

Only multiples of gcd(2d,bσ(d)) can occur as E(n), cancelling that
factor in the progression count. Let H be the product of full powers
with exponent ≥2 and let k count primes of exponent one, called
linear primes. The case H≥√X costs O(Y X^.4 L²) as there.

Bin H in [B,2B), B<√X. For B>L^(200a) use the first binary
crossing of W=√(XB)L^(−a) among products of H with subsets of the
linear primes, smallest prime as low bit. Write the preceding value
as V and the prime turning on as p. The unit term of (1) on V costs
O(Y√X L^(−a)) per B. For p≤L^(100a) use V≥W/p and the count
O(Z/√B) for V on dyadic scale Z (sum multiples of powerful H).
The second term costs O(Y√X L^(101a)/B) per B. For larger p on
scale P use multishift (3) with G the gcd of the prefix Hw and
its divisor sum, w the product of linear primes below p. On scale
G₀ for G the V count is O(L^8 G₀ P^(−.15) Z/√B), and
V≥WG₀/(4Bk). Hence the second term costs
O(Y√X L^(9+a) P^(−.15)) per B,P,G₀. Even O(L³) triples suffice.
The unit term is charged only once per V by assigning it to one
witnessing triple, since b=1 throughout. These estimates use only
the large-p proof of multishift, whose P>L^200 condition holds.

Now B≤L^(200a). For k≥20aD use the same threshold W. In groups
K≤k<2K beginning at 20aD and doubling, the argument of multishift
with j linear primes in V gives 1/b≤2^(j+1−K) using a power of
two. The two costs per B are O(Y√X L^(−a)) for the unit term
and O(Y√X L^(a+1) K 2^(−K)) per group for the second term.
Charge each V to its least realized group as there. Thus assume

    D≤k<20aD,    H≤2L^(200a).

The lower bound follows since each linear prime is at most 2k
times H times the product of all preceding linear primes, by
saturation and deficiency. Hence n≤(2kH)^(2^k), too small for
k<D since L^(log 2) D=o(L).

## Two thresholds in one binary block

Use thresholds W₋=√X L^(−a) and W₊=√X L^a. Let V be the value
just before the first crossing of W₋. For any increasing step of
the traversal the ratio is at most 2Hk, by the same saturation
bound. In particular V≥W₋/(2Hk).

Partition the binary enumeration into consecutive blocks with the
choices of linear primes above R=L^(5000a) held fixed. Consider
the block containing V. Its last value F is its maximum, including
every linear prime ≤R, and F≥V. There are two cases.

### A block that ends early

If F<W₊, then F is proper and contains all powers below R.
Consequently

    0<2−I(F)≤2k/R,    I(d)=σ(d)/d.

Indeed the omitted factors are linear primes above R. Also the
product of H with just the small linear primes is ≥R/(2k)
by the same argument and integrality. The small linear primes
alone therefore reach L^(300a). Multiply them in increasing order,
stopping at the first product Q≥L^(300a). The final prime is
≤2kH L^(300a), so Q≤L^(803a) eventually.

Given F/Q, the index I(Q) is determined in an interval of length
≤2k/R. Distinct rational values with denominators ≤L^(803a) are
separated by ≥L^(−1606a), so only one is possible. A squarefree
integer is determined by its index: cancel common primes in two
representations, then the largest remaining prime p≥5 cannot divide
any numerator q+1 with q<p prime. This contradicts equality after
clearing denominators. For factors supported on 2,3 the four
indices 1,3/2,4/3,2 are distinct. Thus Q itself is determined.

On a dyadic scale Z for F this gives O(Z L^(−300a)) possible F.
Since √X L^(−204a)≤F≤√X L^a, (1) with b=1 costs at most
O(Y√X L^(−96a)) per scale, enough even after summing.

### A block spanning both thresholds

Otherwise take U the first value after V in that block reaching
W₊. This is possible even though the traversal need not be
monotone. Write t=n/V and u=n/U. We have

    W₋/(2Hk)≤V<W₋,       W₊≤U≤2Hk W₊.

All four divisors V,t,U,u lie between √X L^(−204a) and
√X L^(204a) eventually. V and U contain precisely the same
linear primes above R, and likewise t and u.

## Large divisibility or a rare set of integers

Choose a finite set S of primes depending only on a. Put

    M(d)=∏_{r>R prime of exact exponent one in d}
          ∏_{ℓ in S, ℓ divides r+1} ℓ.

Then M(d)|σ(d). For the four divisors there are ≤(1+20aD)^|S|
possible M values, hence L^o(1). Also M(V)=M(U) and M(t)=M(u).

If M(t)>L^(600a), count by V with b=M(t) in (1). Since V<W₋
the unit term costs Y√X L^(−a+o(1)) and the second costs at
most Y√X L^(−396a+o(1)). If M(V)>L^(600a), count instead by
u≤X/W₊ with b=M(U). The very same bounds hold. This flexibility
is why both thresholds are used.

Otherwise V and t both have M≤L^(600a). At least one of them
contains ≥D/2 linear primes. On each dyadic scale Z the count of
such integers d is at most

    Z L^(−500a+o(1)).                                         (2)

To see this let j(d) count exact exponent-one primes. Choose
z=exp(1100a) and use the multiplicative weight and its
prime mean over units modulo the product of S

    f(d)=z^j(d) M(d)^(−1/100),
    μ=z ∏_{ℓ in S} (1−(1−ℓ^(−1/100))/(ℓ−1)) < 1,

where S is chosen large enough by divergence of the reciprocal
prime sum. The formula for μ follows by CRT, since the probabilities
of r≡−1 modulo ℓ are independently 1/(ℓ−1) among units. All
choices are fixed before taking X large. The prime number theorem
in fixed progressions gives ∑_{r≤2Z prime} f(r)/r≤(μ+o(1))D,
since the primes up to R cost O_a(log D). Since f(r^i)=1 for i≥2, the Euler product
bounds ∑_{Z≤d<2Z} f(d) by 2Z ∑_{d≤2Z} f(d)/d ≤ Z L^(1+o(1)).
But the integers under consideration have f(d)≥L^(550a−6a).
This proves (2). There is no uniform prime theorem for growing
moduli involved.

Applying (1) to that side with b=1 costs at most
Y√X L^(−296a+o(1)) per scale. This finishes the primitive count.

## Scope and checks

Sum dyadic intervals, then write an abundant n without a perfect
divisor as tm with m minimal abundant. Since E(n)≥tE(m), use
the primitive bound with X/t,Y/t and sum with weights t^(−3/2).
For t≤√X the logarithms are comparable. For larger t the tail
O(X^(−1/4)) absorbs any fixed logarithmic power, using the trivial
bounded-argument estimate when necessary. A weird number cannot
have a perfect divisor, by scaling.

logpowers.py checks both block outcomes, squarefree index uniqueness
below 50,000, the transfer of large primes, and finite CRT means.
The finite tests do not certify the asymptotics or the dependencies.
No Lean verification.
