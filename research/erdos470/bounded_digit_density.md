# Density of full bounded divisor-digit coverage

Fix a positive integer $H$. Let $B_H$ consist of the integers $n\ge1$ for which every integer from 0 through $H\sigma(n)$ is a sum $\sum_{d\mid n}d f(d)$ with $0\le f(d)\le H$ integral. This is exactly Weingartner's class $\mathcal B_{\theta_H}$ with $\theta_H(m)=1+H\sigma(m)$. Its counting function is asymptotic to $c_H x/\log x$ with $c_H>0$. Its odd part has the same order for $H\ge2$, with its own positive constant, and its odd part is $\{1\}$ for $H=1$. [Weingartner, *Practical numbers and the distribution of divisors*, Theorem 2](https://arxiv.org/html/1405.2585v2) · [Weingartner, *An extension of the Siegel–Walfisz theorem*, Corollary 3](https://arxiv.org/html/2011.06627v2)

## Exact prime-prefix criterion

Write $n=p_1^{a_1}\cdots p_s^{a_s}$ with increasing primes, and put $m_i=\prod_{j<i}p_j^{a_j}$. The criterion is

\[
n\in B_H\quad\Longleftrightarrow\quad p_i\le1+H\sigma(m_i)\quad(1\le i\le s).
\]

For necessity, if a prime $p_i$ exceeds the displayed bound then every divisor less than $p_i$ divides $m_i$. Those divisors contribute at most $H\sigma(m_i)$, so $1+H\sigma(m_i)$ is missing. This target is within the required full interval since $m_i$ is a proper divisor. For sufficiency suppose a prefix $m$ has full coverage, put $A=H\sigma(m)$, and adjoin $p^a$ with $p\le A+1$. At scale $p^j$ the available layer sums are $p^j[0,A]$. The previously covered interval has upper endpoint $A\sum_{t<j}p^t\ge p^j-1$. Consecutive translates by $p^j$ therefore overlap or touch. Induction over the layers and primes proves the criterion. This is the bounded-digit version of the Stewart–Sierpiński practical-number criterion at $H=1$. [Weingartner, Section 1 and equation (1)](https://arxiv.org/html/1405.2585v2)

The counting theorem applies because $\theta_H(1)\ge2$ and $n\le\theta_H(n)\ll_H n\log\log(3n)$, giving the parameters $(a,b)=(0,1)$ in Theorem 2. For the odd part, Corollary 3 of the progression paper applies because $\theta_H$ is nondecreasing under divisibility and $\sigma(mn)\le\sigma(m)\sigma(n)\le m^2\sigma(n)$. The odd class modulo 2 contains both 1 and 3 when $H\ge2$, so its leading constant is positive. In both the full set and the odd class the progression paper yields a count $c x/\log x+O_H(x/\log^2 x)$. [Weingartner, Theorem 2](https://arxiv.org/html/1405.2585v2) · [Weingartner, equation (4) and Corollary 3](https://arxiv.org/html/2011.06627v2)

## An elementary density-zero argument

For density zero alone the analytic asymptotic is unnecessary. The following proof works for any prefix bound $\theta(m)\le C m^A$ with fixed $C,A>0$. It uses the elementary estimate $\pi(y)\ll y/\log y$ and the Chinese remainder theorem.

For any finite set of primes, divisibility valuations under natural density have the law of independent random variables $V_p$ with $\Pr(V_p\ge a)=p^{-a}$ for $a\ge0$. For bounded valuations this is the Chinese remainder theorem. For a general event involving the same finite set of primes, discard integers with $v_p(n)\ge L$ for any of them. The density lost is at most $\sum_p p^{-L}$, tending to zero with $L$.

Chebyshev's prime upper bound and partial summation give an absolute $C_0$ such that $\sum_{p\le Y}\log p/(p-1)\le C_0\log Y$ for $Y\ge2$. They also give $\sum_{Y<p\le Y^K}1/p\ll_K1$ for fixed $K>1$. Choose an integer $K>A(2C_0+1)+1$ and set $Y_j=2^{2^{j^2}}$. For sufficiently large $j$, $Y_{j-1}^K<Y_j$. The expected contribution $\sum_{Y_{j-1}^K<p\le Y_j}V_p\log p$ is at most $C_0\log Y_j$, so with probability at least $1/2$ it is at most $2C_0\log Y_j$. Independently, the chance that all valuations vanish for $Y_j<p\le Y_j^K$ is $\prod_{Y_j<p\le Y_j^K}(1-1/p)\gg_K1$. These two requirements define an event $E_j$, dependent only on primes in $(Y_{j-1}^K,Y_j^K]$. The $E_j$ are independent and their probabilities have a fixed positive lower bound.

The earlier contribution $Z_j=\sum_{p\le Y_{j-1}^K}V_p\log p$ exceeds $\log Y_j$ with probability at most $C_0K\log Y_{j-1}/\log Y_j=C_0K2^{1-2j}$. Thus the probabilities of such failures have an arbitrarily small sum past any sufficiently late starting point $J$. In a finite block of indices $J\le j\le N$, the probability that none of the $E_j$ occurs tends to zero as $N$ increases. The bounds transfer to natural density by the finite valuation law.

On $E_j$ with $Z_j\le\log Y_j$, the $Y_j$-smooth part $m$ of an integer satisfies $m\le Y_j^{2C_0+1}$ and hence $\theta(m)<Y_j^K$ for large $j$. All remaining prime factors exceed $Y_j^K$. The prefix condition therefore forces the integer to be $Y_j$-smooth. For fixed $j$ these integers have density zero, since the number below $x$ is at most $(1+\log_2 x)^{\pi(Y_j)}$. For a finite block the union of these exceptional smooth sets still has density zero. Taking $N$ large after $J$ makes the upper density of the prefix class arbitrarily small. This covers $\theta_H$ using $\sigma(m)\le m^2$.

## Multiplying by one unrestricted prime

Write $B(x)\sim c x/\log x$ either for $B_H$ or for its odd part when $H\ge2$. In the latter case take odd primes as multipliers. The number of distinct products $bp\le x$ with $b$ from the relevant class and $p$ prime is asymptotic to

\[
c\,\frac{x\log\log x}{\log x}.
\]

In fact the same asymptotic holds for products where $p>\theta_H(b)$, so the final prime breaks coverage. This also bounds by a density-zero set the products of a fixed base times such cofactors. [Weingartner, Theorem 2 and Corollary 3 in the respective papers](https://arxiv.org/html/1405.2585v2) · [Progressions paper](https://arxiv.org/html/2011.06627v2)

Indeed, all products with $p\le\theta_H(b)$ still have coverage. If the prime is already present its exponent increases and subsequent inequalities only get weaker. If a new prime is inserted before the next old prime $q$, the old prefix immediately before $q$ authorizes $q$ and hence also the smaller $p$. An appended prime uses the displayed hypothesis directly. For $p>\theta_H(b)$, one has $p>b$. In that case $p$ is uniquely the largest prime and determines $b$, and $b<\sqrt{x}$. Thus the upper bound for the number of products outside $B_H$ is $\sum_{b\le\sqrt{x},,b\in B}\pi(x/b)$. A lower bound is obtained by taking $b\le x^{1/3}$ and $\sqrt{x}<p\le x/b$, since $\theta_H(b)\le1+Hb(1+\log b)<\sqrt{x}$ when $x$ is large. Subtracting the primes up to $\sqrt{x}$ in these lower-bound sums costs at most $B(x^{1/3})\pi(\sqrt{x})=o(x/\log x)$.

For $y=x^{1/3}$ or $\sqrt{x}$, partial summation gives $\sum_{b\le y,\,b\in B}1/b\sim c\log\log x$ and $\sum_{b\le y,\,b\in B}(\log b)/b\ll\log x$. On this range replacing $1/\log(x/b)$ by $1/\log x$ introduces a total error $O(1/\log x)$ in the reciprocal sum with logarithmic weights. The prime number theorem is uniform for $x/b\ge\sqrt{x}$, so both prime sums have the asserted main term. The products retaining coverage contribute only $O_H(x/\log x)$. When $H=1$ and odd integers are required, $b=1$ is the only covered cofactor, so the products are just odd primes.

The same main term remains valid if one adjoining prime power $p^a$ is allowed. Powers with $a\ge2$ and $p^a\le\sqrt{x}$ contribute $O_H(x/\log x)$ by $B(x/p^a)\ll_H x/(p^a\log x)$ and convergence of $\sum_{p,a\ge2}p^{-a}$. Larger such powers force $b<\sqrt{x}$. The number of prime powers with exponent at least two up to $z$ is $O(\sqrt z)$, so summing over all $b<\sqrt{x}$ costs $O(x^{3/4})$.

## Arbitrary multipliers

A fixed dilation of $B_H$, or finitely many such dilations, preserves density zero. Allowing arbitrary multipliers of a nontrivial member gives a different count. The resulting set is exactly the integers divisible by at least one prime $p\le H+1$. Every nontrivial member has such a first prime. Conversely every power of such a prime belongs to $B_H$, so any integer divisible by $p$ can use its exact $p$-part as the covered factor and a coprime multiplier. Its density is $1-\prod_{p\le H+1}(1-1/p)$. Among odd integers the relative density uses the same product over odd primes only. Allowing $b=1$ gives all integers.

If the multiplier must lie entirely above the first failed threshold, take the longest covered prime prefix of each integer. For an integer outside $B_H$ this gives a unique factorization $n=bv$, where $b\in B_H$ and the least prime factor of $v$ exceeds $\theta_H(b)$. The condition $b>1$ is equivalent, on this complement, to the least prime factor of $n$ being at most $H+1$. Removing the covered class of density zero leaves the same periodic density. In particular, a density-zero count for covered cofactors or one unrestricted final prime cannot upper-bound a family obtained by allowing arbitrary multiplication of those cofactors.
