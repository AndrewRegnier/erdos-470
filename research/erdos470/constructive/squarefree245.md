# Run 245 — A superquadratic relative excess bound for squarefree inputs

Fix the least prime $P$ of a weird number $N$, and use natural logs.
Write $I(v)=\sigma(v)/v$, $R(v)=\sigma(v)-v$, $D(v)=2v-\sigma(v)$
and $E=-D(N)$. A window of integer radius $B\ge1$ on $v$ means
that distinct proper divisor sums cover $[B,R(v)-B]$.

## Counterexample to keeping the radius fixed

If $w$ is weird and $q>\sigma(w)+1$ is prime, then $wq$ is
weird. In a representation of $wq$ the unscaled digits, from $w$,
would have to contribute a multiple of $q$ and have total at most
$\sigma(w)<q$. They therefore contribute zero, and the remaining
digits would represent $w$ using proper divisors of $w$. Moreover
$q-1$ is missing between $\sigma(w)$ and the first scaled digit.
Any nonempty proper window on $w$ has radius at most $R(w)/2$,
and that radius would put $q-1$ inside the proposed window on $wq$.
For an actual example take $w=70$, whose excess 4 is missing, and
$q=149$. The same argument applies to any hypothetical odd
squarefree weird $w$ and such a prime $q$.

## Result

There is an absolute $c>0$ such that every odd squarefree weird $N$
of sufficiently large least prime $P$ satisfies

    0 < E/N < exp(−c P^(161/80) log P).

The estimate uses the excess of the original number. In particular
every prime $p\mid N$ with $p\le\exp(cP^{161/80}\log P)$ is
essential to abundance. Every abundant divisor of $N$ is divisible
by all these primes. Thus a nonprimitive input requires a prime above
this threshold, without any rank hypothesis.

The proof obtains a divisor $w\mid N$ with a window of radius $B$
and $\log w\gg P^{161/80}\log P$. If $w<N$, then every prime
dividing $N/w$ exceeds $w/(2B)$. In either case,

    log I(N/w) ≪ B (log w)^4 / w,
    0 < |D(w)| ≪ B (log w)^4,
    E/N ≪ B (log w)^4 / w,

where $B\le(\log w)^6$ for $\log w\le P^3$, and
$B\le w^{1/\log P}$ otherwise. The construction and these three
inequalities apply to full prime-power subproducts of an arbitrary
weird $N$, with the initial size bound $\log w\ge P^2/2$. The
superquadratic size bound uses squarefreeness.

## Existence and maximality of the covered divisor

Apply the shifted descent of [Run 237](run237.md) with cutoff $Y=P$,
base 1 and starting number $N$. Although that note takes $Y$
at least $\exp(P^2/100000)$, the discard and cut estimates
only require $Y$ sufficiently large and base primes below $Y$.
We use $L<X^3$ and the block count in place of the stated
numerical size conclusion there. Every nontrivial complementary
divisor is at least $P$, so the small-complement obstruction cannot
occur. The loss in log index is less than $21P^{-1/3}$, so descent
cannot discard down to 1. This version of the shifted argument uses
the dense-block estimates, discards and cuts. A stopping block on
$[X,2X)$ has at least $4X^{2/3}$ support primes and yields an integer radius
$L<X^3\le(\log v)^5$ on the retained divisor $v$, since
$\log v\ge4X^{2/3}\log X$.

The retained index has $\log I(v)>\log2-21P^{-1/3}$, which implies
$\log v\ge P^2/2$ for large $P$. Indeed even saturated Euler factors
for all primes from $P$ through $3P^2/4$ give log index at most
$\log2+\log(3/4)/(2\log P)+o(1/\log P)$, by Mertens with the
classical prime number theorem error. For a fixed number of distinct
primes, the smallest primes maximize the saturated index and minimize
the log product. Hence there are more distinct primes than in this
interval, whose log product is $(3/4+o(1))P^2$. Replacing $3/4$ by
any fixed constant below 1 similarly gives $\log v\ge(1-o(1))P^2$.

Among full prime-power subproducts with $\log I(w)\ge\log 2-21P^{-1/3}$
and with $\log w\ge P^2/2$, maximize the number of distinct primes
subject to the two radius bounds in the result. The descent supplies
a candidate, since $(\log v)^5\le v^{1/\log P}$ uniformly for
$\log v\ge P^2/2$ and large $P$. Fix a witnessing radius $B$.
The radius bound is monotone in $w$ across the change at $P^3$.
At any fresh prime $q\le w/(2B)$, the insertion condition
$(q+2)B\le R(w)+1$ holds, since $R(w)\ge .99w$ for large $P$,
and $B=o(w)$ uniformly. [Run 236](run236.md) extends the same radius
through the full $q$-power. Therefore all unused primes exceed
$w/(2B)$.

## Omitted primes below $w^3$

Suppose an interval $[X,2X)$, with $w/(2B)<X<w^3$, contains
$h\ge(1+BX/w)(\log w)^3$ unused primes. Select these primes and let
$W$ be the product of their full powers. For each selected prime the
proper $w$-window at that scale gives independent coefficients in
$[B,R(w)-B]$. Let $H=R(w)-2B\asymp w$. Translating by $B$
times the sum of the selected primes leaves $H$ copies of each prime
as a multiset of coefficient choices. Each choice is realized with
distinct divisors. The copies encode the choice of a coefficient.

The initial-window argument of [Run 226](dense226.md), with no reserved
prime, applies. Its density ratio $wh^2/X$ is at least
$(\log w)^6 (w/X)(1+BX/w)^2\gg(\log w)^6$, because $B\ge1$.
This dominates the $O(\log^3(2wh))$ cost since $h\le2X\le2w^3$.
Each integer greater than one divides at most one of the selected
primes, so at least $H(h-1)$ entries avoid it. This dominates the
almost-divisor threshold $O(\log(2H)X/h)$ by the same density
estimate. Thus the selected proper layers have a symmetric interval
with radius

    L ≪ B h X + X² log(2w)/h,

and width $\asymp whX$. In particular $L=o(whX)$ uniformly
and $L\le w^8$ for large $P$, enlarging to an integer if needed.
The proper layer at scale 1 fits this interval, using the gap at
most $B$ of all proper $w$-sums, including the endpoints.

Insert the remaining proper $w$-layers at the composite scales
$z\mid W$ in increasing order, including $z=W$. All selected
primes are less than the square of the least selected prime. Also

    w ∑_(p|W) 1/p ≥ wh/(2X) ≥ 2B.

[Block225.pay](Block225.lean) gives $w\sum_{d\mid W,\,d<z}d\ge2Bz$.
Before each composite layer, all proper layers at smaller scales are
present. Their total is $R(w)\sum_{d\mid W,\,d<z}d$. As $2L$ is
uniformly negligible compared with the initial proper-layer mass, the
current width is at least $(w/2)\sum_{d\mid W,\,d<z}d\ge Bz$.
This pays the largest spacing of the new layer, so translating the
interval by its coefficient sums preserves $L$. After inserting the
$W$-layer, the width exceeds $wW/2$. Every remaining top digit
$wd$ with $d<W$ is at most $wW/\min_{p\mid W}p$, so all these
digits fit, and the omitted top is $wW$. This argument permits
prime-power scales because the exchange in Block225 applies to every
composite divisor of $W$.

The enlarged divisor satisfies $\log(wW)\ge h\log X\gg(\log w)^4$,
since $\log X\ge\log w-\log(2B)$. Consequently $\log(wW)>P^3$
and $L\le(wW)^{1/\log P}$. Its index has increased. This contradicts
the choice of $w$. Starting dyads at the least omitted prime and
truncating at $w^3$, there are $O(\log w)$ such dyads. Each has
reciprocal mass at most

    (1/X+B/w)(log w)^3 ≪ B (log w)^3/w.

Therefore these primes contribute $O(B(\log w)^4/w)$ to log index.

## Omitted primes at or above $w^3$

Use only the remote part $T$ of $N/w$, and apply the shifted
descent of [Run 237](run237.md) to $wT$, with base $w$ and
$Y=w^3$. If $\log I(T)>21/w+2B/w$, the cost of all discards and
cuts is less than $21/w$. Thus the descent retains a nonempty tail
$r\mid T$, and any remaining obstruction has complement $u<Y$.
At such an obstruction every proper digit outside $r$ times the
proper $w$-divisors has been processed, because its complementary
divisor contains a prime of $r$. Their mass is
$K=\sigma(w)(\sigma(r)-r)>2Br$, as $\log I(r)>2B/w$.
If $J$ is the mass of the processed scaled digits, the rest of those
scaled digits have subset-sum gaps at most $rB+J$. This follows by
rounding down to the nearest sum of the whole scaled set and then
removing the deleted digits. The current span $K+J-2L$ pays this
gap, since the retained dense block has $r>2L$, $B\ge1$, and
$L<X^3$. Pooling the remaining digits gives a proper window on
$wr$. If there is no obstruction, the stopping window gives the
same conclusion without pooling.

In both cases $L<X^3\le(\log(wr))^5$ by the retained block count.
Hence $wr$ is eligible under either radius bound and has more
distinct primes than $w$. This contradicts maximality, so the log
index of the remote part is at most $21/w+2B/w$.

## Squarefree conclusion

No divisor of $N$ is perfect, and every abundant divisor is weird
by scaling. If $w$ is abundant, its excess is below $B$ by
complementation in the proper window, since $w>B$. If $w$ is
deficient, abundance of $N$ implies
$D(w)<2w\log I(N/w)$. These facts and multiplicativity prove the
three bounds in the result. If $\log w>P^3$, they already give
$E/N\le\exp(-(1-o(1))\log w)$ and $\log w\gg P^{161/80}\log P$.

Otherwise $0<|D(w)|\ll(\log w)^{10}\ll P^{30}$. For squarefree
$w$, this gives $\log\gcd(w,\sigma(w))=O(\log P)$. Apply the
shifted-prime edge estimate of [Run 221](audit221.md) with the original
$P$, since every prime of $w$ is at least $P$. A receiver present
with its source divides the gcd, and such receivers have reciprocal
mass $o(1)$ by the bound just proved. The certified surplus over
$\log((161/80)/2)$ forces positive absolute reciprocal mass on
support primes above $P^{161/80}$, since $\log I(w)\ge\log2-o(1)$.
There are therefore $\gg P^{161/80}$ such primes and
$\log w\gg P^{161/80}\log P$. Now the relative bound with the
polylogarithmic radius gives the stated estimate for $E/N$.

Finally for squarefree $N=pC$, $pD(C)=\sigma(C)-E$. If
$p\le\exp(cP^{161/80}\log P)$, then $E<N/p=C\le\sigma(C)$
by the strict relative bound. Thus $N/p$ is deficient. Any divisor
of $N$ omitting $p$ divides $N/p$, proving the essential-prime
claim. No computations or builds were run for this proof.
