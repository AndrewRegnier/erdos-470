# Small primes are required with at most three exceptional powers

Call an exact prime power exceptional if it is anything other than a Mersenne prime to exponent one. Every odd weird number with at most three exceptional powers is divisible by 15. In particular this holds if $\Omega(\operatorname{oddpart}\sigma(n))\le3$. The proof allows arbitrary exponents and arbitrary odd parts of the exceptional divisor sums. [Exact checker](low_sigma_oddpart.py)

The bound on the number of exceptional powers is inherited by divisors. Decreasing an exponent may remove its prime or turn an exceptional Mersenne power into an exponent-one factor. An odd weird number has a primitive weird divisor by taking its least weird divisor. Such a divisor has all proper divisors deficient, since pseudoperfectness propagates to multiples and any smaller abundant divisor would be weird. It suffices, therefore, to exclude primitive weird numbers within each missing-prime branch. An exact power has a power-of-two divisor sum precisely when it is a Mersenne prime to exponent one, so $\Omega(\operatorname{oddpart}\sigma(n))$ bounds the number of exceptional powers. [Power-of-two divisor sums](prime_power_smooth_excess_two.md) · [Primitive reduction](PrimitiveReduction.lean)

Nonexceptional factors contribute at most
\[
 M_1=\frac{8192}{8191}\prod_{p\in\{3,7,31,127,8191\}}\frac{p+1}{p}.
\]
The reciprocal sum of omitted successors is at most $2^{-13}$, which gives the displayed tail factor. If $3\nmid n$, remove the Mersenne factor at three from $M_1$. The three largest saturated factors for distinct remaining bases are $5/4$, $7/6$, and $11/10$. Their product times $(3/4)M_1$ is less than two, excluding abundance directly.

If $5\nmid n$, include the exponent-one factors of all Mersenne bases in $M_1$ and count only the extra ratio at any exceptional such base. The two largest extra factors are bounded by $9/8$ and $11/10$. With at most two exceptions the index is at most $M_1(9/8)(11/10)<2$. With three exceptions and a base at least 59, the upper bound becomes $M_1(9/8)(11/10)(59/58)<2$. Thus exactly three exceptional bases remain, all at most 53.

## The finite check when five is absent

For each triple of bases the checker starts with singleton exponents 1 through 6 and an open interval beginning at 7. It skips exponent one at a Mersenne base, since that is a nonexceptional factor. It enumerates all subsets of the other Mersenne primes up to successor $2^{19}$. This gives boxes whose minimum $m$ uses the smallest exponent in each interval and omits all larger Mersenne primes. The upper index bound saturates the open exponents and multiplies by the reciprocal tail factor $1/(1-2^{-K})$, initially at $K=19$. Each box member is a multiple of $m$.

If the upper bound is at most two, the box contains no weird number. If $m$ is abundant, any strict multiple in the box fails primitivity. Thus the checker only needs to test $m$ in this case. It can exclude $m$ when some $m/p$ is nondeficient, and otherwise it must exhibit a pseudoperfect certificate. A perfect $m$ would exclude the full box by scaling its proper-divisor sum.

For a deficient minimum with upper bound above two, the checker splits an open exponent $a$ at its current minimum if $p^{a+1}<2^K$, choosing the smallest $p^{a+1}$ when several are available. The two branches fix the exponent to $a$ or raise the minimum to $a+1$. If no open exponent meets the inequality, the checker raises the Mersenne cutoff from 19 to 31 and enumerates the new Mersenne options. These selection rules only choose which exhaustive split to perform. Every branch resolved with these two cutoffs and with minimum exponents at most nine.

The replay closes 10,618,550 terminal boxes. The exact upper bound is at most two in 10,573,217, the minimum has a nondeficient proper divisor in 45,265, and the remaining 68 are distinct primitive abundant minima. For each of those 68, the checker constructs and verifies a subset of distinct proper divisors whose sum is the excess. It uses a bounded subset search for large divisors and verifies the small remainder by exact dynamic programming. A failed search would abort the replay. The complementary proper-divisor subset sums to the minimum itself, so all 68 minima are pseudoperfect.
