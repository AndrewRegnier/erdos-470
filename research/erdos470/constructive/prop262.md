# Fixed-radius propagation from the rank-nine seeds

Let $B=58$ and $b=2B-1=115$. Let $m$ be a deficient covered
divisor, with $S=\sigma(m)$, $R=S-m$, and $D=m-R$. Assume its
proper sums cover $[B,R-B]$ with maximum spacing at most 4,
and $R-b\ge 8m/11$. These are the covered-prefix invariants
from [Run 261](run261.md). We take $m>10b$ and least prime 5,
as holds for its seven-prime seeds.

A fresh prime $q$ with $4q\le S-b$ carries both the window
and the spacing bound through all powers of $q$ provided
$q\ge D+b$ or $4q\le R-b$. The two cases together cover
every $q$ with $4q\le S-b$ once $R-b\ge4m/5$. If $4q>S-b$
and a second fresh prime $r>q$ satisfies

$$3q\le S-b,\qquad 4r\le S+R-b,$$

then adjoining **both** full powers carries both bounds as well.
The tests use the actual $S$ and $R$ and require no rank cap.

## Sharpness of single-group propagation

If $q>m/5$ and every other fresh prime exceeds $5q$, then
$q>5$ and all available digits below $5q$ have total $S+q$.
Indeed these are the divisors of $m$ and the digit $q$. Thus
if $4q>S+4$, no fixed-spacing-4 propagation can ever recover:
$S+q$ and $5q$ delimit a permanent gap of size $4q-S$.
In the covered-seed setting $5q$ is proper. When $q\ge D+b$,
this exact gap leaves only a width of $b+4$ in the single-group
threshold for $4q$. The lower-radius obstruction also has a
direct digit explanation. If $q>5$ and later fresh primes
exceed $\min(m,5q)$, the digits below $\min(m,5q)$ have total
at most $R+q$. This gives a gap of size at least
$\min(D-q,4q-R)$ whenever both terms are positive and
$\min(m,5q)$ is proper.
Much larger jumps can also leave the permanent gap between
$S$ and $q$ described in Run 261. Neither gap locates the actual
excess of the endpoint.

## Inserting one group

Adjoining a disjoint collection whose attainable sums have
spacing at most $U-b$ preserves the radius and spacing of
an existing proper window on total $U$, by translation.
Removing the digit 1 from the proper $m$ digits leaves spacing
at most 5 by the sorted-digit formula in [Run 260](run260.md).

At step $j\ge 1$ put $M=mq^{j-1}$. If $q\ge D+b$, insert
$q^j$ and then $M$ into the proper window on $M$. The first
fits since $R(M)\ge q^{j-1}R$ and $q\le R-b$, the latter from
$4q\le S-b$ and $R-b\ge 8m/11$. The second fits since
$q^j\ge q^{j-1}D+b$. The available span plus one is now
$\sigma(M)+q^j-b\ge5q^j$, paying for the remaining scaled
proper layer. If $4q\le R-b$, use the original Run 261 order
and insert the entire scaled proper layer before $M$.

## Inserting two groups

Here $4q>S-b$. Our size and index assumptions give
$q>D+b$ and $q>5$, and $3q\le S-b$ implies $q\le R-b$.
Insert $q$, then $m$, then $r$. The first two inequalities just
proved and $r\le(S+R-b)/4$ pay for these digits. Now the
remaining proper $q$-layer has spacing at most $5q$ and fits
since $4q\le S+r-b$. The remaining proper $r$-layer has
spacing at most $5r$ and fits since $4r\le S+qR-b$. Insert
$mq$ and leave $mr$ pending. This top insertion fits since
$rR>qD+b$.

Let $t=q^ar^c$ and treat its composite divisors $d$ in increasing
order. All earlier proper layers are complete, with only the
largest earlier layer $e$ still missing its top digit. There
are two distinct earlier divisors at least $d/r$, using $d/q$
and $d/r$ for a mixed divisor. For $d=q^i$ use $q^{i-1}$ and
$rq^{i-2}$. For $d=r^i$ use $r^{i-1}$ and $qr^{i-1}$. The
inequality $r<q^2$ follows from $q>(S-b)/4$ and the upper bound
on $r$. At least one of the two layers has its top, so the
current mass is at least $(S+R)d/r$. Since $4r\le S+R-b$,
this pays for the scaled layer of spacing at most $4d$.
Then insert $me$, since $(d+e)R-me\ge R-D>b$. Leave $md$
pending. At $d=t$ the sole omitted digit is $mt$, giving the
claimed window and spacing. The invariant $R-b\ge8m/11$
persists under multiplication because $R(mt)\ge tR(m)$.

The direct obstruction in the first section persists even
after adding arbitrarily much saturated index in remote primes.
These tests give no universal bound on the excess or rank.
