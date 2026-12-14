# The exceptional last prime $q=e-17$

The branch with three center primes and $q=e-17$ survives a simultaneous modular sieve at every prime through 199, even at arbitrary powers of those primes. A surviving class has all four tail exponents one and center offsets $(-2,8,20)$. It permits an exact first core prime power $23^1$ and respects the necessary core congruences. These are local solutions of the excess equation. They leave actual primality and the global core divisor-sum equation open. [Checker](exceptional_seventeen.py) · [Origin of the exceptional branch](far_four.md)

## Core restrictions and the local equation

Write $m=105u$ with $u$ odd, coprime to 105, and $35u-32\sigma(u)=1$. Then $u\equiv11\pmod{32}$, $m\equiv3\pmod{96}$, and $\sigma(u)$ is coprime to 35. The divisor sum of $m$ is $2m-6$. The target 17 is genuinely missing from the core divisors exactly when $11,13,17\nmid u$. Each of 11, 13 and 17 supplies a subset summing to 17, using $11+5+1$, $13+3+1$ or the divisor 17 alone. Without these primes the only divisors at most 17 are $1,3,5,7,15$. The first four total 16, and a sum including 15 cannot make the remaining 2. Thus in a covered prefix with a genuine hole 17 the first prime of $u$ must be 19, 23 or 29, and $u$ must have at least five distinct prime factors by the known classification. Exact exponents at 19 and 29, when present, must be even because an odd exponent at either would put a factor 5 into $\sigma(u)$. [Core classification through four primes](prefix_six_tree.md)

Write $e=2m+12j$, $x=m+12j$ and take three offsets from $\{-14,-2,2,4,8,20\}$. The tail primes are $p_i=x+c_i$ and $q=m+x-17$. For their prime-power product $k$, the normalized equation is

\[
F(u,j)=(35u-1)\sigma(k)-35u(k+1)-2j=0.
\]

For fixed exponents the two terms involving $k$ and $\sigma(k)$ are polynomials in $j$. Every nonconstant coefficient in those terms is a multiple of 12. Thus the derivative in $j$ is $-2$ modulo 3. The tail forms are units modulo 3 because the offsets and $-17$ are units. For odd $u$, all four tail forms are odd, so $F(u,j)$ is even. The polynomial $F(u,j)/2$ has integral coefficients in $j$ and odd derivative. It also has exactly one root modulo 2. Both normalized polynomials therefore have unique roots in their successive residue classes through arbitrarily high powers of 3 and 2, respectively. Neither prime-power tower alone obstructs the branch, for any fixed exponents.

At $\ell=5,7$, $35u\equiv0$, so the equation reduces to $\sigma(k)\equiv-2j\pmod\ell$. Require each tail form to be a unit. For unit $p$ the geometric sum $\sigma(p^a)$ modulo $\ell$ is periodic in $a$ with period dividing $\ell(\ell-1)$. The coefficient $p^{\ell(\ell-1)}$ is one, and the sum over a period vanishes, either by the geometric-series formula or by $p\equiv1$. The checker enumerates all geometric residues at each exponent parity. The exponent periods 20 and 42 have gcd 2, so matching parities suffice to choose simultaneous exponent classes at both primes. The two shift residues combine independently. All 20 offset triples survive with arbitrary exponents, with a total of 270 out of 320 possible triple and parity profiles. At exponent one the survivors are exactly these four.

| Center offsets | $j\bmod5$ | $j\bmod7$ |
| --- | --- | --- |
| $(-14,-2,4)$ | 0 | 5 |
| $(-14,2,4)$ | 0 | 3 |
| $(-2,2,4)$ | 0 | 4 |
| $(-2,8,20)$ | 4 | 0 or 5 |

There are also necessary congruences at the moving tail primes. For $12j\ge48$ each center prime sees $e\equiv m-c_i\ne0\pmod{p_i}$, and $q$ sees $e\equiv17$. None of these primes divides $m-3$ since they exceed $m$. As a result, $\gcd(k,\sigma(k))=1$ is necessary for an actual solution. At exponent one, reducing modulo a center prime gives

\[
2(m-3)(m-c_i-16)\prod_{h\ne i}(1+c_h-c_i)\equiv m-c_i\pmod{p_i}.
\]

Reducing modulo $q$ similarly gives $2(m-3)\prod_i(18+c_i-m)\equiv17\pmod q$. These moving-modulus requirements are separate from the fixed small-prime sieve. Their exponents can be included by replacing the corresponding factors by geometric sums.

## A simultaneous survivor

Choose offsets $(-2,8,20)$ and exponent one at all four tail primes. Model an exact first core power $23^1$ by taking $u\equiv23\pmod{23^2}$ and imposing $35u\equiv1\pmod{32\cdot24}$. The latter congruence ensures the formal value $(35u-1)/32$ is a multiple of $\sigma(23)=24$. At each odd prime through 199 the checker finds a residue pair $(u,j)$ making all tail forms units and making $F=0$ with derivative in $j$ nonzero. It keeps $u$ a unit except at 23, where it fixes the representative $u=23$, and it chooses $u=2$ modulo 3. Holding $u$ fixed locally, the simple root in $j$ lifts to every higher power of the same odd prime. At 2 choose $u=35^{-1}\bmod256$ and lift the half-equation. The Chinese remainder theorem makes these choices simultaneous for any finite exponents of the screened primes.

For a concrete short certificate, take

\[
 M=5684955016963519847886336000,\quad
 u\equiv4670568353607571921801818251\pmod M,\quad
 j\equiv375763091146453529988073199\pmod M.
\]

This certificate uses $2^{12}$ and the cubes of the odd primes through 23. The checker also verifies a single larger class using the cubes of all odd primes through 199. Every residue in that class meets all the tested congruences at once. The construction does not use a bound on the size of $u$ or $j$. [Exact sieve and lift](exceptional_seventeen.py)

An unbounded genuine family would have a further size restriction. Put $\lambda=m/x$. The exact equation gives $\sigma(k)/k=1+3/m+O(x^{-2})$, using $m\le x<2m$ in the affine fringe. Independently the four prime-power indices give $1+3/x+1/(m+x)+O(x^{-2})$, uniformly in their exponents. Consequently $3+1/(1+\lambda)=3/\lambda+O(x^{-1})$. Its unique positive limiting solution is $\lambda=(\sqrt{37}-1)/6$, with nonzero derivative in the equation. Thus $m=((\sqrt{37}-1)/6)x+O(1)$, or $12j/m\to(\sqrt{37}-5)/6$. Fixed congruence classes alone do not force a different slope, since $u$ and $j$ may be increased independently by multiples of the class modulus.

The local roots persist, but the [global conic obstruction](exceptional_conic.md) subsequently excluded this entire branch at every exponent.
