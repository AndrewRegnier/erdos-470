# Restrictions on the odd primes of an odd divisor sum

Let $n>1$ be odd with $\gcd(n,\sigma(n))=1$. The following two exclusions apply, in particular, to every odd $n$ with $\sigma(n)=2n+2$.

* If every odd prime dividing $\sigma(n)$ is a Fermat prime, then $n$ is deficient. There is no bound on the number of such primes, their sizes, or their multiplicities.
* If the odd part of $\sigma(n)$ is a positive power of a single prime $q$, then $n$ is deficient whenever $q<10{,}000$ or every prime factor of $q-1$ is at most 97.

These are exact rational computations with ordinary mathematical proofs. They have not been formalized in Lean.

## Fermat prime support

Write $G_t(p)=(p^t-1)/(p-1)$ for the divisor sum of an exact prime power $p^{t-1}$ in $n$. Suppose an odd prime $l$ divides $t$. Any prime $q$ of the odd integer $G_l(p)>1$ has $p^l=1\pmod q$. If $q$ is Fermat, the order divides both $l$ and $q-1$, a power of two. Thus $p=1\pmod q$ and $q=l$. Expanding $G_l(1+lz)$ modulo $l^2$ shows that its $l$-adic valuation is one, whereas $G_l(p)>l$. This is impossible. Consequently $t$ is a power of two. In particular $p+1$ divides $\sigma(n)$. At $p=3$, the factor $41\mid 3^4+1$ rules out $8\mid t$, so the index at 3 is at most $40/27$. At $p=5$, the factor $13\mid5^2+1$ similarly gives an index bound of $6/5$.

Fix the subset of $3,5,17,257$ that divides $\sigma(n)$. None of those selected primes can divide $n$. Enumerate every even successor $v\le100000$ supported on 2 and the selected subset. For each prime $p=v-1$ still allowed, take the index bounds above or $p/(p-1)$. The total reciprocal sum of all eligible successors, including all possible larger Fermat primes, is at most
\[
 \prod_{q\text{ selected}}\frac q{q-1}\bigg/ (1-2^{-15}).
\]
Indeed the larger Fermat primes have the form $2^k+1$ with distinct $k\ge16$. Their reciprocal sum is at most $2^{-15}$, and $\prod(1-x_i)\ge1-\sum x_i$. The factor from positive powers of two in the successors is exactly one. Subtract the reciprocal sum of all enumerated successors to bound the omitted ones, including composite predecessors. Each omitted successor exceeds 65536, so multiplying this remainder by $65536/65535$ bounds the sum of the corresponding $1/p$. Another use of the product inequality bounds their index. The largest bound over all 16 subsets is below 1.991. [Exact checker](fermat_support.py)

## One odd divisor-sum prime

Suppose now $q$ is the sole odd prime of $\sigma(n)$. For each odd prime $l\mid t$, $G_l(p)$ must be a power of $q$. As above $p\equiv1\pmod q$ is impossible, so $p$ has multiplicative order $l$ modulo $q$. Two different odd prime factors of $t$ are impossible. If $l^2\mid t$, then $G_l(p^l)\equiv l\pmod q$, coprime to $q$ since $l\mid q-1$. If $2l\mid t$, the odd factor $(p^l+1)/(p+1)>1$ divides $G_t(p)$ and is coprime to $q$ since $p^l+1\equiv2\pmod q$. Hence whenever $t$ has an odd prime factor it equals an odd prime $l\mid q-1$. These are exactly the possible even-exponent contributions.

For the remaining exponents $t$ is a power of two. The odd parts of $p^2+1$ and $p^4+1$ exceed one and are coprime. This leaves $t=2,4$. When $t=4$, the odd parts of $p+1$ and $p^2+1$ are also coprime, so $p+1$ must be a power of two. Such a cubic contributes a factor $1+p^{-2}$ above its exponent-one index.

For fixed $q$, enumerate eligible successors $2^i q^j\le5000$. The sum of reciprocals of the omitted successors is at most $q/(q-1)$ minus the sum over all enumerated successors. The reciprocal of one minus this remainder bounds the omitted exponent-one index. Over omitted Mersenne primes the sum of $1/p^2$ is less than $4/(5000-1)^2$, by geometric summation. This bounds the omitted cubic upgrades using the product inequality.

For each $l$ and $b\ge1$ there is at most one positive integral $p$ with $G_l(p)=q^b$, by strict monotonicity. If $u\le p<2u$, then $u^{l-1}<G_l(p)<(3u)^{l-1}$. This interval contains at most $l$ powers of $q\ge3$. Thus the sum of reciprocals of all such $p\ge B$ is at most $2l/B$ by dyadic summation. The checker enumerates the primes below $B=\max(500,80\sum l)$ explicitly. It computes the exact $q$-part of $p^l-1$ using modular powers, then tests equality with $G_l(p)$. All 1,228 odd primes below 10,000 yield an index below 2. The largest bound is below 1.990 at $q=31$.

For the uniform calculation take every odd prime $l\le97$ and $B=512\sum l$. Exhaust every prime $p<B$. For each $G_l(p)$ remove perfect powers until its base is no longer a perfect power. The finite check establishes that a base above 1000 never occurs for two different $p$. It includes composite bases. Consequently for any fixed $q>1000$ with 97-smooth predecessor, at most one even-exponent prime below $B$ can contribute. The dyadic bound gives the factor $256/255$ for all even-exponent primes beyond $B$.

For completeness, the pure Mersenne exponent-one factors are bounded by
\[
 M=\frac{8192}{8191}\prod_{p=3,7,31,127,8191}\frac{p+1}{p}.
\]
Here the product runs over the five displayed primes. For all other successors $2^i q^j$ with $i,j\ge1$, the sum of their reciprocals is at most $1/(q-1)$, giving an index multiplier at most $999/998$. The Mersenne primes 3 and 7 cannot have exponent three here since the odd parts of $3^2+1$ and $7^2+1$ are powers of 5. For all remaining cubic upgrades use
\[
 U=\left(1-(32/31)^2\frac4{3\cdot4^5}\right)^{-1},
\]
by bounding the sum of $(2^i-1)^{-2}$ for $i\ge5$. The one small even-exponent prime contributes at most $5/4$ for $p\ge5$. For $p=3$, replace its factor already counted in $M$ by $3/2$, an increase of only $9/8$. The complete bound $M(999/998)U(5/4)(256/255)<1.995$ proves deficiency. [Exact checker](single_prime_support.py)

## Consequence for weird numbers without a coprimality assumption

In the single-prime range above, an odd weird number with divisor sum supported on 2 and $q$ would require $q=3$. Indeed, if $q$ also divides $n$, the divisor sum of its own exact power has no factor $q$. It must be a power of two. This requires exponent one and a Mersenne prime $q$. The uniform bound for $q>1000$ already permits this factor inside $M$. For $q<10000$, the only Mersenne primes are 3, 7, 31, 127 and 8191. Restoring the factor $(q+1)/q$ in the fixed-prime calculation still proves deficiency at 7, 127 and 8191.

At $q=31$ there are no cubic upgrades, since 31 cannot divide $p^2+1$. A cutoff of one million for successors and even-exponent bases gives an unrestricted index bound below 2.001241. The only even-exponent base below the cutoff is $5^2$. Omitting any factor among $3,5^2,7,31,61,127,991$ lowers the upper bound to at most $2.001241 × 991/992 < 2$. Their product is therefore a divisor of every abundant number in the class. Its excess 9,654,578 is the sum of its distinct proper divisors 9,439,275, 215,047, 217, 35, 3 and 1. Complementing them gives a pseudoperfect representation, which scales to every multiple. [Checker and certificate](single_prime_weird.py)

## The remaining prime 3 at small excess

If an odd weird number has divisor sum supported on 2 and 3, its excess must exceed 60,006. The checker for this bound uses exact integer arithmetic, affine congruences and divisor subset sums.

Such an abundant number must contain 3 by the fixed-prime bound. All its exponents are one. The only available even-exponent lengths would be odd prime factors of 2, and a cubic upgrade would require 3 to divide the odd part of a prime square plus one. Write $n=3m$. If $\sigma(n)$ has at most one factor of 3, the prime factors consist of Mersenne primes and at most one further prime, at least 5. Their combined index is at most $M(6/5)<2$. Thus $9\mid\sigma(n)$.

The excess is a positive multiple $6h$. Writing $\sigma(n)=2^{A+1}3^{B+1}$ gives $m=2^A3^B-h$ with $A,B\ge1$. Since $m$ is odd and coprime to 3, $h$ is odd and coprime to 3. Its equation also requires $\sigma(m)/m>3/2$. Every prime of $m$ has successor supported on 2 and 3. The checker enumerates all such successors through 100,000 and bounds the omitted index by the reciprocal-sum argument above.

For a fixed $h$, requiring a prime $p\ge5$ to divide $m$ imposes $2^A3^B=h\pmod p$. Discrete logarithms give one inhomogeneous linear congruence on $(A,B)$. The checker represents all remaining integer exponents by an offset plus a rank-two integer lattice. It either finds a particular solution and the kernel of the new congruence, or proves it has no solution. The complementary branch excludes that prime and divides the index upper bound by $1+1/p$. If every exponent pair forces a forbidden prime to divide $m$, or forces a prime square to divide it, the branch closes. The checks use multiplication of units modulo these primes and squares, which also permits negative lattice coordinates.

The selected primes, together with 3, give a divisor of $n$ whose divisors can be enumerated. A pseudoperfect representation of that divisor rules out the branch. A subset of its proper divisors summing to $6h$ also certifies the whole number pseudoperfect by complementation. For all eligible $h\le10001$, every branch closed within 103,153 nodes in total. No prior bound on the size of an odd weird number is used here. [Exact checker](three_smooth_excess.py)

## A large prime gap when the divisor sum is 3-smooth

Every odd weird number with $\sigma(n)=2^A3^B$ has a prime factor exceeding $2^{512}-1$. A stronger necessary condition holds. In increasing prime order there must be a prime $p$ with $p+1>2^{500}$ for which the preceding prefix $m$ satisfies $p>(\sigma(m)-m-2c+1)/G$ for the interval parameters below. The computation makes no assumption on $A$ or $B$.

First consider a deficient squarefree prefix $m>1155$ divisible by 3 with 3-smooth divisor sum. Its deficiency $d=2m-\sigma(m)$ is at least 66. For $B\le1$ the Mersenne index bound times $6/5$ is at most $1536/805$, which suffices. For $B\ge2$, $d=6h$ with $h$ odd and coprime to 3. For $h=1,5,7$ put $m/3=2^a3^b+h$. When $m>10000$ this cofactor has index $(3/2)(1-3h/m)>(3/2)(1-3h/10000)$. The preceding affine lattice test with residue $-h$ excludes all three possibilities. A nondeficient divisor excludes a branch since its multiple would be nondeficient. Between 1155 and 10000 the checker computes the divisor sums directly.

For a possible successor $v=p+1$ let $T(v)$ be the sum of reciprocals of eligible successors at least $v$. For the finite prime-factor bound keep successors through $2^{512}$. For the unrestricted variant include all successors. Exact integer inequalities give $v T(v)\le9$ throughout the finite list, and in the unrestricted variant for $v\le2^{500}$. The checker includes every successor passing trial division through 1000 and Fermat's base-two test, as well as the small primes. This gives upper bounds even if composites pass. Above $X=2^{512}$ the omitted sum is at most $(2\cdot512+3)/X$. Indeed each exponent $b$ with $2\cdot3^b\le X$ contributes at most $2/X$ by geometric summation over powers of two. The remaining exponents contribute at most $3/X$ together.

If a deficient prefix $m$ can reach abundance through next prime $p$, the finite product inequality gives $d/(2m)<T(p+1)$. Thus whenever the applicable tail bound holds, $p+1<18m/d$. The traversal uses the sharper individual values of $T$ until a prefix meets the following sufficient conditions. Let $S=\sigma(m)-m$ and suppose the proper divisor sums cover $[c,S-c]$, with maximum gap between consecutive attainable sums at most $G$. Write $W=S-2c+1$. Require $m>1155$, $c\le68$, $18Gm\le66W$, and $m\le4S-2c+1$.

Here $pG\le W$. Adding $p$ times the proper divisor sums to the interval covers $[c,(1+p)S-c]$, since the translates overlap or touch. Adjoining the proper divisor $m$ preserves central coverage. The gap bound $G$ persists since the old small attainable sums persist, the central interval is covered, and complementing subsets gives the upper fringe. The ratio $W/m$ is nondecreasing under extension by $p$, as $S(mp)=m+(p+1)S(m)$. The inequality for adjoining $m$ is likewise preserved. At the first abundant prefix the excess lies in the covered interval unless it is below $c$. Any odd weird number in this class with excess below 68 is excluded by the preceding small-excess checker. A perfect or pseudoperfect prefix certifies its multiples by scaling. These arguments apply to a least weird divisor of a proposed counterexample in the bounded-prime class. For the unrestricted gap conclusion, apply them directly to the ordered prefixes, stopping at the first gap that fails the lifting criterion.

The calculation visits 32 prefixes. Ten are nondeficient and directly certified by subset sums. Ten have sufficient interval coverage for the lifting argument. For each of the others the reciprocal tail bounds the next prime or excludes abundance. [Exact checker](smooth_prime_limit.py)

The large successors must also have large exponents. Write each as $v=p+1=2^a3^b$. Some $v>2^{500}$ must have $b\ge10$, and some must have $a\ge13$. Furthermore, at least one such $v$ is divisible by $2^6 3^5$. The three conclusions may have different witnesses.

To prove the last assertion, suppose every large successor lies in the union of the two families $b\le4$ and $a\le5$. For each family, fix a starting successor $v=g^t h^k$, where $(g,h)$ is $(2,3)$ or $(3,2)$ and $k$ lies in the family's bounded exponent range. Any later successor in row $j$ has ratio $v/v'=h^{k-j}g^{-i}$ for an integer $i$, starting at the least integer making this ratio at most one. The first twelve terms in each row are screened modulo every prime between 5 and 5000 satisfying $g^{720}=1$ modulo that prime. The eligibility of $v'$ depends only on $t+i$ modulo 720. Large successors exceed all screening primes. The remaining geometric tail per row is bounded by $2/2^{12}$. Taking the maximum over all $k$ and all 720 possible starting residues bounds $vT(v)$ within each family. The same bound applies for an arbitrary threshold by moving to the first actual successor of that family, which only increases the prefactor. The two exact upper bounds sum to less than 9. Hence the interval lift from the preceding proof would continue indefinitely. Using one family alone, $b\le9$ or $a\le12$, gives the first two claims by the same check.
