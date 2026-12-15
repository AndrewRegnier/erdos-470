# Run 231 — Lower least-prime thresholds

Let $P,Q$ denote the least and greatest prime factors of $N$,
and let $E=\sigma(N)-2N$. All logarithms are natural and all
terminating decimals in the estimates are exact. The two conclusions
of [Run 230](run230.md) hold with the least-prime threshold reduced
to $P \ge \exp(110)$:

* If $N$ is weird and $Q \le \exp(P)$, then $N$ is primitive
  and $E<Q^{4/5}$.
* If $N$ is weird and $E \le \exp(P)$, then $E<Q^{4/5}$.

The proof uses the reciprocal-prime estimate cited in
[threshold230.md](threshold230.md) and gives all the numerical
margins for the smaller threshold.

## Prime mass and choice of dyad

Suppose $E \ge Q^{.8}$ and write $a=\log P \ge 110$. The Euler
product gives support reciprocal mass greater than
$\log 2-1/(P-1)$. Discard the primes below $P^{1.04}$,
above $E^{.84}$, and in $[E^{.435},2E^{.52}]$.
With $e=\log E \ge .8a$, the three losses have upper bounds

$$
\begin{aligned}
 &\log(1.04)+a^{-2}+1/P < .0394,\\
 &\log(1/.672)+(1+.672^{-2})/(2a^2)<.3977,\\
 &\log \bigl(.52/.435+\log 2/(.435e)\bigr)
       +(.435e)^{-2}+E^{-.435}<.1943.
\end{aligned}
$$

For the second line, $E^{.84} \ge Q^{.672}$, and the loss is
zero if the cut lies beyond $Q$. The extra reciprocal terms
in the first and third lines allow for the lower endpoint.

Use the dyads $[X,2X)$ with $X=P^{1.04}2^j$, $j \ge 0$.
A dyad qualifies when its retained prime count is at least
$\max(X^{.94},40P/\log X)$. The total reciprocal mass of
the nonqualifying dyads is bounded above by

$$
 \frac{\exp(-.06 \cdot 1.04a)}{1-2^{-.06}}
      +\frac{80 \exp(-.04a)}{1.04a}<.0343.
$$

The two terms sum the bounds for $X^{.94}/X$ and
$40P/(X \log X)$ respectively. All the bounds above decrease
in $a$ or $e$ and can be evaluated at $a=110,e=88$.
The qualifying dyads carry reciprocal mass greater than .027.
Choose the first such dyad, so that support primes $q \ge X$
have reciprocal sum greater than .027. The dyad has either
$X \le E^{.435}$ or $E^{.52}<X \le E^{.84}$. Indeed, a
retained prime at or below $E^{.435}$ gives the first case,
and otherwise a retained prime above $2E^{.52}$ gives the
second case. Reserve one retained prime $b$. The remaining
set $S$ has size $n \ge .99X^{.94}$ and
$n \ge 40P/\log X-1$.

## A window with loss at most $150X^{1.12}$

Write $R=\lceil 4X^{.06}\rceil$, and let $M=\lceil 2X\rceil-1$
be the integral upper bound for primes in the dyad. Throughout,
$\log X \ge 114.4$ and $R \le 4.01X^{.06}$.
Label the primes by $p-\lceil X\rceil$ for binning, so the
labels are integers in $[0,X)$ and preserve differences.

First obtain $R$ disjoint pairs of equal difference $d$
for some $1 \le d \le R$. If each difference failed to provide
$R$ pairs, delete the vertices of a maximal disjoint collection
for each difference. At most $2R^2$ vertices disappear.
Two surviving labels then share a bin of length $R$, since
$X/R+1+2R^2<n$. Their difference contradicts maximality.
Choosing one prime from each pair gives a progression of $R$
increments of step $d$. In the following trades, a pair of
difference $dh$ extends a progression of $w$ increments
to one of $w+h$ increments whenever $h \le w+1$. This follows
by taking the union of the two translates indexed by the pair.

For $g=1,2,4,\ldots$ while $dRg<X$, make $R$ trades of
differences $dh$ with $g \le h \le Rg$. At the start of a
phase the progression has at least $Rg$ increments, and at
the end it has at least $2Rg$. The bin key of a label $y$
consists of its residue modulo $d$, the quotient
$\lfloor y/d\rfloor$ modulo $g$, and the bin of length $Rg$
of that quotient. Two labels sharing a key yield a suitable
pair. The number of keys is at most $X/R+dg<2X/R$, which is
less than $3n/4$. The number of phases is at most
$1+\log X/\log 2$, and at their end the span is at least $X$.

Until the span reaches $4dX$, trade the extremes in a largest
residue class modulo $d$ among the remaining primes. With
at least $3n/4$ primes remaining, each trade gains at least
$3n/4-d \ge n/2$ in span, and gains less than $X$.
Each trade fits and at most $\lceil 8dX/n\rceil$ suffice.
Reserve $d$ more unused primes in one residue class, possible
because $3n/4>d^2$. The total number of primes committed,
including this final pool, is bounded by

$$
\begin{aligned}
 2R(2+\log X/\log 2)+2\lceil 8dX/n\rceil+d
 &\le (12 \log X+21)X^{.06}+65X^{.12}+2\\
 &<70X^{.12}<n/4 .
\end{aligned}
$$

Here $(12 \log X+21)X^{-.06}$ is decreasing at
$\log X \ge 114.4$ and is less than 2 there. The budget applies
at every step, which validates each supply bound.

The pool's residue is a unit modulo $d$ because its members
are primes above $d$. Taking zero through $d-1$ of its
members gives all residues, with each representative sum at
most $dM$. If the progression is $\{c+di:0 \le i \le w\}$,
the pool therefore fills the integer interval
$[c+dM,c+dw]$. Its span is at least $2dX$, so each unused
prime can be appended by overlapping translates. The lower
loss is at most $2X$ times the committed count, using the
pair mass to bound $c$ and the pool count to bound $dM$.
The upper loss is also at most the committed mass. Thus with
$U=\sum_{p\in S}p$, the subset sums of $S$ cover
$[L,U-L]$ for the integer $L=\lceil 140X^{1.12}\rceil$.
In particular $L \le 150X^{1.12}$ and $U-2L>.9X^{1.94}$.

## Coverage of the excess

If $E^{.52}<X \le E^{.84}$, then
$L \le 150E^{.9408}<E$ and
$U-L>.9E^{1.0088}>E$, using $\log E \ge 88$.
The prime window already represents $E$.

Suppose $X \le E^{.435}$. Include the disjoint set $bS$
along with $S$. These are all proper divisors because the
support contains at least $n+1>2$ primes. The translates of the
prime window by $bm$ for integers $m$ in the window
overlap since its span exceeds $b$. The resulting window
has lower endpoint $B=(1+b)L$ and upper endpoint
$(1+b)U-B$. In particular

$$
 B \le 450X^{2.12} \le 450E^{.9222}<E,
 \qquad
 (1+b)(U-2L)>.9X^{2.94}>\max(4X^2,2B).
$$

### When $E \le \exp(P)$

Append, in increasing degree through
$J=\max(2,\lceil \log(2E)/\log X\rceil)$, all products of
distinct primes of $S$ of degree at least two.
They are distinct proper divisors disjoint from the starting
digits. Indeed, $J \le 2+P/\log X \le n/8$. For this last
inequality one may use $n/16\ge\max(10,2P/\log X)\ge3+P/\log X$,
which follows from the two bounds on $n$. For example, $n/16 \ge 10$ handles
$P/\log X \le 5$, and
$n/16 \ge 2.5P/\log X-1/16$ handles larger values.

The starting span pays every degree-two digit. After adding
degree $i$, the increase in span is at least
$\binom{n}{i} X^i \ge (2X)^i(n/(2i))^i>(2X)^{i+1}$.
Here $t\mapsto (n/(2t))^t$ increases for $2 \le t \le n/8$
and $(n/4)^2>2X$. Hence all digits fit in turn and the final
window contains $E$.

### When $Q \le \exp(P)$ and $E \le .01N$

Process the unused proper divisors $z$ in increasing order.
An appended digit fits if it does not exceed the current span
plus one. The span is always greater than half the sum of the
digits already included, since it starts above $2B$ and the
endpoint loss stays $B$. In particular the starting span
pays every $z<4X^2$.

For $z \ge 4X^2$, put $u=N/z$. If $u<X$, the earlier
proper divisors $N/q$ for support primes $q \ge X$ have
total greater than $.027N>E+B$, so the window has already
reached $E$. Otherwise at least $r \ge n/2$ primes of $S$
are absent from $z$ or at least that many are present.
In the former case multiply factors of $z$ until obtaining
a factor $t$ with $4X^2 \le t<4X^2Q$. Replace $t$ by
each product of $i=\lfloor \log t/\log(2X)\rfloor$ distinct
absent primes. In the latter case multiply factors of $u$
to obtain $X \le t<XQ$. Replace each product of
$i=\lfloor \log t/\log X\rfloor+1$ distinct present primes of
$z$ by $t$. Each collection consists of distinct divisors
of $N$ less than $z$. In both cases

$$
 2 \le i \le 3+P/\log X \le r/8.
$$

Each resulting divisor is at least $z/(2^{i+1}X)$.
The earlier digits therefore have total at least
$z(r/(2i))^i/(2X)\ge z(r/4)^2/(2X)>2z$,
so the current span pays $z$. The initial digits and the
earlier processed digits are counted once. If the process
exhausts the proper divisors, the same sum of the $N/q$
ensures the window has reached $E$.

In each coverage case a representation of $E$ by distinct
proper divisors gives a representation of $N$ by taking its
complement among all proper divisors, whose sum is $N+E$.
This contradicts weirdness.

## Relative excess and primitivity

Suppose $Q \le \exp(P)$ and $N$ is weird. A perfect divisor
would give a representation of $N$ after scaling, as would
any semiperfect divisor. A minimal abundant divisor $D$ of
$N$ is therefore weird and each $D/r$ with $r\mid D$
prime is deficient. Its abundancy index satisfies
$\sigma(D)/D<2(1+1/P)$, since adding one prime factor
multiplies the index by at most $1+1/r$. Its relative excess
is below .01, and the preceding argument applies with its
own extreme primes.

If $D<N$, take a prime $r\mid N/D$ and write $D=r^v C$
with $r\nmid C$, allowing $v=0$. The abundant divisor
$V=rD$ is weird and has index less than
$2(1+1/P)^2<2.01$. On the other hand,
$E(V)=rE(D)+\sigma(C)\ge C$. The Euler product gives
$\omega(D)>(P-1)\log 2$, since each prime term
$-\log(1-1/p)$ is at most $1/(P-1)$. Even after removing
the full $r$-power we have
$\log C \ge (\omega(D)-1)\log P>P \ge \log Q$.
Applying the small-relative-excess estimate to $V$ now
contradicts $E(V)>Q$. Thus $N=D$ is primitive and the
claimed estimate follows.

## The separate cube-block threshold

For abundant $N$, use the original grid $X=1000P\cdot 2^j$ and set
$R=\lceil(2X)^{1/3}\rceil$ and retain support primes up to
$Q^{4/5}$. The original count $100R^2+16P$ holds from
$P \ge 3 \cdot 10^8$. The count $40R^2+16P$ holds from
$P \ge 4 \cdot 10^7$ and suffices to start a cube window with
the same reserve of $\lceil 16 \log Q\rceil$ if $Q \le \exp(P)$.

For either count, put $X_0=1000P$ and $c=100$ or $40$
respectively. The retained reciprocal mass has lower bound

$$
 \log 2-\frac{1}{P-1}-\log(1+\log(1000)/\log P)
       -\log(5/4)-\frac{1+41/32}{\log^2 P}-\frac1P .
$$

This is the calculation in [threshold230.md](threshold230.md)
with the logarithms evaluated at the new thresholds.
Throughout $R^2<1.6X^{2/3}$, so if every block failed
$cR^2+16P$, their total mass would be at most

$$
 \frac{1.6c X_0^{-1/3}}{1-2^{-1/3}}+\frac{32}{1000}.
$$

The lower mass bound increases with $P$ and the failed
mass bound decreases. At $3 \cdot 10^8,c=100$ the retained
mass exceeds .161 and the failed mass is below .148.
At $4 \cdot 10^7,c=40$ the corresponding bounds are .129
and .123.

In the smaller count result, at least $40R^2$ primes
remain after the reserve, using $\lceil 16 \log Q\rceil \le 16P$.
We have $R<X$, $2X \le R^3<2.01X$, and $R>4000$.
The cube loss $(8R^2+R)R^3$ is less than $17R^2X$.
The interval thus has span greater than $6R^2X>2X$, which
pays the translates from one reserved prime via its scaled
copy, as in [threshold230.md](threshold230.md).
