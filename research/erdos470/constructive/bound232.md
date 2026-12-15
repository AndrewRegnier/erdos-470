# Run 232 — A smaller least-prime cutoff and a uniform abundancy bound

Write $I(v)=\sigma(v)/v$, $E(v)=\sigma(v)-2v$, and use natural
logarithms. For a weird number $N$ with least prime factor
$P\ge440000$,

$$
0<I(N)-2<\exp(-P^2/500000).
$$

The cutoff in [Run 231](run231.md) was $10^{10}$. Splitting off the
full powers of primes below the new cutoff gives $I(N)<23.22$
for every odd weird $N$. Four small semiperfect divisors sharpen
the bound to $I(N)<19.91$.

## Support mass and the smaller dyad count

Fix $P\ge440000$, $a=\log P$, $X_0=P^2/28$, $T=P^2/100000$,
and $\delta=e^{-T/5}$. For any abundant $v$ whose prime factors
are all at least $P$, its reciprocal support mass on $[X_0,\infty)$
exceeds
$$
 M=-\log(1-\log(28)/(2a))-a^{-2}-P^{-1}-(P-1)^{-1}.
$$
Indeed, its total support mass exceeds $\log 2-1/(P-1)$ by the
Euler product. The primes in $[P,X_0)$ cost at most
$\log(\log X_0/a)+a^{-2}+1/P$ by the reciprocal-prime estimate in
[threshold230.md](threshold230.md).

Call a dyad $[X,2X)$, $X=X_0 2^j$, qualifying if it contains at least
$$
 51.2 X^{2/3}+16 T/\log X
$$
support primes. The nonqualifying dyads carry total mass at most
$$
 F=\frac{51.2 X_0^{-1/3}}{1-2^{-1/3}}
          +\frac{32 T}{X_0\log X_0}.
$$
For $440000\le P\le500000$, the three bounds
$$
 -a\log(1-\log(28)/(2a))>1.7817,qquad
 a^{-1}+a/P+a/(P-1)<.0771,qquad
 aF<1.6980
$$
give $a(M-F)>.006$. For $P\ge500000$ the corresponding
bounds are $\log(28)/2>1.6661$, $.0763$, and $1.5750$,
so the same conclusion holds. The first expression decreases
to $\log(28)/2$ by its power series. The second expression
decreases in $P$. For the bound on $aF$, the first summand
is proportional to $a e^{-2a/3}$ and the second is proportional
to $a/(2a-\log 28)$, both decreasing in this range. These checks
also give $aM>1.58$. Since $\log X_0>1.74a$ and
$\#\{s\mid v:s\text{ prime},\ s\ge X_0\}>X_0 M$, we have
$\log v>.09P^2$.

There is therefore a first qualifying dyad. The support primes
at and above its left endpoint carry mass greater than
$.006/a>8/P$, since all earlier dyads were nonqualifying.

## Window and payments

The following calculation works for any $X\ge X_0$ with
$h\ge51.2X^{2/3}$ support primes in $[X,2X)$.
Reserve one prime $b$ and let $S$ contain the other $n=h-1$
primes. Put $R=\lceil(2X)^{1/3}\rceil\le1.261X^{1/3}$.
Because $X^{1/3}>1900$, we have $R<X$,
$n>51.19X^{2/3}>20R^2$, and
$$
 L=(8R^2+R)R^3<25.51X^{5/3}.
$$
If $U=\sum_{s\in S}s$, then $U-2L>.003U>2X$.
[Window229.cube](Window229.lean) gives the interval
$[L,U-L]$ of subset sums of $S$.
Adding the disjoint copy $bS$ gives the interval with endpoints
$B=(1+b)L$ and $(1+b)U-B$, since the translates by $b$ times
consecutive integers overlap. All digits are proper divisors
of $v$. Its span exceeds $4X^2$ and $.003$ times its digit
sum, and
$$
 B<80X^{8/3}<X^3.
$$

Process the unused proper divisors in increasing order. Appending
a digit at most the current span plus one preserves integer
coverage with the same endpoint loss $B$. If the current digit
sum is $A$, the span is $A-2B>.003A$, a bound preserved by
each successful payment. Fix a digit $z\ge4X^2$ with $u=v/z\ge X$.
If $3+\log q/\log X\le n/16$ for the greatest prime $q$ of
$v$, the exchanges of [Run 230](run230.md) give earlier digit
mass at least
$$
 z\frac{(n/8)^2}{2X}>1000z.
$$
In detail, at least $n/2$ primes of $S$ are absent from $z$
or at least $n/2$ are present. In the first case, take a factor
$t\mid z$ with $4X^2\le t<4X^2q$ by multiplying prime
factors to the first crossing. Replace $t$ by each product of
$i=\lfloor\log t/\log(2X)\rfloor$ distinct absent primes.
In the second case take $t\mid u$ with $X\le t<Xq$, and replace
each product of $i=\lfloor\log t/\log X\rfloor+1$ distinct present
primes by $t$. In either case $2\le i\le r/8$, where $r\ge n/2$
is the number of available primes. The images are distinct
proper divisors smaller than $z$ and at least $z/(2^{i+1}X)$.
Their mass is at least
$z(r/(2i))^i/(2X)\ge z(r/4)^2/(2X)$, since
$i\mapsto(r/(2i))^i$ increases on this range. Earlier
digits and starting digits are counted once. The span
therefore pays $z$. The initial span handles digits below
$4X^2$.

If $v$ is weird, $I(v)-2\le4/P$, and $\log q\le T$, use the first
qualifying dyad. Its count gives $3+\log q/\log X\le n/16$.
If $E(v)\ge B$, the payments just proved either exhaust the
proper divisors or reach a digit with $u<X$. In the latter
case the earlier digits $v/s$ for support primes $s\ge X$
have sum greater than $8v/P\ge E(v)+B$, so the interval
already includes $E(v)$. At exhaustion the interval includes
$E(v)$ because $v>B$. The complement of a subset representing
$E(v)$ represents $v$ among its proper divisors. Thus this
base case gives
$$
 E(v)<B<X^3\le q^3.
$$

## Descent

Abundant divisors of a weird number are weird by scaling,
and a weird number has no perfect divisor. Suppose the
relative excess bound fails. Choose a divisor $v$ minimal
under divisibility with $I(v)\ge2+\delta$. Deleting a single
prime factor decreases $I$ by at most a factor $1+1/P$,
so $I(v)<(1+1/P)(2+\delta)<2+4/P$. Descend through full prime
power prefixes while $\log q>T$. The loss bounds below
hold for every finite prefix of the descent, keeping the current
relative excess above $\delta/2$.

Set $H=\max(e^T,(\log q)^6)$. If no dyad starting at
$H,2H,4H,\ldots$ has $h\ge51.2X^{2/3}$ support primes,
retain only primes below $H$. The discarded reciprocal mass
is at most $51.2H^{-1/3}/(1-2^{-1/3})$, and the loss of
index is at most $10^5 H^{-1/3}$. This follows from
$I(v)<3$ and $1-\prod_s(1-1/s)\le\sum_s1/s$.

Otherwise use a dyad with that count. Since
$\log q\le X^{1/6}$, the exchange inequality holds.
The product bound $v\ge X^h$ and $X\ge e^T$ imply
$E(v)\ge\delta v/2>B$. Weirdness then forces a failed payment
at $z=v/u$ with $1<u<X$. At that point the earlier digit sum
$A$, including the initial window digits, satisfies
$$
 A<z+2B,qquad A<E(v)+B,qquad A\ge vh/(2X).
$$
The last inequality uses $v/s$ for the $h$ block primes.
As $2B/v<h/(6X)$, these bounds give
$u<3X/h<\sqrt q$. Retain the full prefix $v'$ on primes
at most $u$. For $u>e^{T/4}$ the loss is at most
$$
 I(v)-I(v')\le\sum_{d\mid v,\ d>u}1/d\le A/v<3/u.
$$
The sum covers all divisors discarded from $v$, and their
complements are among the earlier digits. The final bound uses
$2B/v<1/u$, which follows from $v\ge X^h$ and $u<X$.

For $u\le e^{T/4}$, put $J=\sum_{d\mid v',\ d\le u}1/d$.
If $v'$ is deficient then $J\le2-1/v'$.
If it is abundant then it is weird, $I(v')-2\le4/P$, and its
greatest prime is at most $u$. By the base case $E(v')<u^3$.
Since $\log v'>.09P^2$, we have $v'>(u^3+1)u^2$.
Multiplying prime factors of $v'$ to the first product
strictly above $u$ yields a divisor in $(u,u^2]$ omitted
from $J$. Hence again
$$
 J\le2+E(v')/v'-1/u^2<2-1/v'.
$$
Divisors at most $u$ of $v$ are exactly those counted by $J$.
Their complementary digits are excluded from the sum of all
proper divisors below $z$, giving
$A\ge v(I(v)-J)\ge E(v)+v/v'\ge E(v)+X^h>E(v)+B$.
This contradicts the failed-payment bound, so this branch
cannot occur.

In a nonterminal move the new greatest prime $q'$ is at
most $\sqrt q$. In the no-block branch with $H=e^T$
the move terminates the descent, and otherwise
$H=(\log q)^6<\sqrt q$. A nonterminal loss is at most
$10^5(q')^{-1/3}$ in either branch. The nonterminal
losses thus sum to at most $2\cdot10^5 e^{-T/3}$ by
successive squaring from $q'>e^T$. The one terminal
loss is bounded by $10^5e^{-T/3}+3e^{-T/4}$. These
bounds apply to partial descents as well, including a
candidate next prefix with no remaining primes, which
would have index $1$ and violate the loss bound. Since
$T\ge1936000$, the total is less than $\delta/2$.
The greatest prime decreases strictly, so the base case
eventually applies. It gives
$I(v)-2<\exp(3T-.09P^2)<\delta/2$, a contradiction.

## Tail splitting for odd weird numbers

Let $y=440000$ and write $N=N_{<y}N_{\ge y}$ by assigning
each full prime power to its respective factor. The rough
factor is $1$, deficient, or abundant and weird. In every
case $I(N_{\ge y})<2+\exp(-y^2/500000)$.
Since $N$ is odd, the saturated product for the small
factor is at most half the product over all primes up to $y$.
Multiplicativity and the explicit Mertens product upper
bound of Rosser and Schoenfeld, *Approximate formulas for
some functions of prime numbers* (1962), Theorem 7, give
$$
\begin{aligned}
 I(N)&<\left(1+\tfrac12\exp(-y^2/500000)\right)
                 \prod_{p\le y}(1-1/p)^{-1}\\
 &< \left(1+\tfrac12\exp(-y^2/500000)\right)
    e^\gamma\log y\left(1+\frac{1}{2\log^2 y}\right)
 <23.22.
\end{aligned}
$$
For the last comparison use $e^\gamma<1.781073$,
$12.9945<\log y<12.9946$, and
$\exp(-y^2/500000)<10^{-6}$.

## Small semiperfect divisor exclusions

The following excess representations certify that none of the four
integers can divide a weird number.

| Integer | Prime factorization | Excess as a sum of proper divisors |
| --- | --- | --- |
| 945 | $3^3\cdot5\cdot7$ | $30=3+27$ |
| 3465 | $3^2\cdot5\cdot7\cdot11$ | $558=63+495$ |
| 15015 | $3\cdot5\cdot7\cdot11\cdot13$ | $2226=1+3+77+2145$ |
| 23205 | $3\cdot5\cdot7\cdot13\cdot17$ | $1974=1+13+595+1365$ |

Relative to the saturated odd prime product up to $y$, an omitted
prime $p$ saves a factor $1-1/p$, and an exponent bounded by $k$
saves a factor $1-p^{-k-1}$. If any of $3,5,7$ is absent from $N$,
the factor is at most $6/7$. If all three are present and $11$
also divides $N$, then $3465$ forces the exponent of $3$ to be
at most one and $15015$ forces $13$ to be absent. The combined
factor is at most $(8/9)(12/13)<6/7$. If all three are present
and $11$ is absent, then $945$ bounds the exponent of $3$ by two,
and $23205$ forces at least one of $13,17$ to be absent. The
combined factor is at most $(26/27)(10/11)(16/17)<6/7$.
In every case the tail bound now gives
$I(N)<23.22\cdot 6/7<19.91$.
