# Limits of primitive pseudoperfect abundancy

For a positive integer $v$, put $I(v)=\sigma(v)/v$ and
\[
 X(v)=\left\{\sum_{d\in A}\frac1d:
        A\subseteq\{d:d\mid v,\ d>1\}\right\},
 \qquad
 \gamma(v)=1-\max(X(v)\cap[0,1]),
 \qquad F(v)=I(v)+\gamma(v).
\]
Thus $\gamma(v)$ is the normalized undershoot when $v$ is nonpseudoperfect. For deficient $v$, all its proper divisor weights can be used and $F(v)=2$. For weird $v$, $F(v)>2$, and $F(v)=(\sigma(v)+g)/v$ in the notation of the sharp multiplier formula. Primitive pseudoperfect means pseudoperfect with no pseudoperfect proper divisor. [Sharp multiplier formula](sharp_flip.md)

**Spectrum.** The limits of $I(n_j)$ over sequences of odd primitive pseudoperfect integers with $n_j\to\infty$ form exactly
\[
 \overline{\{2\}\cup\{F(w):w\text{ is odd and weird}\}}.
\]
The same set is obtained if the largest prime factor is required to tend to infinity. More precisely, pass to a subsequence on which every prime exponent stabilizes at a finite exponent or tends to infinity, and denote the resulting prime exponents by $D$. If $I(n_j)\to L$, then
\[
 L=F(D):=\sup_{d\mid D,\ d\text{ finite}}F(d).
\]
Every finite divisor of $D$ is nonpseudoperfect. In particular, $L>2$ forces a fixed abundant weird divisor along that subsequence. The formula determines the limit from $D$ and allows approximation from below by finite weird divisors when $L>2$. Conversely, every system $D$ of odd prime exponents with no finite pseudoperfect divisor occurs as such a limit profile.

## Reciprocal divisor sums and a band estimate

The sets $X(v)$ are nested under divisibility. If $d\mid v$, the weights newly available in $X(v)$ have total $I(v)-I(d)$, regardless of common prime factors in $d$ and $v/d$. In a choice of weights with sum at most 1, those from $d$ contribute at most $1-\gamma(d)$. Nesting and this weight bound give
\[
 0\le F(v)-F(d)\le I(v)-I(d).
\]
In particular, if $v$ is pseudoperfect then $I(v)=F(v)\ge F(d)$.

Take a sufficiently large dyadic $P$. Suppose $M$ has more than $P^{15/16}$ distinct prime factors, all in $[P,2P)$. Their exponents can be arbitrary. Write $T=\sigma(M)-M$. The band interval proof supplies a radius $R\le P^6$, with an interval $[R,T-R]$ in the proper-divisor sumset of $M$ and a maximum gap at most $4P^2$ in that sumset. Also $T\ge M\omega(M)/(2P)$, and $M\ge P^{\omega(M)}$. Hence $(T-2R+1)/(4P^2)>2P$ for sufficiently large $P$. If all prime factors of $v$ are below $P$, the same proof lifts the interval to $[R,T\sigma(v)-R]$, using divisor weights $ab$ with $a\mid M$, $a<M$, and $b\mid v$. Coprimality makes these weights distinct and keeps them disjoint from the proper weights $Mb$ with $b\mid v$, $b<v$. The latter weights, after division by $vM$, give exactly the set $X(v)$ of choices. [Band interval and lifting](rough_pair_digits.md)

For the lower weights, the normalized total is $a=I(vM)-I(v)$ and the normalized interval radius is $r=R/(vM)$. Suppose both $v$ and $vM$ are nonpseudoperfect. The old gap $\gamma(v)$ is at least $1/v>r$. If it were at most $a-r$, it would be represented by the lower interval since $vM\gamma(v)$ is an integer. Together with the closest old sum this would represent 1. Thus $\gamma(v)>a-r$. If $\gamma(v)>a$, use all the lower weights to reduce the gap by $a$. Equality $\gamma(v)=a$ gives a representation of 1. If $a-r<\gamma(v)<a$, use the normalized upper endpoint $a-r$. In each possible case,
\[
 \gamma(vM)\le\gamma(v)-a+r,
 \qquad F(vM)\le F(v)+r.
\]
In a product of successive such bands all increases in $F$ therefore add to at most the sum of their radii, provided the intermediate products are nonpseudoperfect.

## A bound using the small prime factors

Fix a sufficiently large dyadic cutoff $B$, and let $n$ be primitive pseudoperfect. Choose an exact prime power $p^e\parallel n$ of largest numerical value and put $n'=n/p$. Let $u$ consist of the full prime powers in $n'$ at primes below $B$. In each dyadic band $[P,2P)$ with $P\ge B$, retain the full prime powers of $n'$ if their number exceeds $P^{15/16}$, and discard the band's factors otherwise. Let $m\mid n'$ be the product of $u$ and the retained bands. Every intermediate prefix of $m$ is a proper divisor of $n$, so the band estimate applies successively. Put
\[
 \rho_B=\sum_{P=B,2B,4B,\ldots}P^{6-P^{15/16}},
 \qquad
 \delta_B=2\sum_{P=B,2B,4B,\ldots}P^{-1/16}.
\]
Then $I(m)\le F(m)\le F(u)+\rho_B$. The discarded bands cost at most $\delta_B$ in $\log I$, since $\log I(q^b)\le -\log(1-1/q)\le 2/q$. Restoring the factor $p$ in $n'$ gives
\[
 I(n)\le
 \left(1+\frac{1}{p+p^2+\cdots+p^e}\right)
 e^{\delta_B}\bigl(F(u)+\rho_B\bigr).
 \tag{1}
\]
Here $\rho_B=O(B^{-2})$ and $\delta_B=O(B^{-1/16})$. For a fixed $B$, $F(u)\le 1+\prod_{p<B}(1-1/p)^{-1}$, so the indices of primitive pseudoperfect integers are uniformly bounded.

For any $\varepsilon>0$, (1) gives a finite bound $H(\varepsilon)$ such that all sufficiently large primitive pseudoperfect $n$ with $I(n)\ge 2+\varepsilon$ have a weird divisor at most $H(\varepsilon)$. First choose $B$ large enough and then take $n$ large enough that $F(u)>2+\varepsilon/2$. The largest exact prime power tends to infinity with $n$. Cap the exponents in $u$ at an integer $A$ to obtain $d$. For the fixed set of primes below $B$, $I(u)-I(d)\to0$ uniformly in $u$ as $A\to\infty$, by the uniform geometric series bounds for these primes. Therefore $F(d)>2$ for sufficiently large $A$, and $d\le\prod_{p<B}p^A$. The proper divisor $d$ is nonpseudoperfect, so it is weird.

## Deriving the limits and realizing them

For a sequence $n_j\to\infty$, a diagonal subsequence makes each exponent either eventually constant or tending to infinity. An ordinary integer $d\mid D$ means that every exponent in $d$ is at most the corresponding limiting exponent. Each such $d$ eventually divides $n_j$ properly, making it nonpseudoperfect and giving $I(n_j)\ge F(d)$. Conversely, for a fixed $B$, the actual small prime part $u_j$ from (1) divides $D$ eventually, even if some of its exponents grow. Consequently, for $I(n_j)\to L$,
\[
 F(D)\le L\le e^{\delta_B}(F(D)+\rho_B).
\]
Letting $B\to\infty$ proves the formula. One can exhaust $D$ by an increasing sequence of finite divisors. If $L>2$, all sufficiently late terms in that exhaustion have $F(d)>2$ and are weird. This proves containment in the stated closed set.

To realize a profile, first fix an odd nonpseudoperfect integer $v$. Start from $v$ and append products of all primes in consecutive dyadic bands starting at $B>P^+(v)$, or any large $B$ if $v=1$. Each band satisfies the count condition by the prime number theorem. The product of the band indices diverges, and the index of each individual band tends to 1 by Mertens' product theorem. For any fixed $\eta>0$, stop at the first product $m=vh$ with $I(m)>F(v)+\eta$. Taking $B$ sufficiently large ensures $\rho_B<\eta$ and $I(m)<F(v)+2\eta$ by the bound on the final band's index. If all intermediate products were nonpseudoperfect, then $I(m)\le F(v)+\rho_B$, a contradiction. A pseudoperfect intermediate product makes $vh$ pseudoperfect by scaling its representation.

Put $\alpha(v)=\gamma(v)/I(v)$. For every proper divisor $d\mid v$, one has $\gamma(d)\ge\gamma(v)>0$ and $I(d)<I(v)$, so $\alpha(d)>\alpha(v)$. For any multiplier $t$ coprime to $d$, the lower obstruction gives $I(t)-1\ge\alpha(d)$ if $dt$ is pseudoperfect. Indeed the new reciprocal weights in $X(dt)$ outside $X(d)$ have total $I(d)(I(t)-1)$, which must cover the gap $\gamma(d)$. Choose $\eta$ small enough that $I(h)-1<\alpha(v)+2\eta/I(v)<\alpha(d)$ for all such $d$. For $v=1$, there are no proper divisors to check. Take $k\mid h$ minimal for pseudoperfectness of $vk$. Every proper divisor containing $v$ fails by minimality, and every divisor $dt$ with $d\mid v$ proper and $t\mid k$ fails since $I(t)-1<\alpha(d)$. Thus $vk$ is primitive pseudoperfect. Since $v$ is nonpseudoperfect, $k>1$ and its primes are at least $B$. This realizes $F(v)$ with arbitrary roughness, because $F(v)\le I(vk)\le I(vh)<F(v)+2\eta$. In particular, $v=1$ realizes 2.

Now exhaust any system $D$ of odd prime exponents with no finite pseudoperfect divisor by increasing finite divisors $v_j$. At step $j$, complete $v_j$ to a primitive pseudoperfect $n_j$ by the preceding construction, with $2\eta<1/j$ and $B>j$. The added primes escape while each fixed exponent from $v_j$ tends to the specified one in $D$. The indices are uniformly bounded by (1), and $F(v_j)\le I(n_j)<F(v_j)+1/j$, so $I(n_j)\to F(D)$, with largest prime factor tending to infinity. Taking $D$ equal to a finite weird integer realizes each $F(w)$. A diagonal choice of primitive numbers for any convergent sequence of realized limit values gives the entire closure, still with largest prime factor tending to infinity.
