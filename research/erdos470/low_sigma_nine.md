# No primitive odd weird number divisible by 45 with at most three exceptional bases

Call a prime $p$ of an odd integer $n$ exceptional if the divisor sum of its exact prime power in $n$ has odd part greater than one. If $45\mid n$ and $n$ has at most three exceptional bases, then $n$ cannot be primitive weird, where primitive means that every proper divisor is deficient. The result applies in particular when $\Omega(\operatorname{oddpart}\sigma(n))\le3$. The proof uses no coprimality condition on $n$ and $\sigma(n)$, and includes all exponents at five. [Exact checker](low_sigma_nine.py)

The nonexceptional prime factors are precisely exponent-one Mersenne primes among the prime factors of $n$. This follows by factoring the geometric divisor sum. An odd factor of the length would give an odd divisor greater than one, and a length divisible by four would supply $p^2+1$, whose odd part is greater than one. Thus the length is two and $p+1$ is a power of two. For any collection of these primes with successor $2^k$, the part with $k>K$ contributes index at most $(1-2^{-K})^{-1}$, since the sum of those reciprocal successors is at most $2^{-K}$. Write $M(E)$ for the upper index bound obtained by multiplying the factors for all Mersenne primes outside $E$ with $k\le13$ and including the tail. [Geometric divisor-sum classification](prime_power_smooth_excess_two.md)

## The two cases for seven

If seven divides $n$, the proper-divisor subsets in the table represent the listed excesses. Their complements certify pseudoperfectness. A multiple of any of these integers is pseudoperfect by scaling its representation.

| Integer | Excess | Proper divisors representing it |
| --- | ---: | --- |
| $945=3^3\cdot5\cdot7$ | 30 | 27, 3 |
| $1575=3^2\cdot5^2\cdot7$ | 74 | 63, 7, 3, 1 |
| $2205=3^2\cdot5\cdot7^2$ | 36 | 35, 1 |
| $9765=3^2\cdot5\cdot7\cdot31$ | 438 | 1, 3, 5, 7, 9, 15, 21, 31, 35, 63, 93, 155 |

So the exact part at $3,5,7$ is $315$, and 31 is absent. Three and five are exceptional, while seven is nonexceptional. If there is no further exception then $I(n)\le (624/315)M(\{3,5,7,31\})<2$. If the further exceptional base $p$ is at least 677, the same upper bound multiplied by $677/676$ is still below two. The checker verifies this strict bound. Thus $11\le p<677$, $p\ne31$.

If seven is absent, both the exact power of three and the exact power of five are exceptional. Saturating them gives an upper bound $C=(3/2)(5/4)M(\{3,5,7\})$ before the remaining exception. The checker verifies $C(41/40)<2$, so there is a third exception with base $11\le p<41$. In both bounds, counting a Mersenne base also as a possible exceptional base makes the upper estimate larger.

## Exponent boxes and exact minima

For each possible exceptional base, enumerate the exponents individually through 4 in the case with seven or through 8 in the case without seven. Use a single additional box for the larger exponents. Use minimum exponent 2 at base 3 and 1 at the other variable bases. Independently enumerate every subset of the nonexceptional Mersenne primes with $k\le19$ in the case with seven or $k\le31$ in the case without seven. Remove from the subset pool all fixed bases, exceptional bases and primes already excluded.

For each box let $m\mid n$ be the product formed using its minimum exponents and its chosen small Mersenne primes. Its index is the lower bound. The upper bound uses the saturated index $p/(p-1)$ at every open exponent and the tail bound for remaining Mersenne primes. If the upper bound is at most two, the box cannot contain an abundant integer. In every other box the checker finds $I(m)\ge2$. In a primitive abundant integer this forces $n=m$, since $m$ is nondeficient. When some $m/q$, for a prime $q\mid m$, is nondeficient as well, this exact minimum is incompatible with primitivity.

For each remaining minimum $m$, the checker computes its excess $e=\sigma(m)-2m$ and verifies that proper divisors represent $e$. For $e<50{,}000{,}000$ the bit at position $e$ in the exact subset-sum bitset is set. For larger $e$, a bitset computes the sums from the proper divisors at most 10,000. Take a contiguous attained interval $[L,U]$ from this bitset and append each remaining divisor $d$ in order as long as $d\le U-L+1$. The interval and its translate by $d$ cover every integer in $[L,U+d]$, so the check $L\le e\le U$ at the end gives an exact certificate by induction. The complement of the represented excess gives pseudoperfectness.

| Sector | Upper index at most two | Nondeficient proper divisor | Exact minima certified by bitset | Exact minima certified by interval |
| --- | ---: | ---: | ---: | ---: |
| $7\nmid n$ | 169,514 | 141,479 | 41 | 6 |
| $7\mid n$ | 4,280 | 4,932 | 108 | 0 |

The replay uses rational or integer arithmetic throughout. Run the linked Python file from this directory or pass its path to Python. [Exact replay](low_sigma_nine.py)
