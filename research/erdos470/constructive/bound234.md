# Run 234 — Coupling with bounded small-prime index

Write $I(v)=\sigma(v)/v$, $E(v)=\sigma(v)-2v$, and let $m$ be the
factor of a weird number $N$ on primes below $y=440000$, with full
exponents. The [Run 233 descent](couple233.md), combined with the
[small-support certificate](replay233.md), gives **$I(N)<8$ for odd
weird $N$**. Small even semiperfect divisors then give **$I(N)<12$
for all weird $N$**. These deductions use the existing certificate
and require no additional enumeration.

## A general form of the coupling bound

Suppose $T>0$ and $T e^{-.38}>2.05$. If $I(N)\ge T$, the Run 233
descent must reach at least one of the following two outcomes.

1. $I(m)>T e^{-.38}$.
2. There is an integer $2\le u<y$ such that
   $$T e^{-.38}<\sum_{d\mid m,\,d\le u}\frac1d+\frac1u+10^{-7}.$$

Indeed, retain full prime powers at each cut. Every partial descent
and any proposed final discard to $m$ costs less than $0.38$ in log
index. The grid discards cost less than $0.379$, and failed-digit
cuts with $u\ge y$ cost at most $4/y$. Every retained index therefore
exceeds $2.05$, so every retained divisor is abundant and weird.
This supplies the hypothesis $E(v)>B$ for each qualifying block
$[X,2X)$, since its retained factor $v$ is at least $X^n$ and the
window radius satisfies $B<X^3$. See the [written audit](audit234.md).

If there is a failed digit $v/u$ with $u<y$, its earlier digit mass
$A$ satisfies $A/v<1/u+2B/v$. Every divisor of $v$ greater than $u$
has its complement among those earlier digits. Every divisor of $v$
through $u$ divides $m$. Thus $I(v)$ is bounded by the right-hand side
in outcome 2, since $2B/v<1/X\le10^{-7}$. If the descent never has
such a failed digit, strict decrease forces eventual discard to $m$.

For $u\ge100$, the right-hand side in outcome 2 is at most
$I(m)+.01+10^{-7}$. For $u<100$, on either parity it is less than
$5.32$. Indeed $H_u+1/u$ increases for $u\ge2$, and
$H_{100}+1/100\le25/12+\log(25)+.01<5.313$ by integration.

## Odd bound

The certified saturated product below $y$ is strictly below $5.45$
on the odd support of any weird number, so $I(m)<5.45$. With $T=8$,
both outcomes are impossible since $8e^{-.38}>8/1.463>5.46+10^{-7}$.
The bound $e^{.38}<1.463$ follows from the exponential series, as
in the written audit.

## Even bound

Let $a=v_2(N)$. For $a=1$ the odd part has index less than $8$:
if it is abundant it is weird by scaling, and a perfect divisor
is impossible. Hence $I(N)<(3/2)\cdot8=12$.

For $a\ge2$, every odd prime $p\le 2^{a+1}-1$ is absent. The
divisors of $2^a$ represent every integer through $2^{a+1}-1$.
Use all the digits $p,2p,\ldots,2^{a-1}p$ and represent the
remaining amount $p$ with divisors of $2^a$. This represents $2^ap$
as a sum of distinct proper divisors. The first exclusions include
$6$, $20$ and the perfect number $28$.

The saturated odd-prime product through $y$ is below $11.61$ by the
[Mertens product bound](bound232.md#tail-splitting-for-odd-weird-numbers).
Omitting $p$ saves the factor $1-1/p$. Also, none of the following
numbers divides a weird number, by complementation of the displayed
excess representation.

| Number | Excess represented by distinct proper divisors |
| --- | --- |
| $4\cdot11\cdot13$ | $32=26+4+2$ |
| $4\cdot11\cdot17$ | $16=11+4+1$ |
| $4\cdot13\cdot17\cdot19$ | $1688=1292+323+68+4+1$ |
| $8\cdot17\cdot19$ | $232=152+68+8+4$ |

For $a=2$, the primes $3,5,7$ are absent. If $11$ occurs, then
$13$ and $17$ are absent. If $11$ is absent, at least one of
$13,17,19$ is also absent. The larger of the two savings is
$(12/13)(16/17)$, since it exceeds $(10/11)(18/19)$. Thus the
following rational bounds cover all $a\ge2$.

| $a$ | Upper bound on $I(m)$ |
| --- | --- |
| $2$ | $11.61\,(2/3)(4/5)(6/7)(7/4)(12/13)(16/17)<8.08$ |
| $3$ | $11.61\,(2/3)(4/5)(6/7)(10/11)(12/13)(18/19)(15/8)<7.92$ |
| $\ge4$ | $11.61\,(2/3)(4/5)(6/7)(10/11)(12/13)(16/17)(18/19)\cdot2<7.95$ |

For $a=3$ the omitted prime among $17,19$ saves at least the factor
$18/19$. For $a\ge4$ the initial exclusion alone omits every odd
prime through $31$, and the table uses only those through $19$.
With $T=12$, both coupling outcomes are impossible since
$12e^{-.38}>12/1.463>8.2>8.08+.01+10^{-7}$.

## The targets $4$ and $8$ on a rough subfamily

If every prime divisor of $N$ is at least $286$, then already
$I(m)<5/2$. Indeed the reciprocal-prime estimate of
[Run 230](threshold230.md) gives
$$
 \log I(m)\le \log\frac{\log y}{\log 286}
   +\frac{1}{2\log^2y}+\frac{1}{2\log^2 286}+\frac1{285}<.86.
$$
The prime $286$ is composite, and the final term bounds the Euler
correction $\sum_{p\ge286}1/(p(p-1))$. For the numerical comparison
use $\log y<13$, $\log y>12.99$, and $\log286>5.65$. The original
Run 233 implication now gives $I(N)<4$. For an even $N$ whose odd
prime divisors are all at least $286$, apply this to the odd part
when abundant and multiply by $I(2^a)<2$ to get $I(N)<8$. In
particular this covers $a\ge8$ by the exclusion of primes at most
$2^{a+1}-1$. The global targets $4$ for odd weird numbers and $8$
for all weird numbers remain open in these deductions.
