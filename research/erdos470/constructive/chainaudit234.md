# Run 234 — Independent audit of the Run 233 chain theorem

The chain and the squarefree consequences hold for integer weights
$2\le h<P$ under $P\ge440000$ and $\log Q\le P^2/100000$.
The squarefree gap is between successive prime divisors of $N$.
The written proof permits equality at the cutoff for an omitted copy
with higher exponent when adding it gives $N$. This agrees with the
strict cutoff for inclusion. The audit uses the previously audited
Run 232 bounds and checks their application, including the extra
support deletion. [Run 233](run233.md), [Run 232 audit](audit233.md)

## Proper-divisor gaps and the deletion theorem

Write the proper divisors of $v>1$ as $d_1<\cdots<d_k$ and put
$S_i=\sum_{j\le i}d_j$, with $S_0=0$. The largest spacing is
$G^*(v)=\max_i(d_i-S_{i-1})$. Every positive difference $d_i-S_{i-1}$
is a spacing because a subset sum either uses only earlier digits or
is at least $d_i$. For the upper bound let $g$ be the maximum. Thicken
each subset sum by the real interval $[0,g]$. Starting with $[0,g]$,
the union after each digit is $[0,S_i+g]$ because the new translate
starts at $d_i\le S_{i-1}+g$. This proves the upper bound.

Primitivity gives strict deficiency for every proper divisor of $N$.
Thus minimality of $W$ for the fixed $h$ gives the `Minimal` hypothesis
on every proper divisor of $W$, including the vacuous case $v=1$.
An offending digit gives the required step and strict violation. For
each exact $t^b$ in $W$, write $W=Ct^b$. The cofactor $C$ is odd and
coprime to $t$, and every nonunit divisor of $C$ is at least $P>h$.
The deletion theorem yields $tD(W)<2C$, equivalently
$t^{b+1}D(W)<2W$. Taking $Y=\max_{t^b\parallel W}t^{b+1}$ gives
$I(W)>2(1-1/Y)$ and $Y\ge P^2$.
[Minimal predicate](Weighted220.lean#L79), [Deletion theorem](Full221.lean#L366)

## Support deletion and the cost threshold

Write $a=\log P$ and use $X_0=P^2/28$ and the Run 232 mass $M$.
The count above or at $X_0$ exceeds $X_0M$. Removing the full powers
of any two distinct primes leaves a cofactor $C_2$ with

$$
\log C_2>(X_0M-2)\log X_0
>\frac{1.58\cdot1.74}{28}P^2-4\log P>.09P^2.
$$

Here $aM>1.58$, $1.74a<\log X_0<2a$, and
$1.58\cdot1.74/28-.09>.008$. The loss $4\log P$ is less than
$.008P^2$ since $\log P<P$ and $P\ge440000$. The same argument
works with one deletion. The absolute bound $E<Q^3$ follows from
the Run 232 base case because its unrestricted bound gives
$I(N)-2<4/P$. Indeed $\exp(P^2/500000)>P^2/500000>P/4$.
For an exact $p^b$ in $N$ with cofactor $C$, we have
$E<Q^3<C$ by the one-deletion bound and $3\log Q\le3P^2/100000$.
The identity $pD(N/p)=\sigma(C)-E>0$ proves primitivity since
every proper divisor divides one such $N/p$. [Support and base case](bound232.md)

The index multiplier on adding copy $(q,j)$ is $1+1/c(q,j)$,
since the new geometric term is $q^{-j}$ and the old factor is
$\sum_{i=0}^{j-1}q^{-i}$. Every included copy of a prime $t$ costs
at most $(t^{b+1}-t)/(t-1)<t^{b+1}-1\le Y-1$ for $t^b\parallel W$.
Fix the first omitted copy of any $q$, with cost $c$. If $Wq$ is
proper, $I(Wq)<2$ and $I(W)>2(1-1/Y)$ imply $c>Y-1$.

If $Wq=N$, assume $c\le Y-2$. Then

$$
E/N>2\big((1-1/Y)(1+1/c)-1\big)
=\frac{2(Y-c-1)}{Yc}\ge\frac2{Yc}.
$$

Choose $t$ with $Y=t^{b+1}$ and $t^b\parallel W$. If $q=t$, the
first omitted cost includes $t^{b+1}=Y$, a contradiction. If
$q\ne t$, then $t^b$ and $q^j$ are the full powers in $N$, so
$N=C_2t^bq^j$. As $c<2q^j$, the displayed estimate gives
$E>2N/(Yc)>C_2/t\ge C_2/Q>Q^3$. The last inequality follows from
$\log C_2>.09P^2>4\log Q$. This proves $c\ge Y-1$ even for the
boundary $Wq=N$. All later omitted copies of $q$ cost more.

The sets of copies specified by strict scalar cutoffs are nested,
including when different primes have equal costs. They specify the
exponents of $W$, so all the corresponding $W$ are nested by
divisibility. Two different ones for the same weight would violate
the larger one's minimality.

## Largest prime and squarefree scope

Suppose the largest prime of $W$ is at most $P^2/2$. Bound its
index by the saturated factors for all primes in $[P,P^2/2]$.
Passing to reciprocal prime sums costs at most $1/(P-1)$ by
$-\log(1-1/p)-1/p\le1/[p(p-1)]$ and telescoping over integers.
The endpoint $P$ contributes $1/P$. The two prime-sum errors
total at most $1/a^2$ and the main term is
$\log(2-\log(2)/a)\le\log 2-\log(2)/(2a)$.
[Reciprocal-prime estimate](threshold230.md)

For a direct check of the margin, $a>12$ since $e<11/4$ and
$(11/4)^{12}<60^3<440000$. The exponential series gives
$a/P<6/a^2<1/24$. Using $P>2$ gives $a/(P-1)<1/12$ and
$2a/P^2<1/24$. Consequently

$$
1/a+a/P+a/(P-1)+2a/P^2<1/4<\log(2)/2.
$$

Thus $\log I(W)<\log 2-2/P^2$. The deletion bound implies
$\log I(W)>\log 2+\log(1-1/P^2)>\log 2-2/P^2$ because
$-\log(1-x)\le x/(1-x)<2x$ for $0<x<1/2$. Hence the largest
prime $T$ of $W$ exceeds $P^2/2$.

For squarefree $N$, $c(q,1)=q$ and $Y=T^2$. Since $W$ is deficient
and $N$ abundant, the initial segment $W$ has a next prime divisor
$q$ in $N$. The cutoff gives $q\ge T^2-1$. The first integer here
is even and exceeds two, and $T^2$ is composite. Thus $q>T^2$,
so $Q>P^4/4$. Conversely, if any proper divisor violates the bound
at an admissible integer weight, the finite divisor lattice contains
a divisibility-minimal violating divisor for that same weight. This
produces a successive pair $T,q$ of prime divisors of $N$ with
$T>P^2/2$ and $q>T^2$. For arbitrary exponents the first omitted
copy satisfies $q^j>(Y-1)(1-1/q)$ by the strict upper bound
$c(q,j)<q^j/(1-1/q)$, which implies the stated weak inequality.
