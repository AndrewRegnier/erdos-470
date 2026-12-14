# A two-billion-prime obstruction at quotient three

Let n=pm be odd with σ(n)=2n+2 and p prime larger than m>1.
For every prime q occurring to **exact exponent two** in m, either

    2m > 51 q⁴,

or m has more than 2,000,000,000 distinct prime divisors above
10¹⁰ and n>10^80000000000. No size assumption is needed to derive
the dichotomy. This does not address all odd weird numbers or
exclude arbitrarily large solutions. Computer-assisted argument
for review, outside Lean.

## Which quotient could be small?

By the [dominant-prime identity](oneprime.md), p=2m−3 and
σ(m)=2m−1. Thus m is an odd square prime to 3, and each prime
dividing σ(m) sees 2 as a nonzero square, so is ±1 modulo 8.
Write m=Mq², S=q²+q+1. Multiplying 2Mq²≡1 modulo S by q
shows that for a positive odd integer j,

    2M=jS+q,    σ(M)=jq²+q−1.

Indeed 2M−q>−S and is odd. Since 3 cannot divide S, q≡2
modulo 3. Since S≡±1 modulo 8, q≡5 or 7 modulo 8. As M is
an odd square prime to 3, 2M≡2 modulo 24. Substitution forces
j≡3 modulo 24. The only j below 51 are 3 and 27. Writing M=y²,

    (2jq+j+1)²−8jy²=−(j−1)(3j+1).

At j=27 the right side has 13-adic valuation one while 8j≡8
is a nonsquare modulo 13. Both variables would have to vanish
modulo 13, a contradiction. For j≥51 the first alternative holds.

## A common Pell index for j=3

Now x=3q+2 satisfies x²−6y²=−5. Put β=5+2√6. There is an
integer i, possibly negative, such that y is the coefficient
of √6 in

    (−1+√6)β^i.

In fact multiply x+y√6 by a power of β to bring it between
√(5/β) and √(5β). The conjugate is −5 divided by this value.
Thus the new positive integer coefficient of √6 is at most
√(5(5+1)/12)<2, hence one, and the rational coefficient is ±1.
The other seed 1+√6 is minus the conjugate of −1+√6, so reversing
the exponent preserves the coefficient of √6.

The primes 2,3 do not divide y. Neither does 5 since the norm
has 5-adic valuation one. For r≥7 prime dividing y, −5 is a
nonzero square modulo r. Thus r≡1,3,7,9 modulo 20. Work in
the ring of pairs modulo r with the formal square root of 6.
The order d of β divides r−(6/r) by Frobenius and norm one.
Put L=720720, g=gcd(d,L), h=d/g. For j₀=i modulo g,

    ((−1+√6)β^j₀)^h has zero coefficient of √6 modulo r.       (1)

Indeed replacing j₀ by i leaves the power unchanged and the
original element is scalar modulo r. Importantly a single residue
i modulo L works for every prime factor of y.

## Bounding the contribution through 10¹⁰

The local index of an exact prime power at r has logarithm below
1/(r−1). For r≤10⁷, [pellthree.cpp](pellthree.cpp) sieves primes
and computes d by stripping factors of r−(6/r) when the reduced
power is one. For every residue satisfying (1) it adds
ceil(10¹⁵/(r−1)) to the corresponding entry of an array indexed
by g. Summing those arrays at i modulo g and maximizing over all
L choices gives at most 423682491233164 units. This is a necessary
test, so extra accepted primes only increase the upper bound.

For 10⁷<r≤10¹⁰, [pellthreetail.cpp](pellthreetail.cpp) uses
only the four classes modulo 20, sieving odd candidates in intervals
of length 10⁶ with all primes through 10⁵. This adds at most
178323409048914 units. The combined bound is 0.602005900282078.
All pair products fit signed 64-bit integers since 7(10⁷)²<2⁶³.
Even summing the rounded weights for all integers from 2 through
10¹⁰ costs below 10¹⁵(1+log(10¹⁰))+10¹⁰, also in range.

## Remaining primes

Set B=10¹⁰. In (B,B+t] the four progressions modulo 20 with
multiples of every prime ≤71 except 2 and 5 removed have count at
most ρt+E by inclusion-exclusion, where

    ρ=(1/5)∏_{3≤r≤71 prime, r≠5}(1−1/r)<.064,    E=4·2^18.

Each term is a progression by CRT and costs at most one rounding
unit. Thus the i-th possible prime above B has r−1≥B, and
r−1≥B+(i−1−E)/.064 by applying the count through r−1.
For at most N=2·10⁹ primes the reciprocal contribution is bounded
by

    E/B + .064 log(1+N/(.064 B)) + 1/B.

Indeed discard the first E terms at cost E/B, then bound the
decreasing sum by its first term and integral.
The extra 1/B is included in the numerical check.

But q≤100000 is impossible by checking the square test and
σ(M)=3q²+q−1. Above this threshold

    I(M)=2(3q²+q−1)/(3q²+4q+3)>1.9999.

Its logarithm exceeds .693, whereas the total upper bound with
at most N remaining primes is below .6929. This proves the rank
claim. Finally n>m²≥y⁴ and y>(10¹⁰)^N, proving the size bound.

## Replay

From this directory, with assertions enabled, run

    c++ -O3 -std=c++17 pellthree.cpp -o /tmp/470pellthree
    /tmp/470pellthree >pellthree.log
    c++ -O3 -std=c++17 pellthreetail.cpp -o /tmp/470pellthreetail
    /tmp/470pellthreetail >pellthreetail.log
    python3 -B pellthree.py >pellthreechecks.log

[Head](pellthree.log) · [Tail](pellthreetail.log) · [Exact comparisons](pellthreechecks.log).
The Python check also tests (1) by direct orbits at primes through
2000 and uses rational series bounds for logs. It relies on the C++
counts at larger primes. The prime count through 10¹⁰ is a control,
not a substitute for the residue tests.
