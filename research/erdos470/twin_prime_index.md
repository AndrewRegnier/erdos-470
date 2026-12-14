# Prime-power indices in the twin-prime Pell equation

Put $\alpha=\sqrt3+\sqrt2$. For every positive odd index $n$ define
\[
 x_n=\frac{\alpha^n-\alpha^{-n}}{2\sqrt2}.
\]
If $n=1$ or $n$ is a power of an odd prime, then
\[
 \frac{\sigma(x_n^2)}{x_n^2}<\sqrt3<\frac{97}{50}.
\]
The $k=1$ twin-prime excess-two equation requires the ratio to exceed $97/50$, so it has no solution at these indices. [Pell reduction and required ratio](twin_pell_excess_two.md)

## Possible ranks of prime divisors

For odd $n$, the binomial expansion gives $\alpha^n=y_n\sqrt3+x_n\sqrt2$ with $x_n,y_n$ positive integers and $3y_n^2-2x_n^2=1$. Conversely every positive solution of this equation has this form. For $y>1$, reduction modulo two gives $y\ge3$, and the norm equation gives $6/5<x/y<5/4$. Multiplication by $\alpha^{-2}=5-2\sqrt6$ sends $(y,x)$ to the positive solution $(5y-4x,5x-6y)$ with smaller first coordinate. Descent reaches $(1,1)$. In the $k=1$ equation $(q+2)^2-6x^2=3$, we have $q+2=3y$, so this index parametrization covers the positive solutions.

The coefficient $x_n$ is odd because all terms of its binomial expansion except $n3^{(n-1)/2}$ contain a factor of two. The norm equation also gives $3\nmid x_n$. If $r$ is a prime divisor of $x_n$, the norm equation makes 3 a nonzero square modulo $r$. Quadratic reciprocity gives $r\equiv\pm1\pmod{12}$.

In $\mathbb F_{r^2}$ choose square roots of 2 and 3 and take $\beta=(\sqrt3+\sqrt2)^2=5+2\sqrt6$. The conjugate $\sqrt3-\sqrt2$ is the inverse of $\sqrt3+\sqrt2$. Thus $r\mid x_n$ exactly when $\beta^n=1$. If $d$ is the order of $\beta$, then $d>1$, since $\beta=1$ would give $\sqrt3+\sqrt2=\sqrt3-\sqrt2$ in odd characteristic. Frobenius fixes $\beta$ when 6 is a square and sends it to $\beta^{-1}$ otherwise. Consequently $d\mid r-\left(\frac6r\right)$. The odd integers $d$ and $r$ therefore satisfy $r\equiv\pm1\pmod{2d}$. The same order condition gives $r\mid x_d$.

If $n=\ell^a$ with $\ell$ an odd prime, partition the distinct primes dividing $x_n$ by their orders $d=\ell^j$, $1\le j\le a$. When $\ell=3$, the sign of $r$ modulo $d$ agrees with its sign modulo 12 because both signs are determined modulo 3. For these ranks the stronger condition is $r\equiv\pm1\pmod{4d}$.

## Summing the reciprocal bounds

For each prime factor $r^v\parallel x_n$, the local ratio $\sigma(r^{2v})/r^{2v}$ is less than $r/(r-1)$. Its logarithm is less than $1/(r-1)$. At any fixed order $d$, the distinct primes all divide $x_d<\alpha^d$, and each is at least $2d-1>\alpha$. Their count is therefore at most $d$.

Let $H_k=\sum_{i=1}^k1/i$. Order the allowed integers in pairs $2kd-1,2kd+1$ for $k\ge1$. If there are at most $t$ primes at order $d$, their contribution to the reciprocal sum is at most
\[
 \sum_{k=1}^{\lceil t/2\rceil}\frac1{kd-1}
 \le \frac{H_{\lceil t/2\rceil}}{d-1}.
\]
For a power of 3 the allowed pairs are $4kd-1,4kd+1$, giving the same bound with denominator $2d-1$. In particular the generic upper bounds are $(1+\log d)/(d-1)$ and $(1+\log d)/(2d-1)$, respectively.

**Primes $\ell\ge5$.** At the first order $d=\ell$, the count is at most $\lfloor d/2\rfloor$. For $d\ge7$ this follows from $2d-1>\alpha^2$. For $d=5$ it follows from $9^3>\alpha^5$. Both inequalities follow from $\alpha<16/5$. The number of pairs used in the reciprocal estimate is at most $k=\lfloor(d+1)/4\rfloor$. If $k=1$, the contribution is at most $1/(d-1)\le1/4$. If $k\ge2$, use $H_k\le(k+1)/2$ and $d\ge4k-1$ to get $H_k/(d-1)\le(k+1)/(8k-4)\le1/4$.

For later orders, $(1+\log d)/(d-1)$ decreases for $d>1$, and $d\ge5^j$. Since $5^j\ge25$ for $j\ge2$, the tail is bounded by
\[
 \frac{25}{24}\sum_{j\ge2}\frac{1+j\log5}{5^j}
 <\frac{25}{24}\left(\frac1{20}+\frac{5}{3}\cdot\frac9{80}\right)
 =\frac{475}{1920}.
\]
Together these bounds give a logarithm below $1/2$.

**The prime $\ell=3$.** The first order has $x_3=11$ and contributes at most $1/10$. For $j\ge2$ we have $d=3^j\ge9$ and $1/(2d-1)\le9/(17d)$. The tail is bounded by
\[
 \frac9{17}\sum_{j\ge2}\frac{1+j\log3}{3^j}
 <\frac9{17}\left(\frac16+\frac{6}{5}\cdot\frac5{12}\right)
 =\frac6{17}.
\]
Again the total is below $1/2$. The logarithm bounds use $\log5<5/3$ and $\log3<6/5$, which follow by retaining the first five and four terms of the respective exponential series. Since $e<3$, exponentiating gives the claimed ratio bound. The case $n=1$ has $x_1=1$.
