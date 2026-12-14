# Unit-deficiency prefixes at the 105 anchor

Let $u$ be odd and coprime to 105. Through four distinct prime factors, the only solutions of $35u-32\sigma(u)=1$ are $11$ and $11\cdot547\cdot1291=7767947$. Both give covered relaxed-width prefixes $105u$ of deficiency six. In particular the deficiency-six case of the first failed width for four unrestricted final primes remains possible at the level of the prefix. This is a classification through four prime factors of $u$, with unbounded exponents. The new support-four exclusion uses no width condition. [Previous support-three theorem](anchor105_equation.md) · [Support-four checker](prefix_six_tree.py) · [Four-tail reduction](close_four_tail.md)

## Deficiency and the width conditions

Write $\Delta(v)=35v-32\sigma(v)$, so the unscaled deficiency of $105v$ is $6\Delta(v)$. Every divisor $v$ of a unit-deficiency solution has $\Delta(v)>0$ because $\sigma(v)/v$ is nondecreasing under divisibility. For a fresh prime $p$ put $D_a=\Delta(vp^a)$ and $D=\Delta(v)$. Multiplicativity gives

\[
D_{a+1}=pD_a-32\sigma(v),\qquad D_{a+1}-D_a=p^a(pD-35v).
\]

Thus the raw deficiency is monotone along a single prime ray, with direction set by $pD-35v$. Its direction can change between distinct prime rays. The actual solution $11\cdot547\cdot1291$ has successive positive deficiencies $1,163,1$ after the seed. The relaxed widths at $105\cdot11$ and $105\cdot11\cdot547$ are respectively 1114 and 630772, so both lifts fit. A rule that prunes a rise in raw deficiency would discard this solution. [Covered-prefix criterion](anchor105_three_gaps.md)

If $vp^a$ is a unit solution, $a\ge1$, then

\[
(35v-Dp)\sigma(p^{a-1})=D-1.
\]

Hence $p=\lfloor35v/D\rfloor$ and the exponent is determined by $D-1$ and the remainder. The case $D=1$ gives the composite $p=35v$. Thus $D\ge3$ at any last-prime step and $p\le35v/3<29\sigma(v)+1$. The last prime automatically fits even the original fixed-digit rule. Also $p<32\sigma(v)$, and a single extra copy of $p$ at a unit solution produces $\Delta<0$ by the recurrence. This works for every prime in a unit solution by choosing that prime as the last factored prime, regardless of order. Therefore a strict multiple of a unit solution on the same support cannot solve the equation again. In any larger unit solution divisible by it, at least two distinct fresh primes must be added, all strictly greater than $35u$. Indeed, a fresh prime below $35u$ brings the index above the target and one at or above that cutoff cannot give a unit solution by itself, even with an arbitrary positive exponent.

More generally, if $w$ is the remaining product with $k$ distinct primes beginning at $p$ and $\Delta(vw)=1$, the reciprocal-product bound gives

\[
\frac{D}{35v}<\sum_{r\mid w,\,r\ \mathrm{prime}}\frac1r+\frac{1}{35vw}
\le\frac{k}{p}+\frac{1}{35vp^k}.
\]

Indeed, divide the exact index by $35/32$, bound each remaining finite prime-power ratio by $r/(r-1)$, and use $\prod(1-1/r)\ge1-\sum1/r$. The resulting integer inequality is $pD\le35kv$. For $k=2$ this guarantees the relaxed width, since $T(105v)-35\ge87v-35\ge70v$ when $v\ge3$. At $v=1$ it gives $p\le23$, an allowed seed. Thus neither of the final two relaxed width tests can remove a unit solution. At $k=3$ with $D\ge3$, the same conclusion follows from $p\le35v$.

For an elementary description of one potential recursive branch, start at a unit solution $u$ and set $A=35u$. A descendant with exactly two fresh primes of exponent one would have

\[
(p-(A-1))(q-(A-1))=A^2-A+1.
\]

This gives the branch from 11 to $7767947$. At the latter, the right side is $283\cdot52807\cdot4946188501$ and the four divisor pairs all give a composite prime candidate. This closes that particular two-new-prime branch at exponent one. The [two-power descendant theorem](unit_two_primes.md) subsequently closed higher exponents at both known unit cores. Three or more fresh primes remain open. [Factor-pair check](prefix_six_tree.py)

## Support-four computation

The earlier exact prime bounds give first prime at most 45 for support four. A first prime of 11 must have exponent one since $133/121>35/32$. For any other first prime use its saturated index. The second and third prime bounds are the necessary inequalities from the previous checker. For the third, cover the possible earlier exponent choices below $35/32$ by rows whose saturated index is strictly below that rational. A saturation cannot equal $35/32$. If a prime is free, the largest free prime survives in its reduced numerator, since it divides none of the denominators of the fixed prime powers or the saturated factors. If none is free, the exact denominator is odd. This proves the strict cutoff used to cover all exponent rows. [Prior prime-bound and exponent-row proof](anchor105_equation.md)

For any resulting row on the first three primes, use its minimum exact index $L$ and saturated index $U<35/32$. The terminal-prime identity bounds the fourth prime by the floors of $35/(35-32L)$ and $35/(35-32U)$. In a wide interval split a still-free exponent at its current minimum or raise that minimum by one. Select the smallest next prime power, so repeatedly raising bounds on a path forces all remaining exponents to tend to infinity. The two endpoint quotients then agree in the limit, and splitting stops when their floored bounds are at most 48 apart. Fixing an exponent also decreases the number of free coordinates. This avoids testing the full loosely bounded prime ranges.

For each surviving fourth prime, the full four-prime exponent row is split by the same rule. It closes if its minimum index is at least the target, if the minimum vector solves the equation, or if its saturated upper index $V$ is below the target and its minimum integer exceeds $1/(35-32V)$. A solved minimum cannot have a strict multiple on the same support by the recurrence above. Eventual closure follows from saturation being unequal to the target and the same selection rule. Thus the computation has no exponent cutoff. It visits 44,707 triple supports, 129,543 deficient prefix rows, 286,713 terminal quotient nodes, 116,995 terminal prime rows and 489,815 full exponent nodes. It finds no solution of support four. Run `python3 research/erdos470/prefix_six_tree.py` with `python-flint` and assertions enabled. [Exact checker](prefix_six_tree.py)
