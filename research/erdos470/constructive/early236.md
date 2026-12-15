# Run 236 — Limits of the earliest-block bound

Write $P,Q$ for the least and greatest prime factors, $a=\log P$,
$T=P^2/100000$, and $X_0=P^2/28$. The following squarefree families
show what primitivity and reciprocal support estimates alone allow in
the range $\log Q\le T$. The examples are primitive abundant numbers.
Their weirdness is not asserted.

## A gap beyond every polynomial in the least prime

Let $P$ tend to infinity through primes and put $Y=\exp(T/3)$.
Start with $P$ and append consecutive primes beginning at $Y$. Stop
at the first abundant product $V$ and denote its last prime by $Q$.
This crossing occurs before $Y^{5/2}<\exp T$. In fact the reciprocal
mass from $Y$ through $Y^{5/2}$ is $\log(5/2)+o(1)>\log 2$, by
[the reciprocal-prime estimate](threshold230.md). Replacing $1/p$ by
$\log(1+1/p)$ costs $O(1/Y)$ here.

Removing $Q$ gives the greatest index among proper divisors of $V$,
since deleting $Q$ divides the index by its smallest prime factor
contribution $1+1/Q$. That index is at most two by the stopping
rule. An odd squarefree integer with two or more prime factors cannot
be perfect, since its divisor sum is divisible by four. The index of
a single prime is below two as well. Thus $V$ is primitive abundant.

Let $s$ be the first appended prime. The only proper divisor sums
below $s$ are $0,1,P,P+1$. Hence every nonempty window of the form
$[B,\sigma(V)-V-B]$ with integer radius has $B\ge s\ge Y$. For
$B\le P+1$ the interval contains the missing integer $P+2$, since
$\sigma(V)-V>V>2P+3$. For $P+2\le B<s$ its own left endpoint is
missing. The same argument applies to any prefix reaching the
[Run 235](run235.md) index threshold. That prefix contains $P$ and
$s$, so its proper divisor mass is at least $1+P+s>2P+3$.

In particular no general polynomial radius follows for a first
near-perfect prefix from the range, index, and primitivity alone.
A bound $E<P^3$ for weird $V$ would need another use of weirdness or
another way to represent the specific excess.

## The earliest qualifying dyad can lie close to the greatest prime

Now take every prime in $[P,X_0)$, take none in $[X_0,Y)$ with
$Y=\exp(T/2)$, and append consecutive primes beginning at $Y$ up to
the first abundant product. This is again primitive by the deletion
argument above. Let $I_0$ be the index before appending and put
$c=\log(28)/2$. The reciprocal-prime estimate gives

$$
\log I_0=\log(\log X_0/a)+O(a^{-2})
        =\log 2-c/a+O(a^{-2}).
$$

For an endpoint $t\ge Y$ the appended log-index is
$\log(\log t/\log Y)+O((\log Y)^{-2})$, uniformly in $t$. The
crossing occurs before $\exp T$, whose tail contributes
$\log 2+o(1)$. At $Q$ the log-index overshoots $\log 2$ by at most
$1/Q$. Consequently

$$
\frac{\log Y}{\log Q}=1-c/a+O(a^{-2}).
$$

The first qualifying dyad $[X,2X)$ on the grid $X=X_0 2^j$ has
$X>Y/2$, since it must contain an appended prime. The first grid point
at or above $Y$ is below $2Y$ (or equals $Y$), and its dyad lies below
$Q$ for large $P$. That full dyad has $\gg X/\log X$ primes by the
same reciprocal-prime estimate, more than the Run 235 qualifying count
$4X^{2/3}+16T/\log X$. Thus the earliest qualifying endpoint satisfies

$$
X=Q^{1-c/a+O(a^{-2})}.
$$

For the first prefix reaching $2-2/a$, denote its greatest prime by
$q_0$. Since $c>1$, this crossing is also in the appended tail.
Using $\log(2-2/a)=\log 2-1/a+O(a^{-2})$ and the overshoot at most
$1/q_0$ gives $\log q_0/\log Q=1-1/a+O(a^{-2})$. Neither earliest
scale admits a fixed-power saving in $Q$ under these hypotheses.

## A small dense dyad suffices for the cubic bound

For comparison, suppose $N$ is weird in the Run 235 range and there
is a dyad $[X,2X)$ with

$$
1100<\log X,\qquad X\le \frac{P^{3/2}}{30a^2},\qquad
h-1\ge \max\left(\left\lceil\frac{X}{(\log X)^2}\right\rceil,
            16\left(3+\frac{\log Q}{\log X}\right)\right),
$$

where $h$ is its support count. Then $E<P^3$. No condition on
exponents is needed.

Reserve one prime $b$ and run the dense-block progression from
[Run 235](excess235.md) on $n_0=\lceil X/(\log X)^2\rceil$ other
primes. It gives $L\le 30X(\log X)^4$, a loss below $.42$ times the
prime mass, and span above $2X$. Append the other nonreserved primes
and add the disjoint copy scaled by $b$. The new span is above
$4X^2$ and $.16$ times the digit mass. Its radius is bounded by

$$
B\le90X^2(\log X)^4
\le \frac{90(3/2)^4}{30^2}P^3<P^3.
$$

The $h-1$ nonreserved primes provide the exchanges of
[Run 232](bound232.md) when $z\ge4X^2$ and $N/z\ge X$. Indeed their
count is at least $3.99X^{2/3}$ and at least
$16(3+\log Q/\log X)$. The exchanges give earlier digit mass above
$10z$. When $N/z<X$, use the complements $N/s$ for support primes
$s\ge X_0$. Here $X<X_0$ and their mass exceeds $8N/P$ by the
global abundant support bound. The same bound gives
$\log N>.09P^2$, so $2B<N/P$. Thus the remaining digits fit and the
window reaches $E$ if $E\ge B$, contradicting weirdness by
complementation. The example with no primes in $(P,Y)$ explains why
the support estimate alone cannot provide such a small dyad.
