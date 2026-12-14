# One odd prime in the divisor sum

For the current unbounded-multiplicity result, see the [absolute shared-prime bound and spacing theorem](length_leaders.md). It removes the exception-count hypothesis from the earlier finiteness argument below.

Suppose an odd abundant integer $n$ has $σ(n)=2^b q^h$ for an odd prime $q$ and $h≥1$. The next two restrictions allow arbitrary positive excess and do not require coprimality. The final exclusion below specializes to excess two.

## The largest prime factor of the predecessor must grow

For $q≥11$, write $s$ for the number of odd prime divisors of $q-1$, and $P$ for the largest of these when $s>0$. An odd abundant integer in this sector requires $s>0$ and
\[
 q<(10s+2)^{P-1}.
\]
In particular $P\log P\ge(1-o(1))\log q$ along any unbounded sequence of such primes, and $P$ must grow at least proportionally to $\log q$ if $s$ stays bounded. Thus the smoothness restriction can grow with $q$.

At odd exponents the only possibilities are exponent one, or exponent three on a Mersenne prime. The latter adds a factor $1+p^{-2}$ beyond the exponent-one index. Neither 3 nor 7 can have exponent three at $q≥11$ because their cubic odd parts are powers of 5. For the remaining possible Mersenne bases $p=2^j-1≥31$, use $p^{-2}≤4^{1-j}$ for every $j≥5$. The product of the upgrades is at most $(1-\sum_{j≥5}4^{1-j})^{-1}=192/191$. The baseline exponent-one Mersenne index is at most $65536/41013<8/5$. Every non-Mersenne exponent-one prime has successor $2^i q^j$, $i,j≥1$. Their reciprocal successors sum to at most $1/(q-1)$, giving the additional index factor at most $(q-1)/(q-2)≤10/9$. Thus the entire odd-exponent part has index less than $(8/5)(192/191)(10/9)<9/5$. [Local classifications and Mersenne bound](prime_power_smooth_excess_two.md) · [Single-support exponent classification](prime_oddpart_lengths.md)

Every positive even exponent is $\ell-1$ for an odd prime $\ell∣q-1$, with $G_\ell(p)=q^j$, $j≥1$, where $G_\ell(p)=1+\dots+p^{\ell-1}$. If $s=0$ there are no such factors. Otherwise put $z=q^{1/(P-1)}$. For each $\ell,j$ there is at most one possible base, and $G_\ell(p)<(p+1)^{\ell-1}$ gives $p>z^j-1$. Hence
\[
 \sum_{p\ {\rm at\ even\ exponent}}\frac1p
 \ \le\ s\sum_{j≥1}\frac1{z^j-1}
 \ \le\ \frac{s z}{(z-1)^2}.
\]
If $z≥10s+2$ this is at most $1/10$. The even-exponent part then has index at most $10/9$, by the finite product inequality. This contradicts abundance and proves the claim.

## Finitely many shared primes at each fixed exception count

For every $K$, there is an effectively computable finite set of possible $q$ for odd abundant integers with at most $K$ exceptional full prime powers. Here the conclusion is conditional on $q$ being the only odd prime divisor of the divisor sum. The multiplicity $h$, the exponents of $n$, its excess, and the number of exponent-one Mersenne factors can all vary.

Write $M_1$ for the Mersenne baseline in the [pair bound](fifth_power_pairs.md); $5M_1/4<2$. The largest upgrade at one exceptional base is at most $5/4$. Choose a threshold $T$ with $(5M_1/4)(T/(T-1))^{K-1}<2$ for $K≥2$. Otherwise there is no abundance. At least two exceptional bases $p<r$ must lie below $T$. At either bounded base, an odd exponent is one or three and directly bounds $q$.

An even exponent at a fixed base $p$ gives $G_u(p)=q^j$ with $u$ an odd prime. If $j≥2$, write $u=3k+i$ with $i=0,1,2$. The equation
\[
 p^i X^3-1=(p-1)Y^j,\qquad X=p^k,\quad Y=q
\]
has effectively bounded solutions. The polynomials at the three residues have no repeated roots. Bérczes, Evertse and Győry's Theorem 2.3 bounds $j$, their Theorem 2.1 bounds $X,Y$ at each fixed $j≥3$, and Theorem 2.2 handles $j=2$ for the cubic. Apply over the rational integers with $S$ consisting of the archimedean place and $Y>1$. This step is an application of a published theorem. [Published paper, p. 730](https://doi.org/10.5486/pmd.2013.5748)

It remains that both bounded bases have local sum exactly $q$. Their common repunit equation is
\[
 (r-1)p^u-(p-1)r^v=r-p .
\]
A length of three fixes $q$ immediately. Otherwise write the two lengths modulo three, with remainders $i,j$ equal to one or two. This gives the cubic Thue equation
\[
 (r-1)p^i X^3-(p-1)r^jY^3=r-p .
\]
The ratio of the two coefficients cannot be a rational cube because its valuation at $r$ is $-j$. The binary cubic is irreducible over the rationals and the right side is nonzero. Its finitely many integral solutions can be effectively enumerated. This closes all choices of the two bounded bases in principle. The local argument proves that for every fixed $T$, only finitely many shared primes $q$ permit even two exceptional bases below $T$, without an abundance assumption or a bound on the other bases. Along unbounded $q$, an abundant example must therefore acquire unboundedly many exceptional bases.

## Fifth powers at excess two

There is no odd integer with $σ(n)=2(n+1)$ and $\operatorname{oddpart}(n+1)=q^5$ for any odd prime $q$. The five-exception lower bound forces all five local costs to equal $q$, so the difficult $j≥2$ step drops out. The two-smallest-base argument leaves 96 pairs, and the low shared primes through 211 are eliminated directly. An independent small-prime index replay covers all $q≤131072$. [Pair bounds and first replay](fifth_power_pairs.md) · [Independent small-prime replay](fifth_power_local.py)

For the 96 pairs there is an elementary periodic certificate. For an equation $G_u(p)=G_v(r)$ with prime lengths at least three, first determine the required residue of $v$ from the common-repunit numerator identity modulo $p^{2+v_p(r-1)}$. The term $(r-1)p^u$ vanishes there. Likewise determine the required residue of $u$ by working at $r$. Each is a discrete logarithm in the cycle of the corresponding unit. For a trial exponent period $W$, reduce these constraints modulo the gcd of that cycle length and $W$. Check every small prime length dividing $W$, or below its bit length plus one, directly by testing whether the opposite power is exact. All other prime lengths give residues coprime to $W$.

Take the product modulus of the largest powers of every prime whose Euler totient divides $W$. All unit powers then have period dividing $W$. For a nonunit base the checked small lengths cover its preperiod. Compare the two sets of numerator residues using the remaining possibilities modulo $W$. Disjointness excludes the pair for all lengths. Periods 360, 1800, 12600, 27720 and 65520 leave respectively 26, 6, 4, 1 and 0 pairs. An independent certified PARI/GP computation solved all remaining cubics after its own congruence screen. Both methods cover all lengths. [Elementary replay](repunit_pair_wheel.py) · [Independent Thue solution](repunit_pair_thue.md)

The fifth-power proof uses ordinary exact computation. It does not depend on the large explicit constants from the general superelliptic theorem. The unrestricted global problem still includes non-prime-power odd parts and other excesses.


## Sixth powers at excess two

The exclusion also holds for $t=q^6$. There are five or six exceptional powers, so each local odd part is $q$ or $q^2$. At a bounded even-exponent coordinate the classical square repunit theorem leaves only $p=3$, length five, $q=11$ when the cost is $q^2$. The existing single-prime theorem already excludes $q<10000$. For larger $q$ the first two exceptional bases must again have repunits equal to $q$. The six-slot saturation leaves 117 pairs and the elementary modular replay excludes every one. Thus if the odd part of $n+1$ at excess two is a prime power $q^h$, one must have $h≥7$. [Sixth-power theorem and replay](sixth_power_pairs.md) · [Single-prime theorem and scope](smooth_divisor_sums.md)
