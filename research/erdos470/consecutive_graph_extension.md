# Large common factors from shifted primes near a consecutive crossing

Let $b$ tend to infinity and put $x=b^2/2$. There are $\gg b$ distinct primes $r>b$ dividing $s+1$ for some prime $s\le x$. Both primes lie in $[b,x+1]$. This follows from the prime number theorem, Bombieri–Vinogradov, and Brun–Titchmarsh. In a squarefree product containing all such sources and targets, their distinct product divides both the integer and its divisor sum. In particular the common divisor grows at least as $\exp(c b\log b)$ for some $c>0$.

## Shifted primes above the square-root scale

Write $\pi(x;m,-1)$ for the number of primes $s\le x$ with $s\equiv-1\pmod m$. The prime number theorem gives
\[
 \sum_{s\le x\atop s\ \mathrm{prime}}\log(s+1)\sim x.
\]
Factoring the shifted integers expresses this sum as $\sum_{r^j\le x+1}(\log r)\pi(x;r^j,-1)$ over prime powers. The terms with $j\ge2$ total $o(x)$. For $r^j\le\sqrt x$, Brun–Titchmarsh gives an upper bound of order $x/\log x$ times the convergent series $\sum_{r,j\ge2}(\log r)/\varphi(r^j)$. For $r^j>\sqrt x$, the elementary count $x/r^j+1$ gives $o(x)$ from the reciprocal-series tail, and the $+1$ terms weigh at most $\sqrt{x+1}\log(x+1)$.

Use the prime-counting form of Bombieri–Vinogradov with error $O(x/(\log x)^3)$ and cutoff $Y=\sqrt x/(\log x)^A$ for a sufficiently large fixed $A$. Prime moduli form a subfamily of the moduli in its error sum. Multiplying each error by $\log r\le\log x$ gives
\[
 \sum_{r\le Y\atop r\ \mathrm{prime}}(\log r)\pi(x;r,-1)
 =\operatorname{Li}(x)\sum_{r\le Y\atop r\ \mathrm{prime}}\frac{\log r}{r-1}
   +O\!\left(\frac{x}{(\log x)^2}\right)
 =\left(\frac12+o(1)\right)x.
\]
Here $\sum_{r\le y}(\log r)/(r-1)=\log y+O(1)$ over primes. For $Y<r\le b=\sqrt{2x}$, Brun–Titchmarsh bounds $\pi(x;r,-1)$ by $O(x/((r-1)\log x))$. The corresponding sum is $O(x\log\log x/\log x)$, since $\log(b/Y)=O(\log\log x)$. Consequently
\[
 \sum_{r>b\atop r\ \mathrm{prime}}(\log r)\pi(x;r,-1)
 =\left(\frac12+o(1)\right)x.
\]
Each nonzero summand is $O(x/b)$. When $b<r\le x^{3/4}$, use Brun–Titchmarsh and $\log(x/r)\ge(\log x)/4$ to bound $(\log r)\pi(x;r,-1)$ by $8x/(r-1)$. When $r>x^{3/4}$, the elementary bound $\pi(x;r,-1)\le x/r+1$ gives $O(x^{1/4}\log x)=o(x/b)$. Hence $\gg b$ distinct primes occur. A contributing source $s$ is odd for large $b$, so $s+1\ge2r$ and $s>b$. Each source has at most one prime divisor of $s+1$ above $b$, because $s+1\le x+1<b^2$.

## A class allowing missing primes and an arbitrary bounded tail

Fix $A\ge2$. For all sufficiently large $b$, suppose $n$ is squarefree, all its prime factors are in $[b,b^A]$, and it omits only $o(b)$ primes of $[b,x+1]$. If $n$ is abundant, then it is pseudoperfect. No condition is imposed on which primes of $(x+1,b^A]$ are selected.

Choose one source for each of the distinct targets found above. An omitted prime erases at most one chosen edge as a source, since its shifted integer has at most one target above $b$, and at most one edge as a target. Thus $\gg b$ edges with distinct targets survive. For each survivor, $r\mid n$ and $r\mid\sigma(n)=\prod_{p\mid n}(p+1)$. The excess $e=\sigma(n)-2n$ is positive by abundance, so
\[
 e\ge \prod_{r\ \mathrm{surviving}}r\ge \exp(c b\log b).
\]

Let $P$ be the first dyadic number at least $b\log b$, and let $M$ be the product of the prime factors of $n$ in $[P,2P)$. This band lies in $[b,x+1]$ for large $b$ and contains $\asymp b$ primes by the prime number theorem. Since only $o(b)$ primes are missing, it gives $d\gg P/\log P$ prime factors of $n$, so $d>P^{15/16}$. The band argument gives a radius $R\le P^6$, a proper-divisor interval $[R,T_M-R]$ for $T_M=\sigma(M)-M$, and maximum subset-sum gap at most $4P^2$. Also $T_M\ge dM/(2P)$ and $M\ge P^d$. For $v=n/M$, the starting width $T_M-2R+1$ exceeds $4P^2 b^A$, so the band interval lifts across all primes in $v$. The resulting interval $[R,T_M\sigma(v)-R]$ uses divisors with proper $M$ component. [Band argument and lifting](rough_pair_digits.md)

Every omitted proper divisor has form $Mu$ for a proper divisor $u$ of $v$ and has weight at most $n/b$. The interval already has width $T_M\sigma(v)-2R\ge (d/(2P))n-2R\ge n/b$. Each such weight can therefore be adjoined while retaining the same radius. Thus the proper divisors of $n$ represent every integer in $[R,\sigma(n)-n-R]$. The excess is in this interval. Its lower bound exceeds $R$, and $n>R$ gives the upper bound. Taking the complementary subset proves pseudoperfectness. [Complementary excess representation](Excess.lean)

At a consecutive prime crossing with first prime $b$ and last prime $q\sim b^2$, the required interval $[b,x+1]$ is fully present and $q\le b^3$ eventually. The same argument applies if one uses only $q=b^{2+o(1)}$. Set $x=\min(q-1,b^2/2)$ throughout. Then $\log x=(2+o(1))\log b$, and the Brun–Titchmarsh contribution between $Y$ and $b$ is $o(x)$ because $\log(b/Y)=o(\log x)$. The same $O(x/b)$ bound on every large-prime term gives $\gg b$ distinct targets and the cutoff for the seeded band still applies.

Mertens' product theorem gives $q=b^{2+o(1)}$ at the first crossing of index two. Thus the first abundant product of consecutive primes is pseudoperfect for all sufficiently large starting primes. Every later product along the same sequence is a multiple of that first abundant product and inherits pseudoperfectness. [Scaling pseudoperfectness](PrimitiveReduction.lean)
