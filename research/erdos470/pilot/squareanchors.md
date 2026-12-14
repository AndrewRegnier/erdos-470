# No odd weird square through 10^60 divisible by 15 or 21

Suppose N≤10^60 is an odd weird square and 3 divides N.
Then neither 5 nor 7 divides N. This is a computer-assisted argument
for every excess and any number of distinct primes. It uses the
[small odd excess exclusion](oddprimegap.md), with no reliance on
the separate almost-perfect search. No Lean verification is claimed.

## First three primes

Two prime bases cannot give abundance since (3/2)(5/4)<2.
The bitset for 11025=3²5²7² represents 11025 by proper divisors,
so every multiple is pseudoperfect by scaling. Let the second prime
be l=5 or 7 and the third p≥11. For each of 3 and l classify the
exponent as exactly two (label 2) or even ≥4 (label 4).
The table bounds p by P.

| l | labels 2,2 | 2,4 | 4,2 | 4,4 |
|---|---:|---:|---:|---:|
| 5 | 96 | 113 | 149 | 181 |
| 7 | 58 | 58 | 72 | 72 |

To check each entry start at 3^a l^b with the indicated labels.
Use exact index σ(q²)/q² for label 2 and the upper bound q/(q−1)
for label 4. Append consecutive primes above P, at squared size
cost and saturated index, until the next would exceed 10^60.
The final index bound is ≤2 in all eight cases. This overestimates
any index with third prime above P by coordinatewise comparison.

## A persistent interval

Use seed m=3^a l^b p except at (l,a,b,p)=(7,2,2,53) where
we use p² instead of p. Write T=σ(m)−m. Compute the bitset
of subset sums of proper divisors by starting at 1 and replacing
B by B OR (B shifted left by t) for each weight t. Let c be one
more than the largest missing sum in [0,T/2]. There is always a
missing 2. By reflection [c,T−c] is covered. The checks give

| l | seeds | W=T−2c+1 at least | largest consecutive difference at most G |
|---|---:|---:|---:|
| 5 | 115 | 0.77m | 2 |
| 7 | 56 | 0.60m | 8 |

The difference bound follows by inserting sorted weights t.
An existing set of total R and its translate by t have largest
consecutive difference at most the larger of the old bound and
t−R. Write w for the width coefficient. Along increases by
divisibility with c fixed, W/m=σ(m)/m−1−(2c−1)/m is nondecreasing.

Raise the three exponents to their actual values first. As in
[fiveodd](fiveodd.md), at each raisable seed coordinate q with
m=C q^j, check the list consisting of m and q^(j+1) times
each proper divisor of C. In increasing order each entry is at
most W plus the total already inserted, and the list total is
at least qm/3. For a current multiple M=mv the v-scaled list
is among the new proper divisors of qM relative to M. The first
kind is M and the others have full q valuation. Hence they fit
by the width ratio bound. All other new weights fit since each
is ≤qM/3. The interval extends with the same c. Old sums below
c persist, so gaps there cannot increase, and the high end follows
by reflection. This also justifies the difference bound at each step.

For a fresh prime q with qG≤W, insert proper-divisor digits of the
current m at scales q through q^j for the desired full power q^j.
The first scale joins by the gap bound. Each next scale joins since
after scale q^i the width is at least q^i T and T≥W. Insert the
remaining weights m through m q^(j−1) at powers of q, which fit
since qT≥m. Thus the same invariant holds for every such extension.

## No gap too large

Take a deficient square prefix m on at least three primes and write
D=2m−σ(m). Suppose k≥1 fresh primes remain, starting at q.
Abundance requires Dq<2km by bounding the tail index by the
product of r/(r−1) and using ∏(1−1/r)≥1−k/q.
If qG>W then q>wm/G. Since N≥m q^(2k), this implies m<10^21
in both cases. For l=5, m≥27225 gives q>10000 and k≤6,
so D<12·2/0.77<32. For l=7, m≥53361 gives q>4000
and k≤7, so D<14·8/0.60<187.

The function go excludes every positive D≤31 and D≤187 respectively
at such prefixes. Enumerate powers of 3 and l and one to ten
further distinct primes ≥11, all exponents positive even. Eleven
further primes already exceed the size limit even using 11² each.
At a partial product n, set s=σ(n), d=2n−s. Every divisor of a
deficient target is deficient, so d>0 and the next prime q>s/d.
With k remaining, the size is at least n q^(2k). If the upper index
(s/n)(q/(q−1))^k is below 2, the gap to 2 times this minimum
size bounds the final deficiency below. This lower bound increases
with q, giving the break test. With k≥2, q≤(10^21/n)^(1/4).
For k=1 enumerate primes through the deficiency cap, then use

    D = d + (dq−2n)(1+q+⋯+q^(j−1))

for the last power q^j. Above the cap the coefficient cannot be
positive, so s/d<q≤2n/d, giving just floor(2n/d).
The two searches visited 29,075 and 21,609 nodes.

## Missing sums

Stop at the first abundant square prefix after assigning the first
three full powers and then adjoining full powers in order. It is
itself weird, since a representation would scale to N. Its excess
E is odd and exceeds 31 by [oddprimegap](oddprimegap.md).
It is below the high edge T−c since the prefix exceeds c.
It must therefore be one of the seed's missing odd sums below c.

For l=5 every such hole has a=2, so 13 divides the final divisor
sum. If b=2 then 31 does also. Reject a nonsquare −2E modulo
either known prime, since (2√N')²≡−2E modulo σ(N') for the
abundant prefix N'. This leaves 34 rows. For l=7 retain all 96
rows. The maximum E tested is 2563, below the smallest possible
three-prime square prefix in either case.

Enumerate all actual even exponents at 3,l,p in each row under
the size ceiling. Check the three-prime product directly if abundant.
At each deficient prefix n skip the branch if E is already attained,
and skip a fresh q if E−q is already attained for q≤E. All such
weights are proper divisors since n>E. Again q>s/d, because a
nondeficient nq gives nq² excess at least s>E. For the last prime
saturation forces q<2n/d and thus q=floor(s/d)+1, with q|s−E.
Test every even power. For two or more primes left, append successive
primes from q at saturated index until at least two are used and
the index exceeds 2. This bounds the necessary count below and
hence the product below by the corresponding product of squares.
Failure on size persists for larger q. Try all even q powers
consistent with this bound, stopping at nondeficiency because a
further fresh prime would add at least the current divisor sum
to the excess.

Each fixed local sum h divides σ(N'). Remove all prime factors
of E from h before requiring Jacobi symbol +1 for −2E on the
remainder. A common factor of n and σ(n) must divide E, also
across factors of n. For l=7 the program additionally collects
proven prime factors of the stripped sums with multiplicities,
giving M|σ(n). It rejects nonsquares and lifts square roots of
−2E to each retained prime power. Combining all signs by CRT
and dividing by 2√n modulo M must permit a residue at most
floor(√(10^60/n)) for √(N'/n). This is valid since M is coprime
to 2nE. Every retained local root is checked on its prime power.
Partial factorization can weaken this filter.

## Replay

Use python-flint with assertions enabled in this directory.
The two scripts share the deficiency and exact excess search.
The node cap raises an exception if exhausted. Both replays
completed, with 90,328 and 27,673 exact excess nodes respectively.

    python3 -B fifteen.py
    python3 -B twentyone.py

[15 checker](fifteen.py) · [15 log](fifteen.log) ·
[21 checker](twentyone.py) · [21 log](twentyone.log).
Square candidates avoiding both anchors, larger candidates and
nonsquares remain outside this exclusion.
