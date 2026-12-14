# Multiplicative order of 2 for an odd weird number

Let $K$ be the multiplicative order of 2 modulo an odd integer $n>1$. Every prime factor $p$ of $n$ has an order $d$ dividing $K$. The following restrictions use exact integer and rational computations.

* If $K$ is odd and has at most eight distinct prime factors, $n$ is deficient.
* If $K$ is supported on 2 and one odd prime $\ell\ge7$, $n$ is deficient. A power-of-two order is included.
* If $K$ has at most two distinct prime factors, weirdness requires excess greater than 200.
* If $K$ is odd, abundance requires at least 968,858 distinct prime factors of $n$. This count is sharp for abundance. At equality, weirdness would require an excess of at most 203, lying in a computable set of 74 integers.

## Bounds per order

Write $h=2d$ when $d$ is odd and $h=d$ otherwise. Every prime of order $d>1$ has the form $hj+1$, and the product of all such primes divides $2^d-1$. Thus their number is at most $d/\log_2(h+1)$. Each contributes at most $1/(p-1)$ to the logarithm of the abundancy index. If there are $s>0$ primes in the row, the sum is bounded by $(1+\log s)/h$, by harmonic summation. For the even-order bound the checker uses the weaker $h=d$ for every row.

For $d\le12000$, enumerate primes below $10^6$ and calculate their order by repeated modular exponentiation. The omitted primes in each such row contribute at most $d/(19\cdot10^6)$. This follows from their product and $2^{19}<10^6$. If $p$ is odd and $p^a\mid n$, the order condition gives $a\le v_p(2^d-1)+v_p(K)$ by the lifting-the-exponent lemma. Thus in the even case an exponent greater than one at $p\ne\ell$ requires $2^d=1\pmod{p^2}$. For the other small primes the contribution is bounded above by the first three alternating Taylor terms of $\log(1+1/p)$. Restoring the full index at $\ell$ costs at most $1/(\ell^2-1)$ beyond the exponent-one index.

Let $P$ be the possible prime factors of the order. Summing $(1+\log d)/d$ over $d>1$ supported on $P$ gives
$$
\prod_{q\in P}\frac q{q-1}\left(1+\sum_{q\in P}\frac{\log q}{q-1}\right)-1.
$$
Divide by two in the odd-order case. Correct the rows up to 12000 using the explicit prime pool. For all larger rows subtract a lower bound for $\log\log_2(h+1)$ in the numerator of the harmonic bound. One can replace an unspecified prime by a lower bound $q_0$ in the uncorrected rows. The upper bound on the actual row is $(1+\log d-\log\log_2(h+1))/h$. It decreases with $d$ for $d\ge3$, as follows by differentiation and $\log_2(h+1)\le d$ for $h=d$ or $h=2d$. All subsequent rounding enlarges the bound.

The checker branches over the eight increasing odd primes. Coordinates beyond the search cutoff are bounded below by consecutive primes starting at 101. Orders on fewer primes are included by padding their supports. For the two-prime case it checks $7\le\ell<257$ explicitly and treats larger primes using the placeholder 257. The entire result compares rational upper bounds to a rational lower bound for $\log 2$. [Checker](multiplicative_order.py)

## How many factors an odd-order abundant number needs

An odd prime has odd order if and only if $2^u=1\pmod p$, where $u$ is the odd part of $p-1$. In increasing order these primes begin $7,23,31,47,71,73,79,89$. The product of the first $r$ limiting indices $p/(p-1)$ is the largest possible limiting index on $r$ eligible primes. Two independent sieves found the first crossing of 2 at $r=968858$, with final prime 55,685,687. The preceding product's logarithm falls below $\log 2$ by more than $1/99999999$. The logarithmic surplus at the crossing lies between $5.96926309334\cdot10^{-9}$ and $5.96926309340\cdot10^{-9}$. Each logarithm is bounded using the positive Taylor series for $-\log(1-1/p)$, rounding every term outward.

The integer obtained by raising each of these primes to exponent nine is abundant. Its log index loses at most $-\log(1-7^{-10})+2/(9\cdot22^9)$ relative to the limiting value, by comparison with an integral for all primes from 23 onwards. Raising the primes only to exponent eight loses too much from 7 alone. The order of 2 stays odd on lifting from each odd prime to any of its powers, since the kernel of reduction has odd order.

For any abundant number with exactly $r$ eligible primes, removing the largest prime's limiting index gives at most the global bound for $r-1$ primes. Thus its largest prime is at most $10^8$. Its own finite prime-power factors lose in total less than $10^{-8}$ in logarithmic index relative to saturation. Omitting any eligible prime $p\le1500$ would lose at least $\log(p/(p-1))-\log(55685687/55685686)>10^{-8}$ compared with the best support. Each such prime therefore occurs. If $p^b\le1500$ and the exponent of $p$ were below $b$, the loss at that prime would be at least $p^{-b}\ge1/1500$. Hence every odd-order integer up to 1500 divides the candidate.

Let $m_0$ be the product of the first eight primes above. A direct divisor check shows that for every integer $23\le x\le m_0/23$ some divisor $d$ satisfies $d\le x<2d$. If a current multiple $m$ has this property, it passes to $pm$ for every remaining prime $p\le10^8$. The intervals $[23,m/23]$ and $[23p,pm/23]$ overlap since $m_0\ge10^8\cdot23^2$; on the latter interval use $p$ times a divisor at $\lfloor x/p\rfloor$. Thus the property extends to $n$ and allows any repeated prime factor. In particular consecutive divisors in the central range differ by a ratio of at most two. The overlap principle is also checked in Lean. [Lean lemmas](DivisorIntervals.lean)

The 93 eligible weights up to 1500 have subset sums covering $[204,S-204]$, where $S$ is their total and $S-407\ge3000$. Insert all remaining divisors in ascending order up to $n/23$. The first inserted weight is at most 3000 by the divisor coverage at 3000. Each later weight is at most twice the preceding weight. An interval of width $W$ persists when adding a weight $w\le W$ and its new width is $W+w\ge2w$. The only larger proper divisor is $n/7$, as there is no eligible cofactor strictly between 7 and 23. At abundance the total proper-divisor weight is $n+e$. Before $n/7$ is inserted, the width is $n+e-n/7-407>n/7$. Adding the last weight therefore gives full central coverage. Complementation leaves only the 74 unattained positive excesses below 204. [Independent rank and interval checker](odd_order_rank.py)

## The exceptional even orders at small excess

For an even order supported on 2 and either 3 or 5, write the odd prime as $\ell$. Its eligible prime factors below one million all have exponent one except possibly $\ell$, by the order-lifting test. For each excess $2\le e\le200$, consider a growing prefix $m$ and its divisor sum $s$. Every prime extending it must keep $\gcd(m,s)$ a divisor of $e$. Prune an extension if the prefix divisors already represent $e$, or if multiplying all eligible remaining index bounds gives at most 2. The small integer check ensures $e<n$ at abundance in this range, so every divisor used is proper. For the exceptional prime test exact exponents 1 through 8 and group larger exponents together. In the latter branch keep the first eight powers in the divisor list, use the limiting index, and omit the unknown divisor sum from all divisibility constraints. The omitted-order contribution is bounded using the same harmonic argument over $d=2^a\ell^b$ and geometric tails. Every branch closes. Excess one is always represented by 1.
