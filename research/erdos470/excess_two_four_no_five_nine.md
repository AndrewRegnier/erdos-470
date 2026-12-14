# Four exceptions in the excess-two case with nine present and five absent

There is no odd integer $n$ with $\sigma(n)=2n+2$, $9\mid n$, $5\nmid n$, and exactly four exceptional prime bases. A base is exceptional if its exact prime power has divisor sum with odd part greater than one. The exclusion covers every exponent and any number of exponent-one Mersenne factors, with no bound on the odd parts of the exceptional divisor sums. [Exact replay](excess_two_four_no_five_nine.py)

In this equation $\gcd(n,\sigma(n))=1$, and every proper divisor is deficient. For the latter, an odd integer of excess two is weird, and the small-excess descent applies without a least-witness hypothesis. Thus a nondeficient divisor already forces equality with $n$. [Lean descent theorem](SmallExcessDescent.lean)

## Restricting the first two exceptional bases

The exact power of 3 is exceptional since its exponent is at least two. Write $p<q<r$ for the remaining exceptional bases. All nonexceptional factors are exponent-one Mersenne primes. Use $M$ for the product of the exponent-one index factors of all Mersenne primes other than 3 through successor exponent 31, multiplied by $(1-2^{-60})^{-1}$ for all larger ones. The Mersenne prime list through exponent 127 is certified by the Lucas–Lehmer test, and the next exponent after 31 is 61. The tail follows from $\sum_{k\ge61}2^{-k}=2^{-60}$ and the inequality $\prod(1-x_k)\ge1-\sum x_k$. [Mersenne enumeration and tail](mersenne_three_once.py)

Set $C=(3/2)M$, using the saturated factor at three. An additional exceptional base $t$ contributes at most $u(t)=t/(t-1)$. For $t$ in the enumerated Mersenne pool replace this by $u(t)=t^2/(t^2-1)$, since its exponent-one factor is already counted. Exact rational checks give
\[
 C\frac78\frac{11}{10}\frac{13}{12}\frac{17}{16}<2,\quad
 C\left(\frac{29}{28}\right)^3<2,\quad
 C\frac{11}{10}\left(\frac{107}{106}\right)^2<2.
\]
Without seven, the three exceptional bases are at least 11, 13 and 17, giving the first contradiction. If $p\ge29$, all three extra factors give the second bound. Each first extra factor is at most $11/10$, including the upgrade $49/48$ at seven. Thus $q\ge107$ gives the third contradiction. It follows that $7\mid n$, $p<29$, and $q<107$.

For each ordered pair of primes satisfying these bounds, the estimate $C u(p)u(q)(q+2)/(q+1)$ bounds the index, using $r\ge q+2$. Exactly 40 pairs have upper bound greater than two.

## Bounding the last exceptional base

For a pair $p,q$, choose each subset of the nonexceptional Mersenne pool through exponent 31, excluding the exceptional bases and including seven if it is nonexceptional. For the powers at $3,p,q$, start at exponent one for a non-Mersenne base and two for an exceptional Mersenne base. These exponents are open, meaning every higher exponent is initially allowed. Discard any exact local divisor sum with a common prime factor with the known base product. At an open exponent, advance the minimum past initial exponents that violate this test. Each proposed exponent is ruled out by its own local divisor sum, which would divide the full divisor sum if that exponent occurred. Whenever a new prime is selected, repeat the test for the enlarged base product.

Let $m$ be the product at the current minimum exponents, $S=\sigma(m)$, and $U$ the upper index of the prefix before the final exceptional prime is adjoined. The upper index uses saturation at the open exponents and covers the full remaining Mersenne tail. A nondeficient $m$ closes the prefix, since $m$ is a proper divisor of any candidate. Otherwise put $D=2m-S>0$. From $mr\mid n$,
\[
 \frac{S(r+1)}{mr}=I(mr)\le I(n)=2+\frac2n\le 2+\frac2{mr},
 \qquad r\ge \frac{S-2}{D}.
\]
Also $2<I(n)\le U\,r/(r-1)$, giving $r<2/(2-U)$ whenever $U<2$. Abundance is impossible immediately if $U(q+2)/(q+1)\le2$.

Refine a prefix whose resulting prime interval spans more than four between integer endpoints, or whose upper index $U$ is at least two. Split an open exponent into its current minimum and a higher tail, or test the presence of the next possible Mersenne prime. Saturation and the Mersenne tail are merely bounds, so refinement preserves all admissible factorizations. The traversal finds 4,948 narrow intervals, with largest upper endpoint 199,296. Test the odd primes in each interval individually. A prime already present in the prefix cannot be the final exceptional base.

After adjoining each candidate $r$, its exponent is open as above. Continue splitting until the upper index is at most two or the minimum is nondeficient. In the latter case the minimum is the only possible equality candidate by primitive deficiency. Evaluate $\sigma(m)-2m$ exactly there. Any still-open branch requiring Mersenne exponents beyond the test range would raise an error, and the completed traversal reaches none.

The replay visits 12,464 prefix nodes and 7,369 completion nodes. It tests 2,039 final-prime choices and finds 2,530 nondeficient exact minima, every one with excess different from two. All index comparisons and endpoint calculations use rational or integer arithmetic. [Exact replay](excess_two_four_no_five_nine.py)
