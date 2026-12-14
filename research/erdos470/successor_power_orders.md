# A prime-length successor construction

Take an odd prime $p$, put $y=p+1$, and consider the witness equation $σ(n)=2(n+1)$ at $n=y^k-1$, $k≥2$. Its odd divisor-sum support is exactly that of $y$. The full power of $p$ in $n$ has exponent one. To see this, if its geometric length has an odd divisor $m>1$, the factor $1+p+⋯+p^{m-1}>1$ is one modulo $p+1$. If four divides the length, the factor $p^2+1$ has odd part greater than one, coprime to $p+1$. So length two is forced. Expanding $(1+p)^k-1$ modulo $p^2$ now gives $p\nmid k$.

Set $m=(y^k-1)/(y-1)$. The supported-divisor-sum step and the exact witness construction have separate pinned proofs. [Local support](SuccessorSupportedSigma.lean) · [Witness equivalence](SuccessorPowerWitness.lean)

The two factors $p$ and $m$ are coprime. Since $σ(p)=y$, the witness equation is equivalent to $σ(m)=2y^{k-1}$. At $k=2$ this is exactly $σ(p+2)=2(p+1)$, the prime-neighbor deficiency-two construction. [Checked square construction](Excess.lean) · [Prior search](factor_design.md)

**For an odd prime length $k=\ell$, the odd part $c$ of $p+1$ must have at least 91 prime factors counted with multiplicity.** If $c=1$ then the odd part of $n+1$ is one, already excluded. Otherwise $y≥2·3^h$ for $h=Ω(c)≥1$. Every prime $r$ of $m$ has order $\ell$ for $y$ modulo $r$. Indeed $r∣y^\ell-1$, and if $r∣y-1=p$, coprimality fails. Thus the primes of $m$ are all one modulo $2\ell$. The required index is
\[
 I(m)=\frac{2y^{\ell-1}}{1+y+\dots+y^{\ell-1}}>2(1-1/y)\ \ge\ 2-3^{-h}.
\]
The odd part of $σ(m)$ is $c^{\ell-1}$, so $m$ has at most $h(\ell-1)$ exceptional full prime powers. This controls their number even when some of them share every odd prime factor of their divisor sums.

For the nine primes $3≤\ell≤29$, compute the baseline from the exponent-one indices of every eligible Mersenne prime through successor exponent 31. A multiplier $(1-2^{-60})^{-1}$ allows every possible larger Mersenne prime. For an exceptional prime $r≡1\bmod 2\ell$ add the factor $r/(r-1)$, or $r^2/(r^2-1)$ if $r$ is Mersenne and already allowed in the baseline. Sort the eligible factors with $r≤10000$, permitting as many copies of $10001/10000$ as needed for all larger bases. At each $1≤h≤90$ the baseline times the largest $h(\ell-1)$ such factors is at most $2-3^{-h}$. All comparisons use exact rational arithmetic. [Replay](successor_power_orders.py)

For $\ell≥31$, any exponent-one Mersenne prime in $m$ has odd successor exponent at least three. Their total index is at most $6/5$, since the sum of the reciprocal successors is at most $\sum_{j≥0}2^{-3-2j}=1/6$. The $i$th distinct exceptional base is at least $2\ell i+1$, so the sum of their reciprocal bases is at most $H_{90\ell}/(2\ell)$ for $h≤90$. The harmonic number satisfies $H_N≤1+\lceil\log_2 N\rceil$. At $\ell=31$, $2(1+\lceil\log_2(90\ell)\rceil)≤\ell$; advancing $\ell$ by two increases the ceiling by at most one. Hence the reciprocal sum is at most $1/4$, and the product of saturated indices is at most $4/3$. The resulting bound $8/5$ is strictly less than $2-3^{-h}$. This includes all larger prime lengths.

For arbitrary $h$, the same harmonic estimate yields $H_{h(\ell-1)}>2\ell\log(25/18)$, since $I(m)>5/3$ and the Mersenne baseline is at most $6/5$. Here use $\log(r/(r-1))≤1/(r-1)≤1/(2\ell i)$ for the successive bases. In particular the odd factor count required of $c$ grows at least exponentially in $\ell$ up to a factor of $\ell$. Odd prime lengths with larger $h$, composite lengths and the prime-neighbor equation remain open.
