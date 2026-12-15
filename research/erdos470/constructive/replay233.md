# Run 233 — Independent replay of the small-prime support bound

The finite claim is that the product of $p/(p-1)$ over the odd primes
$p<440000$ dividing a weird number is strictly below $5.45$.
[The replay](replay233.py) uses exhaustive increasing support prefixes,
proper-divisor subset sums, and a prefix-specific arithmetic bound.
The cutoff and threshold match [Run 232](run232.md). Its analytic
bound on the complementary factor supplies the separate deduction
$I(N)<10.901$ for odd weird $N$.

The [serial WSL run](replay233.log) completed in 2.728 CPU seconds,
visiting 52,900 nodes with 4 representations and 32,095 subtree stops.
The script caps address space at 160 MiB and has a 13-second hard
CPU limit. From this directory, reproduce the run with

```sh
ssh drewdesktop 'wsl.exe -d Ubuntu -- nice -n 17 python3 -' < replay233.py
```

A WSL negative control with arguments `150 440000` rejected the
certificate at the unexcluded support $(3)$, whose saturated product
equals the supplied threshold.

## Arithmetic certificate

For a prefix with radical $m$, put $s=\sigma(m)$, $R=s-m$ and
$d=\prod_{p\mid m}(p-1)$. The saturated product is $m/d$.
For each suffix of the independently sieved prime list, bound both
$\prod p/(p-1)$ and $\prod p^2/(p^2-1)$ by rounding the products
up after every multiplication, in units of $2^{-80}$. The saturated
product suffix suffices to stop enumeration of later siblings.

The subset-sum bitset tests small initial segments of the sorted
proper divisors. If $A$ is their sum, the greatest missing sum through
$\lfloor A/2\rfloor$ plus one gives a loss $L$, with a minimum value
of one. Reflection in $A$ gives coverage of $[L,A-L]$. A direct forward
check verifies that every remaining digit fits the current interval.
The bitset mass cap of 250,000 can decline to certify a window. A window
covering $m$ makes $m$ semiperfect or perfect, which excludes every
multiple.

If the next prime is $q$, take sums from the old proper divisors and
from their disjoint scaled copy. The latter supplies shifts from the
scaled interval together with $0$ and $qR$, with gaps at most $qL$.
When $qL\le R-2L+1$, the translates of the unscaled window cover
$[L,(q+1)R-L]$. If also $qR\ge m$, adding the optional digit $m$
extends this to the new window of the same loss. The condition on the
last prime times proper mass persists after an extension, since the
new proper mass is $(q+1)R+m$.

At a window node with $m\ge L$ and last prime times $R$ at least $m$,
consider a continuation up to its first nonfitting prime or its end.
The retained radical has index less than $2+L/m$ unless its window
already certifies exclusion. The ratio of saturated product to index
for the current prefix is exactly $m^2/(sd)$. The remaining factors in
that ratio are bounded by the second suffix product from the current
position. Proper mass only increases, so any first nonfitting prime
exceeds $\lfloor(R+1)/L\rfloor-2$. The first suffix product from the
first eligible prime above that value bounds all further factors.
This yields the subtree test using integer arithmetic throughout.

## Limits of the structural seed filter

For the same split with a rough-factor bound close to $2$, the small
factor would need bounds of about $1.5$ for an odd target of $3$ and
$2$ for an unrestricted target of $4$. Semiperfect-divisor exclusions
on the small factor alone cannot yield these bounds.

- The support $\{3,5\}$ has saturated product $15/8$, and already
  $I(15)=8/5$. Every number on this support is deficient, since even
  the saturated product is below $2$, so no exponent pattern contains
  a perfect or semiperfect divisor.
- The actual even weird number $70$ has index $72/35>2$. Its excess
  is $4$, while its proper divisors below or equal to $4$ are $1,2$.
  A perfect or semiperfect divisor would make $70$ semiperfect by
  scaling. This obstruction uses the exact small-factor index and
  persists when the filter tracks exponents.

The examples concern the small-factor certificate. A bound coupling
the small factor to the rough factor would require a further argument.
