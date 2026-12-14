# Simultaneous pseudoperfect multiples at three specified primes

An odd weird number exists **if and only if** there is an odd weird $w$ such that **all three of $3w,5w,7w$ are pseudoperfect**. There is no assumption on which of these primes divide $w$. This is an ordinary proof using the [fixed-cofactor interval theorem](fixed_profile_interval.md).

Fix an odd weird $n$. Choose one fresh prime $q>\max(7,\sigma(n)+1)$. Every $nq^a$ is weird: the added reciprocal weights total at most $I(n)/(q-1)<1/n$, whereas the deficit of any proper-divisor reciprocal subset of $n$ below one is at least $1/n$. For each $p\in\{3,5,7\}$, let $m$ be $n$ with its entire $p$-part removed. Since $I(p^a)<p/(p-1)$, abundance implies $I(m)>2(p-1)/p$. We will show that some $mp^Aq^A$ is pseudoperfect, using the same $q$ for all three primes.

**Reciprocal rows.** For any real cutoff $d\ge1$, use just the disjoint denominator rows $t,tp,tp^2,\ldots$ for $t\mid m$. Write $k=\#\{t\mid m:t\le d\}$ and let $S_k$ be the sum of their reciprocals. If $t\le d$ the first row term beyond $d$ is at most $pd$, and that row's remaining reciprocal mass is at least $1/((p-1)d)$. If $t>d$ the row contributes $p/((p-1)t)$. Hence the remaining mass is at least $1/d$ when $k\ge p-1$, and otherwise it suffices that
\[
 p(I(m)-S_k)\ge(p-1-k)/d .
\]
This also bounds the tail of the two-free-prime profile, which contains all these rows.

At $k=1$ the inequality follows from $p(I(m)-1)>p-2$ and $d\ge1$. This settles $p=3$. At $p=5$ the additional cases are $k=2,3$. The smallest possible initial denominators are bounded below coordinatewise by $1,3,7$ since $m$ is odd and coprime to 5. The respective lower bounds on $5(I(m)-S_k)$ are $4/3$ and $13/21$, exceeding $2/3$ and $1/7$.

At $p=7$, the cases $k=2,3,4$ use initial denominators bounded below by $1,3,5,9$. The lower bounds $8/3,19/15,22/45$ exceed $4/3,3/5,2/9$. For $k=5$ the right side is $1/d$. If $9\nmid m$ use the list $1,3,5,11,13$, giving lower bound $197/2145>1/13$. If $5\nmid m$ use $1,3,9,11,13$, giving $919/1287>1/13$. Otherwise $45\mid m$. When $11\nmid m$, $I(m)\ge I(45)=26/15$ and the list $1,3,5,9,13$ gives $49/585>1/13$. When $11\mid m$, $I(m)\ge I(495)=104/55$ and the list $1,3,5,9,11$ gives $49/45>1/11$. This proves the row inequality in every case.

By the [half-open interval criterion](fixed_profile_interval.md), all coarse denominators above one can be reinserted without a gap. The resulting proper reciprocal mass is $I(m)pq/((p-1)(q-1))-1>1$. Thus the target one is represented at some finite exponent. For each $p$ choose such an exponent $A_p$ at least $v_p(n)$, and put $b=\max_p A_p$. At the weird base $v=nq^b$, some power of each $p$ now gives a pseudoperfect multiple, by divisibility and scaling. The exponent triples $(i,j,k)$ for which $v3^i5^j7^k$ is weird therefore form a nonempty finite set: each coordinate is bounded by the pseudoperfect pure-power endpoint on its own axis. Choose a triple of maximal sum. The resulting $w$ is weird and all three one-step extensions are abundant and fail to be weird, hence pseudoperfect. The converse follows from $w$ itself.

In fact the narrower set of simultaneous crossings has positive lower natural density if it is nonempty. Apply the [rough multiplier count](density.md) to $w$. Its weird multiples retain all three pseudoperfect extensions by scaling. Thus a zero lower density bound for this single intersection would suffice to disprove the original existence statement.

The unresolved step is to preclude a single odd abundant $w$ whose proper divisors miss $w$ while all three one-step extensions represent their targets. Each representation at $pw$ splits exactly into a scaled proper-divisor subset of $w$ with deficit $h>0$, and a subset of divisors of the $p$-free part of $w$ summing to $ph$. The deficits may differ for the three primes; equality between them would be an extra hypothesis.

The same single-auxiliary-prime construction works with $11,13$ included, by an [exact divisor-prefix replay](prime_row_screen.md). For unrestricted auxiliary support, a [quantitative consecutive-prime argument](prescribed_multipliers.md) covers any finite list at once.
