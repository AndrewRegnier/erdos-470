# Retaining 315 or 1155 when passing to a primitive weird divisor

Let $b=315$ or $1155$ and let $n$ be an odd weird multiple of $b$. Every nondeficient divisor of $n$ is also divisible by $b$ if $n$ has at most 36 distinct primes outside 315, or at most 145 outside 1155, respectively. A short direct check gives 12 and 46; the first-failure argument below gives the stronger counts. In particular, for either anchor, $n<10^{21}$ ensures that passing to a primitive weird divisor preserves the anchor. There is no restriction on the exponents of the other primes. This is an ordinary proof with an exact finite check.

The checked exact-exponent theorems imply $n=bu$ with $\gcd(b,u)=1$. Every proper divisor $c$ of either anchor has index $I(c)=\sigma(c)/c\le192/105$; the maximum occurs at $c=105$. Each fresh prime $p\mid u$ with $p<\sigma(b)/6$ would make $bp$ pseudoperfect. To verify this, its excess is $\sigma(b)-6p$. Its proper divisors consist of the full divisors of $b$ and $p$ times its proper divisors. The replay finds an excess representation across these two disjoint layers for all 23 fresh odd primes in the range for 315, and all 71 for 1155. A pseudoperfect divisor would make $n$ pseudoperfect. Thus the least fresh primes possible are 107 and 389 respectively. [Exact-exponent theorems](subproblems/explore/FangAnchorIncrements.lean) · [Exact arithmetic](anchor_descent_retention.py)

Now let $d\mid n$ lose part of the anchor. Write $d=cv$ where $c\mid b$, $c<b$ and $v\mid u$. Each prime dividing $v$ contributes an index smaller than $p/(p-1)$. These factors decrease with $p$. At 315, multiplying $192/105$ by the factors from the first 12 primes starting at 107 gives an exact rational smaller than two (about 1.999852). At 1155 the first 46 starting at 389 also give less than two (about 1.998610). Hence $d$ is deficient. The next saturated product in each calculation exceeds two, so this bound alone does not settle a tail with one additional prime.

The minimum $n$ with 13 eligible external primes at 315 exceeds $2\cdot10^{30}$; the analogous minimum with 47 eligible primes at 1155 exceeds $10^{130}$. Both exceed the Fang cutoff. The argument only preserves the anchor in a nondeficient divisor. The divisor can lose other support. At rank six the checked lower bound of six distinct primes for every odd weird number rules this out at a primitive weird divisor. The two checked primitive anchor exclusions then imply that any odd weird multiple of either anchor needs at least seven distinct primes. [Rank-six exclusions](subproblems/explore/FangAnchorResult.lean) · [Support lower bound](support_audit.md)

At excess two an independent, stronger exclusion applies regardless of support: the exact valuation at 5 would be one, so $3\mid\sigma(5)\mid\sigma(n)$, while $3\mid n$ gives $2n+2=2\pmod3$. [Lean](AnchorExcessTwo.lean)

## A first failed interval lift strengthens the count

The two retention bounds improve to **36 external primes at 315 and 145 at 1155**. In fact, a nondeficient divisor losing the anchor requires at least 37 or 146 primes respectively *still to come at the first failed lift*, regardless of the number of earlier lifts.

Process the increasing external full powers using the established anchor interval rule. Each successfully lifted prefix $m$ has the central proper-divisor interval, represents itself if nondeficient, and divides the weird number $n$. Therefore it must be deficient. Some lift must fail, since otherwise the final $n$ would be pseudoperfect. The failed prime exceeds $S(m)-5$, where $S(m)=\sigma(m)-m\ge(309/315)m$. At 315 the first possible prime 307 repairs by the $S-2$ rule, so an unlifted seed has first failure at or above 311. At 1155 the corresponding lower bound is 1151. [Coverage, persistence and repair](first_break_research.md)

If the failure occurs at the seed, an anchor-losing divisor starts at index at most $192/105$. Multiplying by the saturated factors of the first 36 primes starting at 311, or the first 145 starting at 1151, leaves it below two. The 37th and 146th primes first put these upper bounds above two. These are threshold crossings in an estimate, not examples of weird numbers.

If at least one full power was lifted, then $m\ge315\cdot107$ or $m\ge1155\cdot389$, respectively. Let $F=\lfloor309m/315\rfloor-5$. Every remaining prime exceeds or equals $F$. Removing any part of the anchor reduces $I(m)$ by at least a factor $R=13/12$ or $12/11$, respectively, since $I(b)/I(105)=R$ and the anchor is coprime to the rest. Reducing any other exponents can only lower the index. Thus the part of an anchor-losing divisor on the prefix has index strictly below $2/R$. For $k$ remaining primes, its tail has index at most $(F/(F-1))^k$. At the two displayed minima of $m$ the checker verifies this is below $R$ for $k=36$ and $145$, respectively. The inequality persists for larger $m$ and smaller $k$. More generally this forces $(F/(F-1))^k>R$ whenever an anchor-losing divisor is nondeficient. [Exact comparisons](anchor_descent_retention.py)

## Exact criterion without a bound on the tail

For a weird multiple $n=bu$, there is one canonical divisor to test. The largest abundancy index among all divisors of $n$ losing any part of $b$ is **exactly $I(105u)$**. Indeed such a divisor has the form $cv$ with $c$ a proper divisor of $b$ and $v\mid u$, giving $I(cv)\le I(105)I(u)$. The divisor $105u$ attains this value. In particular its index equals $12I(n)/13$ at 315, or $11I(n)/12$ at 1155.

No divisor of a weird integer can be perfect, since a perfect divisor is pseudoperfect and its representation scales. Writing $e=\sigma(n)-2n$, all nondeficient divisors retain the anchor **if and only if** $6e\le n$ at 315, or $11e\le2n$ at 1155. If the respective inequality fails, $105u$ is abundant and its divisibility into a weird integer forces it to be weird. These formulas work at arbitrary support size. For a nonprimitive member of an anchored family, a proof that this single divisor is deficient suffices for descending to a primitive divisor within the anchor, even beyond the prime-count ranges above.

The same calculation identifies the extremizing divisor for any unitary anchor. Suppose $b>1$, $n=bu$, $\gcd(b,u)=1$. For each $p^a\parallel b$ put $L_p=p+\dots+p^a$, and choose $p_*$ maximizing $L_p$. Every divisor of $n$ that loses part of $b$ divides $n/p$ for some $p\mid b$. By monotonicity on divisors and
\[
 I(n/p)=I(n)\frac{L_p}{L_p+1},
\]
the maximum is attained at $n/p_*$. The fraction follows by cancelling the other prime powers in the index. For $n$ weird with positive excess $e$, all its nondeficient divisors retain $b$ exactly when $e L_{p_*}\le 2n$. Equality would make $n/p_*$ perfect and cannot occur for a weird $n$. For a least odd weird $n$ take $b=n$: all the single-prime deletion inequalities are then equivalent to the one strict inequality $e\max_p L_p<2n$. Additional progress by simultaneous deletion would have to use information beyond the signs of the deficiencies, such as their integer values or divisor representations. Here $L_{p_*}$ is 12 at 315 and 11 at 1155.

## The retention threshold is also a density split

Let $W_b$ be the odd weird multiples of the anchor and put $p=3$ for 315 and $p=11$ for 1155, so $b/p=105$. Partition $W_b$ by $e L_p\le2n$ or $e L_p>2n$. Either child, if nonempty, has positive lower natural density. In the upper child the map $n\mapsto n/p$ is injective into the odd weird multiples of 105 with the same distinct prime support when $p=3$, or with 11 removed from the support when $p=11$.

For the lower child let $d=n/p$; it is deficient. Its integer deficiency is $D=2d-\sigma(d)\ge1$. Every sufficiently rough multiplier $k$ satisfying $I(k)<1+1/\sigma(n)$ is coprime to $n$, preserves weirdness, and also preserves deficiency of $d$: indeed
\[
 I(d)I(k)< I(d)+\frac{\sigma(d)}{d\sigma(n)}
           < I(d)+\frac{D}{d}=2.
\]
Here $\sigma(d)<\sigma(n)$ since $d$ is a proper divisor. The extended $dk$ is the canonical divisor losing the anchor in $nk$. Thus the entire positive-density multiplier set stays in the lower child. In the upper child $d$ is abundant and every multiple of it is abundant, while the same multiplier condition keeps $nk$ weird. The lower-density constant from the counting proof is at least $1/(16n\sigma(n))$ for either child containing $n$. This reduces the existence of an anchored witness with a *deficient* canonical divisor to the density of that specific class; its upper-density estimate remains open. [Multiplier counting theorem](density.md)

The exact threshold equivalences and both odd weird cofactor conclusions are now kernel-checked. The unrestricted rank-six conclusions also have direct kernel proofs, including the lost second factor of 3 at 315. [Threshold and converse](AnchorRetention.lean) · [315](subproblems/explore/Fang315LostThree.lean) · [1155 and squarefree support transfer](subproblems/explore/FangAnchorSupportTransfer.lean)
