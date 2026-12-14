# No primitive odd weird number coprime to three with at most six exceptional bases

Let $n$ be odd and coprime to three, and call a prime base exceptional when its exact prime power in $n$ has divisor sum with odd part greater than one. If there are at most six exceptional bases, $n$ cannot be primitive weird. Here primitive means that every proper divisor is deficient. The proof allows all excesses, all exponents, and arbitrary common factors of $n$ and its divisor sum. [Exact replay](mersenne_six_no_three.py)

## Restricting the exceptional bases

Every nonexceptional prime power is a Mersenne prime at exponent one. Indeed, if an odd prime had a power with divisor-sum length divisible by an odd prime, the corresponding odd-length geometric sum would give a nontrivial odd factor. A length divisible by four would supply the factor $p^2+1$, which has nontrivial odd part. The only remaining length for a positive exponent is two. [Classification](prime_power_smooth_excess_two.md)

For a Mersenne prime with successor $2^k$, its exponent-one factor in the index is $(1-2^{-k})^{-1}$. The checker finds all Mersenne primes with $k\le31$ by trial division and discards the prime 3. There are none for $32\le k\le60$. Composite $k$ are excluded by the geometric factorization, and for $k=37,41,43,47,53,59$ the checker verifies proper factors $223,13367,431,2351,6361,179951$, respectively. All later Mersenne primes together contribute index at most $(1-2^{-60})^{-1}$, since their reciprocal successors sum to at most $2^{-60}$. Multiply this by the factors from the whole enumerated pool to obtain the baseline bound $M$.

For an exceptional base $p$, an additional upper index factor is $p/(p-1)$ if $p$ is outside the enumerated Mersenne pool and $p^2/(p^2-1)$ otherwise. The second formula divides the saturated factor $p/(p-1)$ by the exponent-one factor already counted in $M$. The first remains valid for large Mersenne primes even if the tail counts part of the same contribution.

The five largest such factors come from $5,11,13,17,19$. Any base $p\ge151$ contributes at most $151/150$, and the checker verifies
\[
 M\frac54\frac{11}{10}\frac{13}{12}\frac{17}{16}\frac{19}{18}\frac{151}{150}<2.
\]
Thus fewer than six exceptions are insufficient, and all six exceptional bases are below 151. Enumerating six increasing positions in the list ordered by decreasing factor leaves 40 supports whose saturated estimate exceeds two. The replay verifies that every support contains $5,11,13$. If seven is outside the support, omitting the exponent-one factor at seven takes the upper bound below two. Hence $7\mid n$ in every surviving sector.

## Exhaustive exponent splitting

For each admissible support, choose a subset of the enumerated Mersenne primes outside it. At an exceptional base in the pool, start its exponent at two. At other exceptional bases start at one. An open exponent ranges over all values at least its current minimum. A box has lower index equal to the exact index of the product $m$ at its minimum and upper index obtained by saturating open exponents and attaching the Mersenne tail.

An upper index at most two closes the box. When the lower index is at least two, primitiveness forces $n=m$, since otherwise the nondeficient $m$ would be proper. If some prime deletion $m/p$ is nondeficient, this equality case is also incompatible with primitiveness. In every other undecided box, split one open exponent into its current minimum and the larger exponents. The checker chooses the largest relative gap $p^{-(a+1)}$ between the exact and saturated factors. The traversal asserts that every undecided box has an open exponent and that each split occurs at a current minimum at most 16. Both assertions pass, and the two disjoint children of each split cover its parent.

The exact traversal closes 22,335 boxes by the upper index and 11,168 by a nondeficient proper divisor. There are 2,072 remaining exact minima.

## Pseudoperfectness of the exact minima

Take the squarefree product $c$ of the exceptional bases and seven in an exact minimum $m$. The checker verifies that consecutive divisors of $c$ in $[5,c/5]$ have ratio at most two. This spacing lifts from $c$ to $cq$ on adjoining a prime $q$ whenever $25q\le c$, including when $q\mid c$. The old chain and its $q$-scaled copy are both divisor chains of $cq$, and their ranges overlap since $5q\le c/5$. Each chain has gaps of ratio at most two, so their union does as well. Adding any other divisors inside their combined range can only shrink gaps. The checker verifies the lifting inequality at every added prime copy. Consequently the spacing holds for all nonunit proper divisors of $m$, which lie in $[5,m/5]$.

An exact subset-sum bitset for the proper divisors of $m$ at most 10,000 yields an attained integer interval $[L,U]$. Put $T$ equal to the total of these small weights and $e=\sigma(m)-2m$. The checker verifies
\[
 U-L+1\ge 2\max\{d:d\mid m,\ d\le10{,}000\},\qquad
 L\le e,\qquad
 T-U\le m.
\]
The first inequality and the factor-two spacing let the interval absorb the next divisor $d$ in increasing order. Its upper endpoint increases by $d$ and its width in integers is then at least $2d$, so induction attaches every remaining proper divisor. The final upper endpoint is $U+(m+e-T)\ge e$, and the lower endpoint stays at $L$. Thus the excess is represented, and the complementary proper-divisor subset certifies pseudoperfectness. All 2,072 minima pass these exact interval checks. [Checker](mersenne_six_no_three.py)
