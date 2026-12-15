# Run 263 independent check of least prime 7 through rank 15

I reviewed [seven262.md](seven262.md) and its Python and C++ sources.
Recompiling [seven262.cpp](seven262.cpp) and running with arguments
`15 0` reproduced [the original log](seven262-15.log) byte for byte
in [this replay](audit263-replay.log), including 14 seeds, 604 rank-14
nodes and 1,064,365 rank-15 nodes.

The strict largest-prime bound follows from clearing denominators with
\(2v-u>0\). In the original prefix lift, scaling the proper divisors of
\(r/p\) supplies total above \(c/5\), greater than every remaining
proper divisor of \(c\). After inserting a new prime, the subset sums
still contain the full central interval with the same margins. Their
maximum gap cannot increase since the extra translated copies start at
spacings within the length of that interval. This justifies reusing
the gap estimate for the next fresh prime.

The original terminal product identity follows by expanding and using
\(Spq-C=2m(p-1)(q-1)\). The guard tests both factors positive and
\(C>0\) follows from the surviving upper index. Fixing an exponent
multiplies the frozen divisor sum by the corresponding geometric sum.
The gcd test and parity tests then apply to every extension. There is
no need to trust a primality heuristic or these special terminal rules
in the following separate check.

## Independent search

[Python source](audit263.py) and [output](audit263.log). Trial division
gives the prime list up to the proven cutoff 299. For each choice of
next prime, the smallest remaining primes maximize the saturated index.
The recursion enumerates complete supports before any exponent decisions.

Write \(r\) for the product of all 15 primes of one support,
\(R(n)=\sigma(n)-n\), and \(W(n)=R(n)-255\). The bitset of sums of
the first proper divisors in increasing order certifies coverage from
128 through their total minus 128 once the total reaches 512. Each
remaining divisor is at most the current total minus 255, so the interval
and its translate touch or overlap. This proves the full radical window.

For each \(p\mid r\) the proper divisors of \(r/p\) have total
above \((r/p)/7\). Each successive digit minus the preceding total is
at most \(W(r)/p^2\), bounding all successive subset sum gaps by that
quantity by induction on the digits. For any current \(n=p^a c\)
with this radical and \(p\nmid c\), scale these digits by
\(c/(r/p)\). Every other proper divisor of \(c\) is at most \(c/7\),
so adding those digits preserves the scaled gap bound. Thus the new
digits \(p^{a+1}d\) for proper \(d\mid c\) have subset sum gaps
at most \((n/r) W(r)\le W(n)\), by scaling proper divisors of \(r\).
Their total exceeds \(n\). Translating the central interval by their
subset sums and then by the additional digit \(n\) preserves coverage.
Induction handles arbitrary exponents. Since \(R(n)-E=n\), every
\(E\ge128\) at abundance is representable, and complementation gives
a representation of \(n\).

For small excess, the recursion splits the prime with smallest next
power into two cases, fixing its current exponent or raising its
minimum by one. The upper index uses exact factors for fixed exponents
and \(p/(p-1)\) otherwise. A node with upper index at most two has
no abundant extension. The gcd of the minimum number and the divisor
sum of the fixed part divides every descendant excess, so a gcd of
128 or larger excludes the target range. At a nondeficient minimum
the code checks the excess directly and stops. Raising any exponent
gives \(E(np)=pE(n)+\sigma(c)\) with \(c\) the part coprime to
\(p\), containing 14 other primes. Thus strict extensions have excess
above 127. No exponent limit, parity filter or target mask is used.

All 331 full supports from 14 prefixes passed the window test. The
8,985,293 search visits included 1,586,663 index stops, 1,419,937 gcd
stops and 1,486,212 nondeficient minima. None had excess from 1
through 127. This corroborates the computer-assisted exclusion for
least prime 7 through rank 15. Rank 16 and other least primes lie
outside this audit. No Lean verification was performed.

Commands on DrewDesktop Ubuntu WSL, with the original C++ source copied
to `replay.cpp` in `~/audit263`, were

    nice -n 19 g++ -O2 -I../hunt260 replay.cpp -l:libgmp.so.10 -o replay
    nice -n 19 ./replay 15 0
    nice -n 19 python3 -u audit263.py
