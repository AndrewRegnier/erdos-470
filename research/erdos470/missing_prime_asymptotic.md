# How many primes must a nonpseudoperfect multiple omit?

Fix any positive nonpseudoperfect integer $w$. Put $S=\sigma(w)$, let $g$ be its least positive proper-divisor undershoot, and put $\beta=S/(S+g)$. Let $M_w(x)$ be the minimum number of primes at most $x$ missing from an integer $n$ divisible by $w$ which is nonpseudoperfect. Then
\[
 M_w(x)\sim\pi(x^\beta).
\]
For weird $w$ the quantifier defining $M_w$ ranges precisely over its weird multiples, by monotonicity of abundance. For $w=1$ this says every nonpseudoperfect integer must miss at least $(1-o(1))\pi(\sqrt x)$ primes up to $x$, uniformly in the integer. The common lower bound is sharp over this class. It applies to every hypothetical odd weird number without assumptions on its largest prime, excess or primitivity.

Write $T=1/\beta=1+g/S$ and fix $0<\delta<1$. Use the prime number theorem with the classical error term in the form $\prod_{p\le z}(1+1/p)=C\log z+o(1)$, as derived in the [consecutive-prime note](consecutive_weird_spacing.md). For constant $c>0$,
\[
 \prod_{c x^\beta<p\le x}(1+1/p)
 =T-\frac{\log c}{\beta^2\log x}+o(1/\log x).
\]
The sign of the first correction will distinguish the two directions.

For a lower bound, set $B=(\log x)^2$. Suppose $n$ omits fewer than $(1-\delta)\pi(x^\beta)$ primes up to $x$. Form $k$ from all distinct prime divisors of $n$ between $B$ and $x$, so $wk\mid n$ once $B>w$. The total number of primes up to $x$ omitted from $k$ is at most $(1-\delta)\pi(x^\beta)+\pi(B)$, smaller than $\pi((1-\delta/2)x^\beta)$ for sufficiently large $x$. Among equally large subsets of the primes up to $x$, the product of local index factors is minimized by taking the largest primes. Thus $I(k)$ exceeds $T$ by at least a positive constant (depending on $w,\delta$) divided by $\log x$. However, nonpseudoperfectness of $n$ implies that of $wk$. The [fixed-base estimate](rough_fixed_gap.md) gives $I(k)\le T+B^{-c_wB}/I(w)$, a contradiction.

For the upper bound take the squarefree product $k$ of all primes in $((1+\delta)x^\beta,x]$. The expansion gives $I(k)<T$. The top-layer obstruction then keeps $wk$ nonpseudoperfect. Its number of missing primes is at most $\pi((1+\delta)x^\beta)$. The prime number theorem followed by $\delta\downarrow0$ proves the asymptotic. When $w$ is odd the constructed multiples are odd for large $x$. The proof needs only an error $o(1/\log x)$ at the chosen roughness cutoff; the elementary polynomial band bound also suffices upon increasing the power in $B$.

The exact target would follow if the existence of one odd weird number forced some weird multiples to beat the lower bound. The construction from a single base attains the upper bound and therefore does not provide that further step.
