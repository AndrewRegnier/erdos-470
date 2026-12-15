# Run 235 — Audit and replay of the bound below eight

The bounds in [Run 234](eight234.md) pass review. With $I(v)=\sigma(v)/v$,
every odd weird number has $I(v)<7.2$ and every weird number has
$I(v)<8$. The proof uses the quoted Rosser–Schoenfeld reciprocal-prime
estimate and two finite support certificates. The even certificate has
an independent [implementation](replay235.py) and [serial WSL log](replay235.log).
The odd certificate is documented in [Run 233](replay233.md).

## Prime block and digit payments

Set $X\ge 2\cdot10^6$, $w=X^{1/3}$, $n=\lceil3.99w^2\rceil$, and $R=X/n$.
The slack $.01w^2>2$ pays for the ceiling and the reserved prime $b$.
Thus $w/4\le R\le w/3.99$, $R>31$, and $n/R^2\ge3.99^3>63$.
At the first grid point $4\log X<4(14.50866)<.47(125.992)$.
Since $(\log X)/X^{1/3}$ decreases there and thereafter,
$\log X<.47R$.

The sum of all adjacent gaps is less than $X$, so fewer than $n/2$
exceed $2R$. At most $R$ even gap values remain, and a repeated gap
$d$ has at least $(n/2-1)/R$ occurrences. The occurrence edges lie in a
path. Taking alternate edges in their sorted order gives at least
$(n/2-1)/(2R)>15R$ disjoint pairs. A seed of $\lceil8R\rceil$ pairs
has span at least $8Rd$.

For $W<X$, at least $n/2$ unused primes populate at most $2Xd/W$
bin-and-residue cells. Some cell has $r\ge W/(4Rd)\ge2$
primes. Its extreme difference is divisible by $d$ and lies between
$(r-1)d\ge W/(8R)$ and $W$. The translates of the progression overlap
along its lattice. This gives the first stage trade count
$1+(8R+1)\log X$ using $\log(1+t)\ge t/(1+t)$.
At $W\ge X$, a largest residue class has spread at least
$n/2-d\ge .49n$ and less than $X$. The second stage takes at most
$1+(2d+4)R/.49$ trades. Including the seed, the count is below
$11.924R^2+16.634R+3<13R^2$. A first drop below $n/2$ unused
primes would therefore spend fewer than $26R^2<n/2$ primes, a
contradiction. There are enough unused primes for the residue pool
of size $d-1$.

The progression starts at the sum $a$ of smaller endpoints and has
span $W$. The traded primes have mass $2a+W$. Each residue prime is
a unit modulo $d$, so adjoining its translate strictly enlarges any
nonempty proper set of residues. This gives all residues after $d-1$
primes. With their mass $H<2dX$, the interval $[a+2dX,a+W]$ follows
by choosing the residue of the target minus $a$ and subtracting its
sum. The span is at least $4X$, allowing all unused primes to be
appended. The resulting endpoint losses are $a+2dX$ and $a+H$.
Each is below $(26R^2+4R)X<.42U$, where $U\ge nX$ is the total
unreserved prime mass. The larger loss $L$ gives a symmetric interval.

The scaled copy supplies translates by $b$ times each integer in
that interval. They overlap because $U-2L>.16U>b$. Primality makes
the two sets of digits disjoint, and the retained divisor has at
least $n+1$ distinct prime factors so all digits are proper. Their
combined span exceeds $.16(1+b)U>4X^2$, and their combined
loss is $B=(1+b)L<2.52X^3/R<X^3$.

When processing an unused proper digit $z$ in increasing order,
put $u=v/z$ and let $A$ be the mass already used. The interval
$[B,A-B]$ persists if $z\le A-2B+1$, and its relative span remains
greater than $.16$. For $z<4X^2$ the initial span suffices. For
$z\ge4X^2$ and $u\ge X$, the following exchanges apply since
every prime factor of $v$ is below $2X$.

- If at least $n/2$ selected primes are absent from $z$, take a fixed
  factor $t\mid z$ first crossing $4X^2$, so $4X^2\le t<8X^3$.
  Substituting each pair product $D$ of absent primes gives
  $(z/t)D$ in $[z/(8X),z)$, since $D\mid u$ and $X^2\le D<4X^2$.
- Otherwise at least $n/2$ selected primes divide $z$. Take a fixed
  factor $t\mid u$ first crossing $X$, so $X\le t<2X^2$.
  Replace each pair of present primes if $t<X^2$ and each triple
  otherwise. Then $(z/D)t\mid v$ and lies in $[z/(8X),z)$.
  The inequalities follow from $X^k\le D<(2X)^k$ for $k=2,3$.

All the exchanges in the applicable case are injective for fixed $t$.
The number exceeds $80X$, since
$\binom{\lfloor n/2\rfloor}{2}>n^2/9>80X$ from
$n\ge3.99X^{2/3}$ and $X^{1/3}>125$. The triple count is at least
the pair count for these set sizes. The smaller proper divisors
are all accounted for in $A$, giving $A>10z$, so the payment fits.

The retained index bounds below imply $E(v)=\sigma(v)-2v>B$,
since $v\ge X^n$. At exhaustion $A=v+E(v)$ gives
$E(v)\in[B,A-B]$, whose complementary digits represent $v$.
A first failure is therefore necessary and has $1<u<X$ and
$A<z+2B$. All $n$ distinct divisors $v/s$ from selected primes
$s\ge X$ precede $z$, so $A/v\ge n/(2X)$. Since $n\ge6$ and
$2B/v<2X^{3-n}<\min(10^{-6},1/X,n/(6X))$, we get
$u<3X/n<\sqrt X$.

## Descent budget and terminal cases

Choose the highest qualifying dyad and discard primes at and above its
upper endpoint. Each affected dyad has current count below its
qualifying threshold, so its reciprocal mass is bounded by
$4X^{-1/3}$. Once charged this way, it is empty and cannot be charged
again. A failed-digit cut may partially remove a dyad before this
charge. Its remaining primes still satisfy the count bound whenever
that dyad is discarded as nonqualifying. The terminal discard
charges the remaining nonqualifying dyads and $[y,2\cdot10^6)$,
where $y=440000$. The sum of Euler corrections is at most
$\sum_{k\ge y}1/(k(k-1))=1/(y-1)$.

For the numerical budget in Run 234, the given log enclosures give
$\log X_0/\log y<1.116522$ with $X_0=2\cdot10^6$.
The exponential series through degree three gives
$e^{.11023}>1.116522$. The two reciprocal-prime errors are below
$.002962$ and $.002376$. The endpoint and Euler correction together
are below $.000005$. The grid term is below
$4/(125.992\cdot.206299)<.1539$. Thus the grid and terminal
discards cost less than $.269473$.

If $u\ge y$, retain all full prime powers with primes at most $u$.
The fixed small part $m$ is preserved. Every removed divisor exceeds
$u$, so each of its complementary proper divisors precedes $z$.
The index loss is at most $A/v<1/u+2B/v<2/u$, also bounding the
log-index loss because the new index is at least one. Since every
prime remaining is at most $u$, a later qualifying block starts
at $X'\le u$ and its failed digit gives $u'<\sqrt u$.
For every finite prefix, summing backwards gives
$2\sum_{j\ge0}y^{-2^j}\le2/(y-1)<4/y$. This argument also applies
just before testing each proposed terminal discard. The total partial
cost is less than $.270$.

For a supposed counterexample at $T=7.2$ on odd numbers or $T=8$
on even numbers, the current index exceeds $T e^{-.270}$.
The exponential series gives $e^{.270}<1.31$, so the resulting
strict lower bounds are $5.49$ and $6.10$. In particular the
current divisor is abundant and inherits weirdness by scaling.
A terminal discard to $m$ is impossible by the support bounds.
For a first failure at $u<y$, every divisor through $u$ divides $m$.
Every divisor above $u$ has its complement counted in $A$, giving

$$
I(v)\le\sum_{d\mid m,\ d\le u}\frac1d+\frac A v
<\sum_{d\mid m,\ d\le u}\frac1d+\frac1u+10^{-6}.
$$

For $u\ge100$ this is below $5.460001$ on odd numbers or
$6.060001$ on even numbers. For $u<100$, monotonicity of
$H_u+1/u$ bounds the sum through $u$ plus $1/u$ by
$H_{100}+.01\le 25/12+\log25+.01$. Including the error gives
less than $5.32$. Otherwise the cut removes the selected block
because $u<X$, strictly decreasing the positive integer divisor.
The descent must terminate.

## Even support replay

For $a=v_2(N)$ and an odd prime $p\le2^{a+1}-1$, the digits
$p,2p,\ldots,2^{a-1}p$ together with the binary expansion of $p$
in powers through $2^a$ represent $2^ap$. All these digits are
distinct and proper. Scaling excludes every multiple of $2^ap$.
For the remaining support, the replay enumerates increasing prefixes
and tracks the exact saturation upper bound
$I(2^a)\prod p/(p-1)$ over the prefix. Multiplying by the entire
suffix, rounded upward after each step in units of $2^{-64}$, bounds
every continuation from the current prime and from any later sibling.
Only a strict bound below $605/100$ closes those siblings. For
$a\ge6$, the eligible suffix only shrinks and $I(2^a)<2$,
so the printed suffix bound closes all such powers.

At a prefix the test divisor is $M=2^a\prod p$ with one copy of
each odd prime. Its divisor sum is exact. The new replay tests
$E(M)$ directly by subset sums, since the complement of such a subset
among the proper divisors represents $M$. For excess at most 200,000,
nonnegative sums can be truncated at the target throughout. For a
larger excess, an exact bitset of a sorted prefix with mass at most
200,000 yields a central interval by reflection about half its mass.
The script extends that interval by each fitting digit until it covers
the target or declines the exclusion. Every accepted exclusion has a
representation. The replay computes intervals afresh for each candidate.
A node or divisor cap,
or a prefix reaching the threshold without a representation,
aborts the run.

The original [implementation](even234.py) also uses sound exclusions.
Its reverse suffix minima encode exactly the condition that each
remaining proper digit can extend the interval at its current mass.
For child prime $p$, the shifts from $0$, the scaled window and the
scaled proper mass $pR$ are at most $pL$ apart since $L\ge1$.
The inequality $pL\le R-2L+1$ gives the combined window
$[L,(p+1)R-L]$. Since $pR\ge M$ and $R-2L+1\ge1$, the optional
digit $M$ fits, producing the child proper window.

The independent run visited 14,975 nodes and represented 8,334
test divisors in 1.534 CPU seconds, with a 160 MiB address-space
cap and a 15-second hard CPU cap. Run from this directory with

```sh
ssh drewdesktop 'wsl.exe -d Ubuntu -- nice -n 17 python3 -' < replay235.py
```
