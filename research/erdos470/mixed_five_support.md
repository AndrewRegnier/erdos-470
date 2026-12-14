# Excess three with 5 in a two-prime divisor sum

Suppose an odd weird number has excess three and its divisor sum is
$5^A r^B$ for a prime $r\ne5$ and $A,B>0$. Then
$10^{442}<r<\exp(10^{24})$, at least 176 distinct prime lengths occur
among the local sums that are powers of $r$, and every one of the $A$
occurrences of 5 comes from a different exact fourth power.
There is no upper cutoff on either input multiplicity in the proof.

Indeed $3\nmid n$ since 3 would represent the excess, and $5\nmid n$
since $5\mid 2n+3$. The odd divisor sum makes $n$ a square.
For each base $p$ whose local sum contains 5, its odd length $m$
gives $p^m=1\pmod5$, hence $p=1\pmod5$ and $5\mid m$.
The primitive-divisor theorem supplies a distinct prime at every order
$d>1$ dividing $m$. None of these primes is 5 since $p=1\pmod5$.
Only $r$ is available, so $m=5$, $r=1\pmod5$, and
$G_5(p)=5r^b$ with $b>0$: expanding around $p=1\pmod5$ gives
$G_5(p)=5\pmod{25}$. Every remaining local sum is a pure $r$-power.
In particular $r\ge11$ and $p\ge11$ at the mixed bases.
[Length and order argument](mixed_lengths.md)

List these mixed bases in increasing order. Their costs $b$ strictly
increase. Since $p^4<G_5(p)<(11/10)p^4$, successive bases $p<p'$
satisfy $(p'/p)^4>10r/11\ge10>(7/4)^4$. Consequently their total
reciprocal mass is at most $(1/11)/(1-4/7)=7/33$ and their product of
saturated indices is at most $33/26$. This replaces a bound on how
many exceptional coordinates occur.

Let $t$ be the number of distinct lengths at pure bases. The lengths
are distinct odd primes dividing $r-1$ when counted once each.
After retaining the smallest base at each length the pure tail has
reciprocal mass at most $t/(r-1)$ by the common-length spacing theorem.
For $r\le10000$ there are at most four lengths since
$2\cdot3\cdot5\cdot7\cdot11\cdot13>10000$.
At $r\ge101$ the product of the retained indices is at most the product
of $p/(p-1)$ at $7,11,13,17$; multiplying by $(33/26)/(1-4/100)$
still gives less than two. At $21\le r<101$ there are at most two
lengths, and the first two ratios times $(33/26)/(1-2/20)$ suffice.
The remaining prime $r=11$ permits only one length, and
$(7/6)(33/26)/(1-1/10)<2$. This proves $r>10000$.
[Pure-base spacing](RepunitLengthSpacing.lean)

For $r>10000$, the pure tail has mass at most $4/10000$ by the
product of the distinct length primes. In the common-repunit pair
certificate, retain the Mersenne baseline, dropping its factor $4/3$
at 3 since $3\nmid n$. The combined mixed-base and pure-tail allowance
is absorbed in that saving:
$(3/4)(33/26)/(1-4/10000)<1$. Any Mersenne leader is charged its
usual upgrade above the baseline. The 175-slot exclusion and the
four-logarithm bound therefore apply with their original constants.
[Pair certificate](cost_stratified.md) · [Upper bound](length_leaders.md)

All bases have odd multiplicative order modulo $r$ since $r$ divides
every local sum. Therefore $-3/2=n\pmod r$ has odd order too.
The multiplicity bounds and the pure-base index estimate [exclude this entire sector](mixed_five_exclusion.md).
