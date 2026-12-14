# Excess two with three odd factors and a missing small prime

Let $n$ be odd with $\sigma(n)=2(n+1)$. If $\Omega(\operatorname{oddpart}(n+1))\le3$, then $15\mid n$. This applies to every exact exponent of $n$ and does not require primitivity. The earlier result already rules out odd-part factor count at most two. [Earlier excess-two classification](prime_power_smooth_excess_two.md) · [Exact replay](omega_three_branch.py)

An exact prime power with a power-of-two divisor sum has exponent one and Mersenne base, by the earlier classification. Call the other exact prime powers exceptions. Multiplicativity gives at most three exceptions. We use the earlier bound for all exponent-one Mersenne factors,
\[
 M_1=\frac{8192}{8191}\prod_{p\in\{3,7,31,127,8191\}}\frac{p+1}{p}
 =\frac{8796093022208}{5547005051637}.
\]

## Three is absent

The Mersenne factors contribute at most $(3/4)M_1$. The three largest possible saturated factors for the distinct exceptional bases are $5/4$, $7/6$, and $11/10$. Their product times $(3/4)M_1$ is less than two, contradicting $I(n)=2+2/n$.

## Five is absent

Include the exponent-one Mersenne factor for every Mersenne base in $M_1$, even when it is an exception. The extra ratio allowed at base three is $9/8$, at base seven is $49/48$, and at any remaining base is at most $11/10$. With at most two exceptions the upper bound is $M_1(9/8)(11/10)<2$. With three exceptions, any base at least 59 would give $M_1(9/8)(11/10)(59/58)<2$. Hence there are exactly three exceptional bases, all at most 53, and each of their divisor sums has prime odd part.

For odd exponents the earlier classification allows only 1 and 3 when the divisor sum has prime odd part. In brief, an odd prime divisor $L$ of the even geometric length would provide both odd factors $G_L(p)$ and $(p^L+1)/(p+1)$, and lengths divisible by eight would provide the odd parts of both $p^2+1$ and $p^4+1$. For even exponents the entire geometric sum is odd, and a composite length would factor it into two integers greater than one. This excludes exponent 8, whose length is nine. The checker therefore tests exponents 1, 2, 3, 4, and 6 individually, keeping each only if its divisor sum has prime odd part, and puts all even exponents at least 10 in one interval.

For each triple of bases and exponent choices, enumerate every subset of the Mersenne primes whose successors are at most $2^{19}$, omitting the exceptional bases themselves. Any odd prime dividing a fixed exceptional divisor sum is unavailable as a base, since $\gcd(n,\sigma(n))=1$. Discard triples and Mersenne choices that violate this condition. The minimum of each remaining box uses its minimum exponents and no larger Mersenne primes. Its index is a lower bound for $I(n)$, while $2+2/n$ is at most $2+2/n_{\min}$. The upper index bound uses the exact factors at fixed exponents, the saturated factors at open exponents, and the factor $1/(1-2^{-19})$ for all omitted Mersenne primes. The last factor follows by summing all reciprocals of their possible successors and bounding the product by the reciprocal of one minus that sum.

The replay uses rational arithmetic and trial division. Across 372,288 boxes, the upper bound is at most two in 369,972 cases and the lower bound exceeds $2+2/n_{\min}$ in the remaining 2,316. Thus five is also required. If the odd-part factor count is exactly three, any remaining case has both 3 and 5 in $n$ and neither in $n+1$.
