# How much can the small-divisor filter discard?

Let A(X) be as in [massgrid](massgrid.md). For y=√(log X log log X)
and all sufficiently large X, with absolute positive constants c,C,

    exp(−Cy) ≤ lower density of pseudoperfect members of A(X)
             ≤ upper density of A(X) ≤ exp(−cy).

Thus even the false positives preclude any fixed inverse power of X
as an upper bound. Using A(X) for odd weird integers requires a
separate exclusion through X. This argument gives no such exclusion.

## Upper bound

Take P=floor(exp(y)). If the full P-smooth part is deficient, use
[the prime cutoff estimate](cutoffrate.md) to get exp((−1/2+o(1))y).
Otherwise that part exceeds X. With α=log log X/(2y), its α moment
under the finite prime law is

    ∏_{p≤P} (1−1/p)/(1−p^(α−1)) = exp(o(y)).

Indeed the log is O(∑ p^(α−1)). Up to exp(1/α) this is O(log y)
by Mertens. Beyond that, partial summation with π(t)≪t/log t
gives O(exp(αy)+∫₁^{αy} exp(v)/v dv)=O(√log X).
Markov costs X^(−α)=exp(−y/2).

## Keeping a representable interval

Start b=315, I(b)=σ(b)/b=624/315, T=σ(b)−b. Subset sums of proper
divisors cover [3,T−3] and have maximum successive gap two, by
[direct enumeration](massfloor.py). For a fresh prime r with
2r≤T−5 and rT>b, add r times the proper digits to the old digits.
The translated intervals join since successive shifts differ by
at most 2r. This covers [3,(r+1)T−3]. Insert b as well, extending
the upper endpoint by b since (r+1)T−5≥b. These are exactly the
proper digits of br, and 0,1 and their reflections retain gap ≤2.

As a finite example the successive primes 107, 3761, 828547,
31455630509 give 3303795892029964508085615. The [check](massfloor.log)
verifies primality, insertion, excess 102690 and deficiency upon
removing any one prime factor. Represent the excess and take the
complement to represent the number. Thus this belongs to A(10²¹).

## Construction for arbitrary large X

Put Y=exp(y), k=ceil(log X/y), U=2 exp(−k/Y). While
x=I(b)/(U−I(b)) is below Y/4, append a prime r>x. Initially x>104.
For x above a fixed sufficiently large threshold choose r in
[x+x^0.55,x+2x^0.55] by [Baker–Harman–Pintz](https://doi.org/10.1112/plms/83.3.532)
with exponent 0.525 applied at the right endpoint. For smaller x
take a prime ≤1.21x by Nagura's theorem (apply at floor x).
Then I(br)<U and the new x is exactly x(r+1)/(r−x), exceeding 5x
and, in the large regime, lying between x^1.4 and x^1.5. Hence all
primes are fresh, below Y/2, and log b=O(y) by backwards geometric
summation in the large regime.

To verify insertion, 2b−σ(b) is a positive multiple of six throughout
this preparation. For bounded x, σ(b)/(2b−σ(b))=(1+o(1))x uniformly
since U tends to two. Thus r≤(1.21+o(1))b/3, sufficient since
T/b≥309/315. This applies up to and including the first entry into
the large regime, whose x is bounded because the preceding step
used bounded primes and I(b) stays strictly below two for those
finitely many deficient b. After any large step satisfying insertion,
the new b exceeds 2r² and the new x is ≤r^1.5, sufficient inductively.
In particular at termination b≫Y^(4/3), and

    k/Y < log(2/I(b)) ≤ (k+4)/Y.

Choose any k primes in [Y,Y(1+1/(2y))] and append in increasing order.
Their log index gain is <k/Y, so the result is deficient and exceeds
X. Append consecutive primes from (Y(1+1/(2y)),Y(1+1/y)] until first
nondeficiency. At most seven extra suffice since each of the k+7
gains is ≥(1−2/y)/Y and k/y tends to zero. All insertions fit.
Equality is impossible since 13 divides 624 and is absent from the
number since every appended prime exceeds 104.

The final n has positive excess divisible by six and at most
T(n)−3, so it is pseudoperfect. Removing the last prime gives a
deficient number. Removing any smaller appended prime decreases
the index even more, and removing one factor of 315 decreases it
by a fixed proportion. Thus every proper divisor is deficient.

The prime number theorem with classical remainder supplies ≫Y/y²
primes in each half. The choices are distinguishable from n, so
there are at least (const·Y/(ky²))^k = exp(log X−O(y)) possibilities
in the lower-bound sense. Each has log n≤log X+O(y). Require the
full X-smooth part to be exactly n, possible since 2Y<X. These
disjoint events have densities ∏_{p≤X}(1−1/p)/n ≫ 1/(n log X)
by Mertens. Every member is odd and pseudoperfect by scaling, and
all its divisors through X divide n properly. Summing proves the
lower bound. This asymptotic proof is for review, outside Lean.
