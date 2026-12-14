# Run 216 — Exact low-excess minima at least primes 3, 5, 7 and 11

For odd abundant N write P for its least prime, Q for its largest
and E=σ(N)−2N. The [serial WSL search](small216.py) and its
[output](small216.log) give the following exact minima over the
indicated inclusive ranges. Every exponent allowed by the size bound
is included.

| P | Bound on N | First crossings | Minimum E |
|---:|---:|---:|---:|
| 3 | 10¹³ | 31,362,192 | 6 |
| 5 | 10¹⁷ | 3,752,698 | 7,996,450 |
| 7 | 10³¹ | 12,644,300 | 44,852,709,445,279,826,398 |
| 11 | 10⁵⁷ | 6,723,127 | 7118967300613066030023839271787861073130073762 |
| ≥13 | 10⁵⁷ | 0 | No abundant input |

The middle two rows reproduce the [previous dual runs](replay215.md).
The other rows have one implementation. There is no example with
E<P or E<2P. The **only** examples with E<P² in this table are

    8925 = 3·5²·7·17,   32445 = 3²·5·7·103,   442365 = 3·5·7·11·383.

All have E=6=2P. All are pseudoperfect by 6=1+5 and complementation.
In particular 8925 is a primitive abundant simultaneous-floor example
with E<Q at the minimum ratio in the table. Deleting a single copy
of 3,5,7,17 leaves divisor sums 4464,3456,2232,992 respectively,
all strictly below twice the remaining number. Deleting their full
powers gives cofactors 2975,357,1275,525 with deficiencies
1486,138,318,58 respectively. Each (p+2)E is less than twice
the corresponding cofactor. This confirms [the floor conditions](Rigid213.lean)
do not rule out E=2P. The [simultaneous example in Run 215](run215.md)
had E=10P. No conclusion for unrestricted N follows.

## Enumeration and verification

Start at 1, introduce distinct primes in increasing order, and raise
the current prime to each allowed exponent. Stop at the first
nondeficient index. Every traversed crossing is strictly abundant.
Any multiple rM of a first crossing has E(rM)≥rE(M) since the
scaled divisors of M form a subset of the divisors of rM. Thus the
minimum is found at a first crossing and a nontrivial odd multiple
of a crossing contributes at least three times its excess.

At a deficient node n with s=σ(n), d=2n−s, the linear excess at a
fresh prime q is s−qd. The linear crossings have q≤min(s/d,U/n)
for size bound U. Count that entire interval by binary search, but
test only its largest eligible prime since the excess decreases
strictly with q. The assertion E>0 there rules out equality throughout.
All three reported small endpoints have final exponent one and
preceding deficiencies 58,6,6 respectively. Each earlier eligible
prime in its interval gives at least 2d more excess. This excludes
any additional crossings below 9 in the first row.

For all higher exponents the recurrence σ(np^(a+1))=pσ(np^a)+s
is exact. After the linear crossings, any completion starting with p
costs at least np². Bound each remaining support by packing the
smallest consecutive primes from p until their product would exceed
U/n, multiplying the index by q/(q−1) for each. These smallest primes
are coordinatewise no larger than the actual support. Their count
bounds the feasible support size, and the index multiplier bounds
all exponents. Stop this bound early if it already exceeds two.
Failure at p excludes all later primes as well. The initial saturation
test at 13 fails for U=10⁵⁷, excluding every larger least prime too.
An empty sieve suffix, an out-of-table linear endpoint and a packing
that exhausts the sieve are treated as errors. The prime table is
therefore an implementation detail, not an added mathematical cutoff.

Run serially with Python assertions enabled.

    python3 -B small216.py 3:13 5:17 7:31 11:57 13:57
