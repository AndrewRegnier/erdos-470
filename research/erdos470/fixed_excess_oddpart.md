# Bounding a weird integer by its excess and the odd part of its divisor sum

For each pair of positive integers $e,t$ with $t$ odd, the odd weird integers satisfying $σ(n)=2n+e$ and $\operatorname{oddpart}(σ(n))=t$ form an effectively computable finite set. Both the prime support and all exponents may vary. At excess two this gives a search parametrized solely by the odd part of $n+1$.

**Bound the higher powers.** For an exact $p^a$ with $a≥2$, put $c=\operatorname{oddpart}(σ(p^a))$. Then $p^a≤c^3$. If $a$ is even, $σ(p^a)$ is odd and exceeds $p^a$. For $a=2m-1$ with $m≥2$, write $σ(p^a)=(p+1)(1+p^2+⋯+p^{2m-2})$. The second factor has 2-adic valuation $v_2(m)$: repeatedly split an even length in half and note that $1+p^{2j}$ is two modulo four. Hence its odd part is at least $p^{2m-2}/m≥p^{m-1}$, using $m≤p^{m-1}$. As $2m-1≤3(m-1)$, the claim follows. By multiplicativity the product $H$ of **all** higher powers is at most $t^3$.

**Bound the number of first powers.** An exponent-one non-Mersenne prime contributes at least one odd prime factor of $t$ counted with multiplicity. Their number is at most $Ω(t)$. For odd $e$, the divisor sum is odd, so $n<σ(n)=t$. For $4∣e$, its 2-adic valuation equals one, so $n=t-e/2$. It remains to consider $e=2d$ with $d$ odd.

If $d≠t$, every exponent-one Mersenne prime $2^a-1$ has $2^a≤\max(td,d+1)$ by the [rotation bound](fixed_core_excess_window.md). Thus their number is at most the number of primes up to $\log_2\max(td,d+1)$. If $d=t$, each such prime dividing $t$ occurs at most once and there are at most $ω(t)$ of these. For the others, $h$ distinct successor exponents yield at least $2^h-h-2$ exceptional bases by multiplicative orders in $n/t=2^B-1$. The stronger bound with $2^h-h-1$ is available. This effectively bounds $h$ in terms of $Ω(t)$. [Order argument](resonance_orders.md)

**Enumerate the remaining primes.** Let $K$ be the bound just found for the total number of exponent-one primes. Start with the actual higher-power part $H$ (enumerable through $t^3$), and adjoin these primes in increasing order. At a deficient prefix $m$, put $D=2m-σ(m)>0$. With $k≥1$ primes remaining, the least, $p$, satisfies $p<2km/D$. Indeed abundance implies $(1-1/p)^k<I(m)/2$, and the left side is at least $1-k/p$. At a perfect prefix every multiple is pseudoperfect. At an abundant prefix, $σ(n)≥(n/m)σ(m)$ by scaling the full divisor list, so $n/m≤e$. This bounds the remaining product even if the candidate is imprimitive. Direct enumeration and a finite subset sum now decide each pair.

For example a uniform, deliberately loose upper bound is
\[
 n≤e\big(2\max(1,K)t^3\big)^{2^K}.
\]
Each deficient step gives $mp≤2K m^2$, and stopping at an abundant prefix costs a factor at most $e$. Consequently, for each fixed positive $e$, an odd weird integer of excess $e$ satisfies $\operatorname{oddpart}(σ(n))≥(\log n)^{\log_2 3-o(1)}$ as $n$ tends to infinity. Indeed the equal-odd-part case has fixed $t$ and is finite; in the unequal case $K≤\log_3 t+o(\log t)$ by the prime number theorem. The counting reduction leaves $t$ unbounded and by itself gives no sign for the existential target.

The [scaled-rotation estimate](oddpart_size.md) improves the global size bound to a quadratic bound on the logarithm, including when the excess varies.
