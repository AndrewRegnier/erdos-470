# Counting by the odd part of the divisor sum

Let C(n) be the odd part of σ(n). For T≥2 and Y≥1, the number of
odd weird n with positive excess at most Y and C(n)≤T is

    O(Y √T (log(2YT))^A)

for some absolute A. There is **no size cutoff on n**. In particular
the number of odd solutions of σ(n)=2n+2 with oddpart(n+1)≤T is
O(√T (log(2T))^A). These are counts of integers, even if several
have the same odd part. The result permits isolated solutions and
does not imply existence. This is an ordinary proof without a priority
claim or Lean verification.

A stronger algorithmic version produces a superset of all the targets
in Y √T times a polynomial in log(2YT) bit operations, counting
duplicates. Deciding which outputs really work, including any
necessary integer factorizations, is outside that bound.

## Height and a weighted sum

Use the [odd-part size bound](../oddpart_size.md). For
J=ceil(log₂(2YT)) we may take B=12J²+33J+9, so n<2^B.
Below we only require odd abundance, no perfect divisor, and this
bit bound. Weirdness excludes perfect divisors by scaling. For excess
two an odd number cannot represent 2 by distinct positive divisors,
and complementation proves weirdness.

Put W(u)=√(u C(u)), multiplicative on coprime factors. We need

    ∑_{W(R)≤√T, R odd} 1/W(R) ≪ (log(2T))^C₀                (1)

for an absolute C₀. Expand the Euler product allowing local powers
with W(p^a)≤√T. Even a≥2 give W≥p^a. For a=2j−1≥3 the odd part
of 1+p²+⋯+p^(2j−2) is at least p^(2j−2)/j by the doubling
argument in [oddpart inverse](../oddpart_inverse.md). Thus
1/W(p^a)≤√j p^(−2j+3/2), summable over j≥2 and primes.

For a=1 write p+1=2^i c, c odd. Then 1/W(p)≤√2·2^(−i/2)/c.
For fixed i, in 2^j≤c<2^(j+1), j≥1, the number of such primes is
O(2^j/j) by the Brun–Titchmarsh inequality for primes up to
2^(i+j+1) in the class −1 modulo 2^i. The constant is absolute
since φ(2^i)=2^(i−1). Include c=1 separately. Since c≤T, the
sum over j and i is O(log log(3T)), proving (1) by exponentiation.
In particular there are at most √T times the right side of (1)
possible R.

## Counting completions

Given a full-power subproduct V of n, put c=C(V). Write
σ(n)=2^j c u, with u odd and 1≤u≤T/c. For e=σ(n)−2n we require

    2^j c u ≡ e mod V.

For fixed j, the gcd G of the coefficient and V must divide e.
There are at most Y/G such e. Each leaves one residue class for u
modulo V/G, and (e,u,j) determines n. Hence there are at most

    Y (1 + T/W(V)²)                                         (2)

choices per j. We use 0≤j≤2B since σ(n)≤n². This count works
even for a proposed pair V,c without knowing the factorization of V,
with Vc in place of W(V)².

## Crossing the threshold

If W(n)<√T use (1) directly. Otherwise visit subproducts of the
full powers of n in binary order with the smallest prime at the low
bit. The first transition across √T has the form

    U R  →  p^a R,     W(U)W(R)<√T≤W(p^a)W(R),

where U is the entire prefix on primes below p, R is unchanged, and
a is the exact exponent. The values need not be monotone. This uses
the [binary transition](crossmesh.md) with a different weight.

Fix R and write Z=W(R)². If p≤√(T/Z), enumerate p and the at most
B exponents. With V=p^a R the bound (2) is ≤2Y. Summed over j this
costs O(B² Y √T/W(R)).

Otherwise p>√(T/Z). If U is abundant, scaling its proper divisors
gives e≥n/U. Thus all such n are covered by enumerating every
W(U)≤√T and multiplying by integers through Y, once globally.
The perfect case is excluded.

In the deficient case put D=2U−σ(U)>0 and c=C(U). Abundance
and saturation of the remaining at most B primes give

    D/(2U) < 1−∏_{r|n/U prime}(1−1/r) ≤ B/p.

Consequently D√(T/Z)<2BU, whereas Uc<T/Z. Combining gives

    Dc < 2B √(T/Z).

Enumerate all positive pairs D,c below this product bound. Each
has at most B+2 possible U since 2U=2^i c+D and σ(U)<2U.
Include U=1, D=c=1. Keep only candidates passing the preceding
inequalities, relaxing strictness in the first to allow equality.
For V=UR we propose C(V)=c C(R), and (2) costs at most

    Y (1+T/(Z U c)) ≤ Y (1+2B √(T/Z)/(Dc))

per j. The sum of 1/(Dc) for Dc≤M is at most (1+log M)² and
the number of pairs is at most M(1+log M). Including i and j
therefore costs Y √T/W(R) times a polynomial in B and log(2T).
Summing using (1) proves the claim.

## Implementation and checks

[oddmesh.py](oddmesh.py) provides a reference generator with a
caller-supplied bit bound. For each i, sieve the odd c with
2^i c²≤2T for primality of 2^i c−1, removing the appropriate
residue class modulo every odd prime through √T except the prime
itself. This covers all necessary linear powers since pc≤T implies
(p+1)c≤2T. Higher powers have base ≤√T. The sieve costs
√T times a polynomial in log(2T) operations by the harmonic bound.
Sort by W² and generate products in increasing list-index order.
Each accepted extension gives a unique product. At a node the
skipped entries sharing bases with it are at most O(log²(2T)),
and the first overweight entry ends the loop. The enumeration
allows composite p in the crossing step, which only adds candidates.
No factorization of a generated candidate is required to list it.

Run python3 -B oddmesh.py from this directory. [Output](oddmesh.log).
The controls compare weighted product tables with direct divisor sums,
exercise 216 transitions on odd abundant numbers below 32768 and a
separate abundant-prefix example, and verify inclusion of every odd
abundant target below 32768 for Y=60 and T=32,180,900. These are
positive controls for coverage. The large height bound makes this
asymptotic method potentially slower at practical sizes than the
earlier inverse scan. No extension of its verified numerical cutoff
is claimed.
