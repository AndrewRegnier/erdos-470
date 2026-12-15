# Run 261 — Rank-eight cancellation with smallest prime 3

The search starts with either 3,5 or 3,7 and forms
deficient seven-prime cores. It targets completions whose
excess is close to 200 by rounding a linear cancellation to
nearby primes. It also tests the first power at which the
largest prime below the saturation endpoint reaches excess 200.
Each tested excess is checked for payment by distinct proper
divisors.

## Results

All 304,633 sampled rank-eight excesses in the two completed
windows were paid. None required the full interval fallback.
These are selected samples. The rank-eight case with smallest
prime 3 remains open.

| First primes | Caps for positions 3–6 and 7 | Deficient rank-six bases | Deficient rank-seven cores | Tested excesses | Smallest tested excess |
|---|---:|---:|---:|---:|---:|
| 3,5 | 31, 499 | 1,233 | 177,880 | 241,178 | 3,210 |
| 3,7 | 23, 199 | 513 | 44,815 | 63,455 | 7,674 |

There were 688,351 eligible completions before the excess
size cutoff in the first window and 170,199 in the second.
The two wider 3,7 attempts stopped on the time limit. The
31,499 attempt reached a paid excess of 7,602. [First completed log](three261-five.log)
· [Second completed log](three261-seven.log)
· [31,499 partial log](three261-seven-partial.log)
· [29,257 partial log](three261-seven-mid-partial.log)

The smallest excess from either completed window is
3,210 for $510006065595$. Its rank-seven core is
$116148045$, with deficiency 52,890 and last prime 4,391.
The excess is $1495+667+611+437$. The [independent Python
check](three261-check.py) verifies the primality, excess
and payment of the smallest entry in each log.
[Payment log](three261-check.log)

## Cancellation

For a deficient core $m$, write $S=\sigma(m)$ and
$D=2m-S$. For a fresh prime $q$ and $N=mq^b$,

$$
E(N)=(2m-Dq)(1+q+\dots+q^{b-1})-D.
$$

The coefficient is positive for any abundant completion. In
particular the last prime is at most $\lfloor(2m-1)/D\rfloor$.
At $b=1$, the expression is $S-Dq$. Test the four largest
primes $q>p_7$ at or below $\lfloor(S-200)/D\rfloor$, and
also the largest prime $q>p_7$ at or below the saturation
endpoint. If the latter has excess below 200, raise its
exponent until it reaches the threshold. The increasing
geometric sum guarantees termination. An endpoint that
also belongs to the four-prime sample is tested once.

The exponents of the first two primes range from 1 to 8, the
third from 1 to 4, the next three from 1 to 2, and the
penultimate from 1 to 10. The four primes in positions 3–6
share a family-specific cap. A prefix is retained only if
its abundancy index is below two. A branch can stop if even
saturating the remaining positions using the smallest
available primes leaves the index at most two. The search
keeps saturation endpoints through $10^{12}$ and checks
payment when $200\le E<2^{64}$.

The [C++ implementation](three261.cpp) checks primality
deterministically in this range and uses GMP for the excess
arithmetic. For payment it enumerates the proper divisors up
to $E$. It tries distinct large divisors greedily and uses an
exact bitset for small divisors. If that fails, the program
merges successive translations of the full set of reachable
intervals, truncated at $E$. Complementation converts a
payment of $E$ into one of $N$. A missing payment in that
test would certify weirdness.

## Reproduction

The searches ran serially with priority 19 on DrewDesktop
Ubuntu WSL. The compiler used the GMP headers already staged
for Run 260 and Ubuntu's GMP runtime.

```sh
nice -n 19 g++ -std=c++20 -O3 -Wall -Wextra -I../hunt260 three261.cpp -l:libgmp.so.10 -o three261
nice -n 19 timeout 28 ./three261 5 31 499
nice -n 19 timeout 32 ./three261 7 31 499
nice -n 19 timeout 28 ./three261 7 29 257
nice -n 19 timeout 20 ./three261 7 23 199
```
