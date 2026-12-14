# A common divisor outside a small exceptional set

Let W_B be all weird integers N with no prime divisor below B.
Write e(N)=σ(N)−2N, A=2^0.55802=1.472247… and
K=2A/√3=1.7000047…. Use upper natural density among all
positive integers, and let B tend to infinity. Then

    upper density W_B ≤ exp(−(A−o(1))B²).

More precisely, for each sufficiently large B there is one integer
b=b(B)≥exp((A−o(1))B²) such that

    upper density {N in W_B : b does not divide N}
        ≤ exp(−(1.7−o(1))B²).

The same b divides **every** member with log(N/e(N))≤1.7 B².
No upper bound on N or on its prime count is imposed. The exceptional
bound is absolute. There is no claim that the exceptions form a small
proportion of W_B, which could even be empty.

This uses [the shifted-prime estimate](pairmajor.md) and prior
interval results. It is an asymptotic argument for review, without
an effective starting B or a Lean verification.

## Rigidity of almost perfect ratios of either sign

Consider any B-rough integers m with

    B²/2 ≤ log m ≤ (1.7+o(1))B²,   0<|σ(m)−2m|≤B^110.

All asymptotic envelopes here are uniform. We claim all such m
eventually have the same ratio σ(m)/m. The argument also works
with any fixed coefficient strictly below K in the upper bound.

Take two, with errors d₁,d₂. If the ratios differ then
d₁m₂−d₂m₁ is nonzero. Apply [the determinant](taildet.md) with
w=1, valid regardless of signs. Writing i,j for the two exponents
at each prime p, we get

    Σ (min(i,j)+gcd(i+1,j+1)−1) log p ≤ (1.7+o(1))B².

Each integer has index 2+o(1/log B) and at most 110 primes in
common with its divisor sum. Put X=√3 A B², λ=1/(X log X).
By pairmajor and [roughcost](roughcost.md), on each fixed relative
subinterval of (0,X] a fraction at least α−o(1), α=.55802, of
the primes can be required to have even exponent in **both**
integers, counting absence as zero. Indeed use the same sources with
a prime divisor r>B of p+1. Discard receivers above X^(1−δ) by
the endpoint sieve, then discard the union of the two missing or
shared receiver sets below it. Each costs o_δ(1) in source proportion
by Brun–Titchmarsh and the reciprocal bound O(1/log B) for missing
primes. Send δ down to zero. This uses a common source set, so the
fraction does not get squared.

Set c=2 at those primes and 1 otherwise. The two exponents plus
the determinant weight are at least c for union membership plus 3c
for intersection membership. In fact if both are positive and equal
the sum is 4i. If unequal the larger is at least 2c and the smaller
at least c. Consequently the weighted log cost is at most
(5.1+o(1))B². For u(p)=log(p/(p−1)), saturation gives

    2 log 2 ≤ λ(5.1+o(1))B²
                + Σ_{p≥B} [(u−λc log p)_+ + (u−3λc log p)_+]
                + o(1/log B).

With c=1 throughout, the sum is
2 log 2 + (2 log(√3 A)−log 3−2+o(1))/log X by the two cutoff
expansions in taildet. Doubling c subtracts at least
(2α log 2−o(1))/log X. Indeed for either multiplier j=1,3 use
lower Riemann sums as in pairmajor on 0<t=p/X≤1/j, where the
saving times X tends to min(j,1/t−j) with integral log 2.
Thus 5.1≥2√3 A−o(1), contrary to K>1.7.

Let b be the denominator in lowest terms of the common ratio.
Each m is divisible by b, and b≥m/B^110. Also log m≥(A−o(1))B²
by the single-integer cost argument of pairmajor, using just its
near-abundance and common-factor hypotheses. If there are no such m,
choose b=ceil(exp(A B²)). The [rough reduction](roughglobal.md)
gives the promised pointwise conclusion: in the stated relative
range its only possible final case supplies a full-power divisor m
with absolute nonzero error O(B^103) and log m≤log(N/e)+O(log B).
The initial dense product there already has log size ≥(1−o(1))B².
For definiteness the upper envelope in this proof can be taken as
1.7 B²+B in logs.

## A simultaneous bound on all prime tails

Outside a set of upper density exp(−Ω(B² log B)), for every
dyadic z≥B² we have

    Σ_{p|N, p≥z} 1/p ≤ 4J/z,      J=ceil(B²).

Indeed at a violation the sum over ordered J-tuples of distinct
such primes of their reciprocal products is at least (3J/z)^J,
by successive extension. Its mean up to any cutoff is at most
(Σ_{p≥z} 1/p²)^J ≤ (C/(z log z))^J by counting multiples
and the prime number theorem. Sum (C/(3J log z))^J over all
dyadic z. The estimate is uniform in the counting cutoff, so the
infinite union causes no interchange of upper densities. We may use
the bound with constant 8 at real z≥2B².

Restrict henceforth to W_B satisfying this bound. Take
Y=B²(log B)^5 and let C be the part of N supported through Y,
including full powers. The omitted log index is O(1/log⁵ B),
so I(C)≥2−o(1/log B).

## Finding a near-perfect prefix

As in roughcost, a dyadic band [P,2P) of C contains ≫P/log B
primes by pigeonholing the reciprocal sum. Its full-power product
M has log M≫B and carries the [proper divisor interval](../rough_pair_digits.md)
of radius R≤P⁶≤B^13 eventually. Its proper total T(M)=σ(M)−M
is ≫M/log B. Lift the proper M digits through C/M as in roughcost:
their gap is at most R+1, the initial width exceeds Y(R+1), and
successive scales join. Append the omitted M times proper divisors
of C/M, each at most C/B, fitting into width ≫C/log B.
Hence proper C sums cover [R,T(C)−R].

Continue through fresh full powers in increasing prime order while
the current length T(m)−2R+1 is at least (R+1) times the next prime.
The [interval lift](linearrough.md) preserves R since T(m)≥0.9m.
Stop at the first failure, or at N. If the current m is abundant
its excess must be below R, since otherwise complementing an interval
representation and scaling represents N. Equality I(m)=2 is likewise
impossible. If deficient, the next prime is ≫m/B^13. The simultaneous
tail bound gives log I(N/m)=O(B^15/m). It follows in every case that

    0<|σ(m)−2m|≤B^20,      0<I(N)−2≤B^20/m

eventually. In particular gcd(C,σ(C)) divides the error because
C is a full-power divisor of m. Hence log C≥(A−o(1))B² by
the single-integer cost argument again (larger C already suffice).
If m≤T=exp(1.7 B²), rigidity applies and b divides N.

## Summing larger prefixes

For Y-smooth C and fixed λ in (0,1), the Euler product gives

    Σ C^(−λ) = exp(O_λ(Y^(1−λ))) = exp(o(B²)).

Thus the sum of 1/C for C≥exp(t B²) is at most
exp(−(t−o(1))B²) for each fixed t>0, by sending λ down to zero.
There are exp(o(B²)) possible C≤T by the same argument. Discard
C>T at the required density cost by counting multiples.

Set R₀=exp(exp(0.6 B²)). For T<m≤R₀ write m=Cv. With
d=σ(m)−2m we have 2Cv≡−d modulo σ(C). This fixes v in a
single class modulo Q=σ(C)/gcd(2C,σ(C))≥C/(2B^20) if soluble,
since the gcd divides d. For v>T/C up to R₀, isolate the first
term and sum reciprocals in this class. The density cost of
multiples of all such Cv is at most

    1/T + (1+log R₀)/(CQ).

The second term is at most exp(−(2A−0.6−o(1))B²), with
2A−0.6>1.7. Sum over exp(o(B²)) choices of C and polynomially
many signed errors d.

## An interval narrow enough to isolate one prime

For m>R₀, we have 2<I(N)≤2+B^20/R₀. Put Z=exp(2B²)
and V=R₀^(1/4). Numbers divisible by a square of a prime ≥Z
cost O(1/Z) in upper density. If some prime p in [Z,V] divides
N exactly once, write N=ap. For fixed a, I(a)(1+1/p) lies in
that narrow interval for at most one p, since distinct values
are separated by at least 1/V². Thus through any cutoff x there
are at most x/Z such numbers.

Finally if no prime of [Z,V] occurs, for each fixed C the density
of multiples avoiding the interval is exactly

    (1/C) ∏_{Z≤p≤V}(1−1/p) ≪ (1/C) log Z/log V

by CRT and Mertens, as Z>Y. Sum over C with the lower size bound.
The resulting exponent coefficient is A+0.6>1.7. This proves the
exceptional estimate. Adding the multiples of b gives the first bound.

## Checks and scope

[Finite controls](roughdensity.py) · [Output](roughdensity.log).
The tests check the strict numerical threshold by integer powers,
the local weight inequality, ordered moments, congruence sums and
prime isolation. They do not verify the analytic inputs or the
full proof. A single admissible common divisor and the exceptional
set both remain possible. The estimate as B grows cannot settle
existence for fixed B.
