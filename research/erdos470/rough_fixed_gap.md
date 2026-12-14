# An exponentially small relative excess for every rough weird number

There are absolute constants $b,c>0$ such that if $n$ is weird and every prime dividing $n$ exceeds $B\ge b$, then
\[
 0<\frac{\sigma(n)-2n}{n}\le B^{-cB}.
\]
This applies also when $n$ has weird proper divisors. More generally, fix any positive nonpseudoperfect $w$. Write $S=\sigma(w)$ and let $g$ be the least positive undershoot of $w$ by a proper-divisor subset sum. If all primes of $h$ exceed $B>P^+(w)$ and $wh$ is nonpseudoperfect, then for all sufficiently large $B$
\[
 I(wh)\le F(w)+B^{-c_wB},\qquad F(w)=(S+g)/w .
\]
Here $c_w>0$ depends only on the base. Below $F(w)$, nonpseudoperfectness follows from the total available weight in the lower layers. Setting $w=1$ gives $g=S=1$ and $F(1)=2$. This is an ordinary proof using the classical upper bound on primes in a dyadic interval; the finite undershoot step is kernel checked. [Finite theorem](BandDecrement.lean)

**A split far above the roughness cutoff.** It suffices to use dyadic $B$, losing an absolute factor in the final exponent for general cutoffs. Let $Q$ be the largest power of two at most $B^{\eta B}$ for a fixed sufficiently small $\eta>0$ to be chosen in terms of $w$. Factor $h=ku$, taking into $k$ the full powers at primes below $Q$. Write $\gamma(a)$ for the normalized closest undershoot (zero if equality is possible) and $F(a)=I(a)+\gamma(a)$. Since no divisor of $wh$ is pseudoperfect, band summation starting at $wk$ gives
\[
 I(wh)\le (F(wk)+O(Q^{-2}))\exp(O(Q^{-1/16})).
\]
This uniform version uses the original $P^{15/16}$ band threshold. The bounds on the added errors are absolute; all primes of $wk$ are below the dyadic cutoff $Q$. It remains to control $F(wk)$. [Band summation](spectrum.md)

If $S(\sigma(k)-k)<gk$, scaling the closest representation at $w$ and using all lower divisors realizes an undershoot of exactly $gk-S(\sigma(k)-k)$. Restricting a sum below the target to its top layer proves minimality. Thus $F(wk)=F(w)$ throughout this case. Otherwise $I(k)\ge1+g/S$. Equality already gives a representation, but the weak bound is convenient.

**Finding a band with enough mass and width.** Put $a=\log(1+g/S)>0$. Since $\log I(k)\le2\sum_{p\mid k}1/p$, the latter sum is at least $a/2$. Let $P=2^iB$. For some $i\ge0$, this band contains
\[
 d>c_0 P/(i+1)^2
\]
distinct primes of $k$, for example with $c_0=a/4$, since $\sum_{i\ge0}(i+1)^{-2}<2$. In particular $d\ge c_1 B$ for a positive constant $c_1$ independent of $B,Q$, using the positive infimum of $2^i/(i+1)^2$. Also $d>P^{15/16}$ for sufficiently large $B$, uniformly in $i$, since $i+1\le1+\log_2 P$. Let $M$ contain the full powers of those primes, $v=k/M$ and $T=\sigma(M)-M$. The band supplies an interval of radius $R\le P^6$ in its proper-divisor sums, with maximum consecutive gap $G\le4P^2$, and $T/M\ge d/(2P)$. Its size satisfies $M\ge B^{c_1 B}$. Choose $\eta<c_1/20$, so that $M$ dominates $Q^{12}$, for example. The width $T-2R+1$ exceeds $QG$, allowing the interval to lift across all powers of every prime of $v$. Thus the subset sums using a proper $M$ component attain $[R,T\sigma(v)-R]$. [Band construction and lift](rough_pair_digits.md)

**Recovering every omitted proper-divisor layer.** Chebyshev's bound $\pi(2P)=O(P/\log P)$ implies $\sum_{p\mid M}1/p=o(1)$ uniformly for $P\ge B$. Hence $\sum_{p\mid v}1/p\ge a/4$ for sufficiently large $B$. By the [reciprocal divisor estimate](reciprocal_mesh.md), there is $\kappa>0$ depending only on $a$ such that for every proper divisor $s$ of $v$,
\[
 s-\sum_{t\mid v,\ t<s}t\le v B^{-\kappa B}.
\]
Further decrease $\eta$ to be less than $\kappa/2$. The lifted interval has width $T\sigma(v)-2R\ge Mv/(4Q)>Mv B^{-\kappa B}$. Append the weights $Ms$ for all proper $s\mid v$ in increasing order. At each step the current width is the starting width plus $M\sum_{t\mid v,\ t<s}t$, so it exceeds $Ms$. These are all omitted weights. We now have every integer in $[R,\sigma(k)-k-R]$.

Use a separate copy of that interval times each $d\mid w$. The copies of actual divisors are disjoint by coprimality. The first has width greater than $w$, so each subsequent progression of step $d\le w$ gives touching translates. We obtain every integer in $[SR,S(\sigma(k)-k)-SR]$ from the lower layers of $wk$. Since $k\ge M$ dominates $Q^{12}$ and $R\le Q^6$, we have $gk>SR$. If $gk$ were at most the upper endpoint of this interval, adding a scaled closest undershoot at $w$ would represent $wk$. Consequently
\[
 0\le D=S(\sigma(k)-k)-gk<SR .
\]
Using the upper endpoint gives an undershoot at most $SR-D$. Thus $F(wk)-F(w)\le SR/(wk)=O_w(B^{-(c_1-6\eta)B})$. Substituting into the first displayed band estimate absorbs its factor $Q^{-1/16}$ into $B^{-c_w B}$ for a sufficiently small fixed positive $c_w$. This proves both assertions.

**What is left at the root.** If an odd abundant $n$ has least prime exceeding $B$ and larger relative excess, this theorem gives a proper-divisor representation. Its complement includes integers with absolute excess two. The estimate alone cannot exclude them, since $2/n$ can be much smaller than $B^{-cB}$. For bounded least prime, one can use the general result on a fixed initial core and test the first crossing of its own threshold.

## Moving the mass above a polynomial cutoff

In fact for every fixed $1<t<1+g/S$ the error in the fixed-base assertion is at most $\exp(-c_{w,t}B^t\log B)$ for sufficiently large $B$. **For every $\varepsilon>0$, any sufficiently $B$-rough weird number has relative excess at most $\exp(-B^{2-\varepsilon})$.**

Let $U$ be the largest dyadic integer at most $B^t$. Mertens' product theorem bounds the entire saturated index from primes in $[B,U)$ by $t+o(1)$. Split the tail at a dyadic $Q$ as above, now of size $U^{\eta U}$. If the below-$Q$ part $k$ has crossed $I(k)\ge1+g/S$, the part of $k$ supported on primes at least $U$ has a fixed positive log index. It therefore has a fixed positive sum of prime reciprocals. The same band selection starting from $U$ gives $d\gg_{w,t}U$ and $d>P^{15/16}$. After removal of this band, the high primes of the complementary factor $v$ still have a fixed positive reciprocal sum.

The reciprocal estimate needs a small adjustment because $v$ may have primes below $U$. For a denominator $D$ with $B\le D<U$, the products of two distinct high primes all exceed $D$. Their reciprocal mass is bounded below by a positive constant, exceeding $1/D$ for all sufficiently large $B$. For $D\ge U$ the original proof with cutoff $U$ uses products of the high primes only. Thus every normalized step defect is at most $U^{-\kappa U}$. The band size, width, and this defect bound now all have the scale $U$, so the remainder of the proof applies with $Q$ as just chosen. This proves the improvement. At $w=1$ choose any $t$ strictly between $\max(1,2-\varepsilon)$ and two. All constants can depend on $t$; the proof supplies no endpoint estimate uniform as $t$ increases to two.

## The endpoint with a fixed base

In fact, put $T=1+g/S$. There is $c_w>0$ such that for sufficiently large $B$, every nonpseudoperfect $wh$ with all primes of $h$ at least $B$ satisfies
\[
 I(wh)\le F(w)+\exp(-c_w B^T).
\]
At $w=1$ this bounds the relative excess of every $B$-rough weird integer by $\exp(-cB^2)$. In particular its reduced abundancy denominator $k=n/\gcd(n,\sigma(n))$ satisfies $k\ge\exp(cB^2)$, since a positive relative excess in lowest terms is at least $1/k$. These implications are ordinary mathematical proofs.

Let $U$ be the largest dyadic integer at most $B^T/C$, with $C>1$ a sufficiently large constant depending only on $w$. The quantitative Mertens product formula is $\prod_{p<x}(1-1/p)^{-1}=e^\gamma(\log x+O(1))$. Taking the ratio at $U$ and $B$ bounds the saturated index below $U$ by $T-b/\log B$ for some fixed $b>0$: the numerator loses $\log C$, and the denominator error after multiplication by $T$ is bounded. Let $Q$ be the largest dyadic integer at most $\exp(\eta U)$, with fixed $\eta>0$ to be chosen small. Take $k$ to be the part of $h$ below $Q$. If $I(k)<T$, the lower-layer argument above gives $F(wk)=F(w)$. Otherwise $\log I(k)$ and the saturated bound force
\[
 \sum_{p\mid k,\ p\ge U}1/p\ge b'/\log B
\]
for some $b'>0$, using $-\log(1-1/p)\le2/p$.

Some band $[P,2P)$, $P=2^iU$, has $d\gg_w P/((i+1)^2\log B)$ such primes by summing the inverse squares. Take **half** of them (rounded down) with their full exact powers for $M$, and let $v=k/M$. The chosen count is both $\gg_w U/\log B$ and greater than $P^{15/16}$ for sufficiently large $B$, uniformly in $i$, since $i+1=O(\log P)$ and $\log B=O(\log P)$. Thus $M\ge\exp(c_1U)$, and the selected band alone supplies the same central interval, radius $R\le P^6$, and gap $G\le4P^2$ as before. The other half of this band retains at least a quarter of its original reciprocal mass. Consequently the high primes of $v$ still have total reciprocal mass at least $m=c_2/\log B$.

For a proper denominator $D\mid v$, $D>1$, the normalized defect is $1/D-\sum_{e\mid v,e>D}1/e$. If $B\le D<U$, pairs of distinct high primes contribute at least $(m/2)^2/2>1/B$. For $D\ge U$, use the large-cutoff part of the reciprocal mesh proof with cutoff $U$ and mass $m$. Its initial inequality $Um^3/48\ge1$ holds eventually. For $J=\lfloor mU/4\rfloor$, the degree-$j$ product mass is at least $(m/2)^j/j!$ for $3\le j\le J$, which covers every $U\le D<U^{J-1}$. All remaining defects are at most $U^{-(J-1)}\le\exp(-c_3 U)$ because $m\log U$ is bounded below. Here $c_1,c_2,c_3$ are independent of $B$. [Mesh calculation](reciprocal_mesh.md)

Choose $\eta<\min(c_1/20,c_3/2)$. Now $M$ dominates $Q^{12}$, the band width lifts past every prime of $v$, and the lifted width exceeds $Mv/(4Q)$, enough to absorb every omitted proper layer by the defect bound just proved. Applying the fixed-base interval assembly above gives $F(wk)-F(w)\le SR/(wk)\ll_w Q^6/M$. The subsequent bands cost $O_w(Q^{-1/16})$ as in the original split. Both errors are exponentially small in $U\asymp_w B^T$, proving the claim.

For a candidate of prescribed absolute excess $E$, the bound forces $n\ge E\exp(cB^2)$. Closing this case would require further information on the arithmetic of $n$ or on its actual divisor subset sums; the least-prime bound places no upper limit on $n$.
