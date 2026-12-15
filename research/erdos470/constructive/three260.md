# Run 260 — First saturation crossings with second prime 7 or 11

For an increasing list of odd primes $p_1,\dots,p_k$, put
$v=\prod_i p_i$ and $n=\prod_i(p_i-1)$. The ratio $v/n$
is the supremum of the abundancy indices attainable on that
support, for unrestricted exponents and also for even exponents.
A first saturation crossing has $v>2n$, with the ratio below
two on the prefix that deletes the largest prime.

| Number of primes | First two primes 3, 7 | First two primes 3, 11 |
|---:|---:|---:|
| 4 | 6 | 0 |
| 5 | 155 | 1 |
| 6 | 17,461 | 55 |
| 7 | 43,404,888 | 14,857 |
| 8 | ≥48,885,900,078 | 236,756,705 |

The rank-eight lower bound for 3, 7 counts distinct supports
with all primes at most 2,000,000 in a partial traversal. The
run reached its one-million-node budget and encountered the
nonfinal prime-table cap. The largest final-prime bound already
encountered was 6,037,023,743,999. The exact rank-seven count
for 3, 7 required counting primes through 92,159,999. The exact
rank-eight count for 3, 11 required counting through 203,116,831.
These are inclusive bounds on the last prime, which need not
themselves be prime.

## What the counts describe

Each counted support admits abundant odd squares by taking
sufficiently large even exponents. Removing any one prime
leaves saturation at most that obtained by removing the largest
prime, so every proper subsupport stays deficient regardless
of exponents. A minimal abundant divisor of an abundant
realization retains all the primes and is primitive abundant.
The minimal divisor can have odd exponents.

Both sectors have infinitely many rank-eight abundant supports.
The shorter supports $(3,7,11,13)$ and $(3,11,13,17,19)$
already saturate above two, so fix an abundant square on
either and pad it by fresh prime squares, allowing the last
prime to vary without bound. Thus a saturation test alone
cannot enumerate all abundant supports at rank eight.
The finite counts concern first crossings of this upper
bound. No exact excess or divisor subset-sum condition
is imposed, so they give no odd weird exclusion.

## Enumeration

At a deficient support set $d=2n-v>0$. Equality is
impossible since $v$ is odd. If exactly one more prime $q$
gives a first crossing then

$$
q\leq \left\lfloor\frac{2n-1}{d}\right\rfloor .
$$

Count primes from just above the preceding prime through
that bound. With $h$ remaining slots, any proposed next
prime $p$ must satisfy $dp<2nh$, since saturating all
remaining slots at $p$ overestimates their actual product
and $(1-1/p)^h\geq 1-h/p$. A sharper check uses the
next $h$ consecutive primes, starting with $p$, for the
saturation product. If even this product cannot cross,
the loop stops because advancing $p$ decreases the product.
These finite bounds apply successively at each depth.

The [program](three260.py) uses exact integer comparisons
and batches primes that give an immediate crossing. For each
completed traversal, a follow-up sieve within the same process
counts primes beyond the 2,000,000 table cap if needed for
the last slot. Any nonfinal cutoff or node-budget exhaustion
prevents an exact total from being reported.

Run on DrewDesktop Ubuntu WSL with Python 3.10 or later,
using `nice -n 19 timeout 20 python3 three260.py 2000000 1000000 4 5 6 7 8`.
The [log](three260.log) records the single implementation.
There is no independent or Lean verification.
