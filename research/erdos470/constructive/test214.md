# Run 214 — Exact first-abundance searches at least primes 5 and 7

For odd abundant N write P and Q for the least and greatest prime,
and E=σ(N)−2N. The [serial search](test214.py) with [output](test214.log)
found the following exact bounds. These are single-implementation
computational results.

| P | N upper bound | First crossings | Simultaneous size tests pass | Minimum E |
|---|---:|---:|---:|---:|
| 5 | 10¹⁷ | 3,752,698 | 16,672 | 7,996,450 |
| 7 | 10³¹ | 12,644,300 | 63,529 | 44,852,709,445,279,826,398 |

In each range **every abundant N has E>Q and E>P²**. Both minima
occur at crossings passing all simultaneous size tests, namely
(p+2)E<2N/p^a for every exact prime power p^a in N. Their
factorizations are in the log. Thus simultaneous rigidity does occur,
though this search finds no instance with small absolute excess.

## Coverage

Start at 1. Append primes in increasing order starting at P, raising
the exponent one step at a time. At the first index ≥2 on a branch,
record that prefix and stop extending it, including further powers
of its last prime. This need not be a primitive abundant number.
The code requires every recorded index to be strictly above 2.
Hence an unrecorded abundant N in the range is a multiple rM
of a recorded crossing M. Scaling every divisor of M by r gives
E(N)≥rE(M), while Q(N)≤rQ(M), so the lower bounds propagate.
Every recorded Q is ≤2,000,000, below both reported minimum excesses.
The counts of simultaneous tests refer only to recorded crossings.

At a deficient prefix n with divisor sum s, if the next prime is
at least p, pack the smallest distinct primes starting at p until
a further one would exceed the size bound. Any feasible extension
contains at most that many new primes. Its index is strictly bounded
above by (s/n)∏ q/(q−1) over those packed primes. If this is ≤2,
all extensions starting there or later can be discarded. Otherwise
the program explores p at all fitting powers up to first crossing.
An assertion requires that every packing calculation finish before
the end of the prime sieve and the outer loop also fails on exhaustion.
No size restriction on Q apart from the proved packing cut was used.

The logged minima of E²/Q and E/N are determined by cross multiplication.
Simultaneous tests are checked by the size condition only, with the
actual floor equations also checked on each new record low E among
passing examples. Run with assertions enabled via

    python3 -B test214.py 7:31 5:17

The desktop WSL search used one process at nice +15 and about 55 CPU
seconds. [A separate construction](cubes214.md) establishes simultaneous
rigidity all the way to arbitrarily large least primes, still with large
absolute excess.
