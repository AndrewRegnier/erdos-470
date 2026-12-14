# Large prime factors of the positive shift and consecutive-prime products

For every sufficiently large real $x$, the number of primes $s\le x$ with $P^+(s+1)>x^{11/20}$ is at least $(5/18+o(1))x/\log x$. Here $P^+(a)$ is the largest prime divisor of $a$. The result holds at every large cutoff $x$.

The published input is Morris Goldfeld, “On the number of primes $p$ for which $p+a$ has a large prime factor,” *Mathematika* 16 (1969), 23–27. Theorem 1 on page 23 gives, specialized to $a=1$,
\[
 \sum_{\substack{s\le x\\s\ {\rm prime}}}
 \ \sum_{\substack{\sqrt x<r\le x\\r\ {\rm prime},\ r\mid s+1}}\log r
 = \frac{x}{2}+O\!\left(\frac{x\log\log x}{\log x}\right).
\]
The paragraph following (7) on page 25 also explicitly derives a positive lower bound of order $x/\log x$ beyond $x^{1/2+c_0}$ for a fixed $c_0>0$. The title, theorem, and the page 25 deduction cover the positive shift. [Journal DOI](https://doi.org/10.1112/S0025579300004575) · [Author's scan](https://www.math.columbia.edu/~goldfeld/PrimeShifts.pdf)

To obtain the explicit exponent $11/20$, subtract the terms with $\sqrt x<r\le x^{11/20}$. Brun–Titchmarsh in the reduced class $-1\bmod r$ and weighted Mertens give
\[
 \begin{aligned}
 \sum_{\sqrt x<r\le x^{11/20}}\pi(x;r,-1)\log r
 &\le \frac{2x}{(9/20)\log x}
       \sum_{\sqrt x<r\le x^{11/20}}\frac{\log r}{r-1}\\
 &=\left(\frac29+o(1)\right)x ,
 \end{aligned}
\]
where $r$ runs over primes. The residual log-weight is at least $(5/18+o(1))x$. For large $x$, at most one prime $r>x^{11/20}$ divides any given $s+1$, since $x^{11/10}>x+1$. Each counted weight is at most $\log x$. This gives the stated count. [Montgomery–Vaughan Brun–Titchmarsh bound](https://doi.org/10.1112/S0025579300004708)

## Consequence for consecutive-prime products

For primes $b\le q$, write $n=\prod_{b\le p\le q}p$. If $q\ge b^3$ and $b$ is large, the prefix through $b^3$ is pseudoperfect. To see this, take the first dyadic $P\ge b$, so $P<2b$, and take $M$ to be the product of every prime in $[P,2P)$. This is a full band inside the prefix. Its proper-divisor sumset has central interval radius $R\le P^6$ and gap bound $G\le4P^2$ by the band lemma. Write $T_M=\sigma(M)-M$. The prime number theorem supplies $\omega(M)\gg P/\log P$, so $T_M/M\ge\omega(M)/(2P)\gg1/\log P$ and the interval width $T_M-2R+1$ exceeds $b^3G$. Thus the band interval lifts across all other prime factors in the prefix. [Band and lifting lemma](rough_pair_digits.md)

More generally the same argument applies to any endpoint $q'\le b^3$ that includes the full band. Write the corresponding product as $Mv$. After the lift, the attained interval from divisors with a proper $M$ component is $[R,T_M\sigma(v)-R]$. The omitted proper weights have the form $Ms$ with $s$ a proper divisor of $v$. Since all primes of $v$ are at least $b$, these weights are at most $Mv/b$, less than the current interval width for sufficiently large $b$. Append them to obtain $[R,\sigma(Mv)-Mv-R]$ as proper-divisor sums. For an abundant product, its excess lies below the upper endpoint since $Mv\ge R$. If the excess is at least $R$, the interval represents it and the complementary sum represents $Mv$. The prefix through $b^3$ has index $3+o(1)$ by Mertens, so its excess exceeds $R$ and it is pseudoperfect.

Now assume $n$ is weird. The prefix argument forces $q<b^3$, as pseudoperfectness passes to multiples. Abundance and Mertens give $q\ge b^{2-o(1)}$, by the asymptotic $I(n)=(1+o(1))\log q/\log b$ uniform for $q\ge b$. Thus $n$ contains the full dyadic band. The interval argument yields positive excess
\[
 0<e=\sigma(n)-2n<R\le64b^6.
\]

Take $x=q$ in the shifted-prime count. For large $b$, $q^{11/20}>b+1$. Every qualifying prime $s\le q$, together with its associated prime $r>q^{11/20}$ dividing $s+1$, lies in $[b,q]$. Indeed $s\ge r-1>b$, and $s$ is odd, so $r\le(s+1)/2\le q$. Each $r$ accounts for at most $(q+1)/r$ possible primes $s$. Hence there are $\gg q^{11/20}/\log q$ distinct such $r$. All divide $n$ and all divide $\sigma(n)=\prod_{b\le p\le q}(p+1)$. The product of any seven of them therefore divides $e$, forcing $e>b^7$, a contradiction for sufficiently large $b$.

Consequently only finitely many consecutive-prime products can be weird. The argument already bounds their least prime $b$ by an absolute cutoff. For any fixed $b$ below that cutoff, a longer consecutive product eventually contains a fixed pseudoperfect block whose own least prime is sufficiently large. The proof supplies an asymptotic finiteness statement.
