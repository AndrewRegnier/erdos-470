# Run 262 — Least prime 7 through rank 15

Every odd weird number whose least prime is 7 has at least 16 distinct prime factors by the following computer-assisted argument. A separate rank-16 search checks selected supports for missing excess below 128. No size or exponent caps apply to the covered supports.

## Rank 15

Let \(u=64092011671807087969\) and \(v=32153473970601984000\) be the product of the first 14 primes starting at 7 and the product of their predecessors. The index of any number of rank at most 14 whose least prime is 7 is at most \(u/v<2\), by replacing each local factor by \(p/(p-1)\). For an abundant rank-15 number of least prime 7 with largest prime \(q\), the same argument gives
\[
  2 < (u/v)q/(q-1),\qquad q < 2v/(2v-u).
\]
Hence \(q\le299\).

Filling each prime prefix with the smallest remaining primes and requiring saturated index above two leaves 14 possible radicals \(r\) for the first 13 primes. Put \(R(m)=\sigma(m)-m\), \(B=128\) and \(W(m)=R(m)-2B+1\). Let \(G(m)\) be the maximum successive difference of the subset sums of proper divisors. The [Python enumeration and window check](seven262.py) certifies the following for each radical.

- The subset sums cover \([B,R(r)-B]\), \(G(r)=6\), \(7R(r)>r\), and \(299G(r)\le W(r)\).
- For every \(p\mid r\), \(5R(r/p)>r/p\) and \(p^2G(r/p)\le W(r)\).

The [Run 260 lifting argument](run260.md) raises all original exponents and inserts both remaining primes to every positive exponent. For \(m=p^a c\) with radical \(r\), scale the proper \(r/p\) digits by \(c/(r/p)\). Their total exceeds \(c/5\), so every other proper divisor of \(c\) fits individually without enlarging the maximum gap. The new proper digits for \(mp\) consist of \(p^{a+1}\) times the proper \(c\) digits and the singleton \(m\). The spacing of the former collection is at most \((m/r)p^2 G(r/p)\le W(m)\) and its total exceeds \(m\). The translated windows touch, and then the singleton fits.

For a fresh \(q\le299\), stage \(mq^{j+1}\) adds \(q^{j+1}\) times the proper \(m\) digits and the singleton \(mq^j\). Their first collection has spacing at most \(q^{j+1}G(m)\le W(mq^j)\) and total exceeding \(mq^j\), since \(qR(m)>m\). The inequality \(W(mq^j)\ge q^jW(m)\) follows by scaling the old proper digits. The same interval and spacing bound persist at each step and can be used again for the second fresh prime. At any abundant endpoint \(N\), the excess \(E=\sigma(N)-2N\) satisfies \(R(N)-E=N\), so every \(E\ge B\) is in the covered interval. Complementing its representation gives a sum of distinct proper divisors equal to \(N\). The [window log](seven262-window.log) records all 14 certificates.

## Exact search below 128

The [C++ search](seven262.cpp) starts from each candidate radical and covers all extensions with the specified rank. The initial excess mask contains every target missing from the subset sums of the radical through 127. Divisors available in the radical persist. If \(F\) is the product of the geometric sums of already fixed prime powers and \(n\) is the current minimum, then \(\gcd(F,n)\) must divide every target. Even \(F\) forces even \(E\) and \(4\mid F\) forces \(E\equiv2\bmod4\).

A node has minimum product \(n\), corresponding divisor sum \(s\), and saturated upper index \(U/V\) over its open exponents. With \(k\) fresh primes left and \(g=2V-U>0\), the next prime \(p\) must satisfy
\[
  \left\lceil\frac{s-127}{2n-s}\right\rceil\le p<\frac{2kV}{g}.
\]
The lower bound comes from the excess of \(np\), which cannot decrease under any exponent increase or further insertion once it is nonnegative. The upper bound uses the product inequality \(\prod_i(1-1/p_i)\ge1-k/p\). The search stops if even inserting the smallest possible fresh prime bases at saturation would be insufficient. GMP probable-prime tests may include composite bases.

If the fresh-prime interval is short, or if older exponents are all fixed, the program can insert the next prime immediately. Otherwise it splits an open exponent into its current value and all larger values. If a node is nondeficient, any strict extension has excess greater than 127, since the geometric recurrence adds at least the divisor sum on the other primes. A nondeficient terminal minimum is checked directly. With one open power \(p^a\), fixed part \(m\) and \(S=\sigma(m)\), the program solves
\[
  [Sp-2m(p-1)]p^a=S+E(p-1)
\]
and checks whether the quotient is a power of \(p\) at or above the lower endpoint. With two open powers it uses the Run 261 determinant
\[
  (Cp^a-Sq)(Cq^b-Sp)=(p-1)(q-1)(2Sm+CE),\qquad
  C=Spq-2m(p-1)(q-1),
\]
to reject a positive lower product already above the target range.

All 14 rank-15 radicals completed. The search visited 604 rank-14 nodes and 1,064,365 rank-15 nodes, with 1,769 terminal insertions, 4,558 terminal integer prime trials, 360 determinant visits and 14 one-power inversions. The largest upper endpoint used for the final prime was 299. There were zero missing excesses. This is one implementation of the low-excess search. [Rank-15 log](seven262-15.log)

## Rank 16

There are 447 potential rank-14 radicals. The first and densest radical timed out before completion. Seeds 101–109 completed before the next attempt timed out, and seeds 401–447 all completed. Neither completed slice found any missing excess below 128.

| Completed seeds | Rank-15 nodes | Rank-16 nodes | Terminal insertions | Terminal integer prime trials | Largest final-prime upper endpoint |
|---|---:|---:|---:|---:|---:|
| [101–109](seven262-16-mid.log) | 587,452 | 6,886,706 | 463,336 | 2,715,259 | 1,421,644,801 |
| [401–447](seven262-16-edge.log) | 502 | 2,645,484 | 1,268 | 3,257 | 219 |

The checks ran serially on DrewDesktop Ubuntu WSL with priority 19, using the staged GMP headers. [Partial dense attempt](seven262-16.log)

    nice -n 19 g++ -std=c++20 -O3 -Wall -Wextra -I../hunt260 seven262.cpp -l:libgmp.so.10 -o seven262
    nice -n 19 python3 seven262.py
    nice -n 19 ./seven262 15 0
    nice -n 19 timeout 40 ./seven262 16 30
    nice -n 19 timeout 35 ./seven262 16 400 101
    nice -n 19 ./seven262 16 0 401
