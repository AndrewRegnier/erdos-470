# The first crossing for consecutive-prime multipliers

Fix a weird integer $w$. Write $S=\sigma(w)$, let $z$ be its largest proper-divisor subset sum below $w$, and set $g=w-z$ and $\alpha=g/S$. For dyadic $P$, let $h$ be the first product of consecutive primes starting at the least prime $\ge P$ with $I(h)=\sigma(h)/h\ge 1+\alpha$. For all sufficiently large $P$ depending on $w$, the first pseudoperfect multiple along this sequence is either $wh$ or $whr$, where $r$ is the prime immediately after the largest prime factor of $h$. The choice is determined by a subset sum at the bottom of the lower divisor layer. [Sharp multiplier threshold](sharp_flip.md)

## The exact local test

For any $h$ coprime to $w$, write
\[
 L_h=\{ud:u\mid w,\ d\mid h,\ d<h\},\qquad T_h=\sigma(h)-h,\qquad
 D_h=ST_h-gh=S\sigma(h)-(S+g)h.
\]
The weights in $L_h$ are distinct and sum to $ST_h$. The other proper divisors of $wh$ are $ha$ for $a$ a proper divisor of $w$. In a representation of $wh$, let $b$ be the proper-divisor subset sum at $w$ furnished by this scaled layer. Positivity gives $b\le w$, and weirdness gives $b\le z$. The lower layer must supply $h(w-b)$. Taking the complementary subset in $L_h$ turns this requirement into a subset sum equal to
\[
 ST_h-h(w-b)=D_h-h(z-b).
\]
Conversely, any such complementary subset and any top subset attaining $b$ give a representation. It follows that $D_h<0$ forces weirdness, since $wh$ is abundant. When $0\le D_h<h$, the only possible $b$ is $z$. In this range the exact test is
\[
 wh\text{ is pseudoperfect}\quad\Longleftrightarrow\quad
 D_h\text{ is a subset sum of }\{u\in L_h:u\le D_h\}.
\]
Every divisor of $wh$ at most $D_h$ belongs to $L_h$ in this range. In particular, if $D_h$ is below the least prime of $h$, the test uses only divisors of $w$ at most $D_h$.

To see why the test applies at the first crossing, write $h=Hq$ with $q$ the last prime and $D_H<0$. Multiplicativity gives
\[
 0\le D_h=qD_H+S\sigma(H)<S\sigma(H)<(S+g)h/q.
\]
Hence $D_h<h$ once $q>S+g$. Also, when $q>\max(3,S)$ it divides neither $S$ nor any factor $p+1$ of $\sigma(h)$ for $p\mid h$, so $q\nmid D_h$. In particular, the crossing is strict for sufficiently rough squarefree products. At an exactly attained threshold in the general coprime case, the local test includes the empty subset.

## One more prime suffices for large $P$

Take any fixed $\beta$ with $1+\alpha<\beta<2$. Mertens' product theorem puts $q$ between $2P$ and $P^\beta$ for all sufficiently large $P$. Bertrand's postulate then gives $r<2q<P^2$. Both $h$ and $hr$ contain the product $b_P$ of all primes in $[P,2P)$. The proper-divisor interval for $b_P$ has radius $R\le P^6$ and maximum subset-sum gap at most $4P^2$. The interval extends to $[R,T_m-R]$ for each $m\in\{h,hr\}$ by the propagation in the sharp-threshold proof, since the only added primes are below $P^2$. The same band and radius work for both products. Scaling independent copies by the divisors of $w$ gives
\[
 [SR,ST_m-SR]\subseteq \{\text{subset sums of }L_m\}.
\]
Indeed, the interval for the row with scale one has width at least $w$ for large $P$, so the translates from every other divisor row touch. [Band interval](rough_pair_digits.md) · [Propagation and scaled rows](sharp_flip.md)

The band has more than $P^{15/16}$ primes for large $P$, and $b_P\ge P^{P^{15/16}}$. Thus $gh$ and $ghr$ both exceed $SR$. At the first crossing, the interval proves pseudoperfectness whenever $D_h\ge SR$. If $D_h<SR$, the exact test above uses only divisors below $SP^6$. For $P>S$, each such divisor contains at most six prime factors from $h$.

At the next prime,
\[
 D_{hr}=rD_h+S\sigma(h)\ge Sh>SR.
\]
Since $ghr>SR$ and $ST_{hr}-ghr=D_{hr}>SR$, the target $ghr$ lies in the lower-layer interval. The scaled representation of $z$ then gives a pseudoperfect representation of $whr$. All earlier products before $h$ remain weird by $D_m<0$.

## A first crossing that fails

Take $w=70\cdot199=13930$. The proper divisors of 70 sum to 74, and they cannot sum to 70 because that would require a complement of weight 4. They attain 69 by omitting 5. At $w$, the proper divisors consist of the 199-scaled proper divisors of 70 and the unscaled divisors of 70, of total weight 144. A subset below $w$ can use at most $199\cdot69$ from the scaled layer, and using 144 from the other layer still falls short by 55. The same argument excludes equality with $w$. Since $S=144\cdot200=28800>2w$, this proves weirdness and $g=55$.

At dyadic $P=512$, the first prime is 521 and $D_{521}=28800-55\cdot521=145>0$. Thus $h=521$ is the first crossing. The divisors of $w$ up to 145 are exactly the divisors of 70, and their sum is 144. As $145<521$, the exact test proves $w\cdot521$ weird. The next product $m=521\cdot523$ succeeds by the direct lower-layer representation
\[
 55m=466+521\cdot14354+523\cdot14355,
\]
where $466=2+7+10+14+35+398$, $14354=2+10+14+398+13930$, and $14355=1+14354$. These coefficients use divisors of $w$ in three independent rows.

For each fixed $w$, eventual success at the very first crossing remains unresolved by this argument. It is enough to prove $D_h\ge SR$ for large $P$ or to represent every actual first-crossing remainder in the range $0<D_h<SR$. The latter is a finite local test at each $P$, with the tested weights and target limited by $SP^6$.
