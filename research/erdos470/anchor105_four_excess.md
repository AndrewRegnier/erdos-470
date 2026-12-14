# A missing excess equal to twice the prefix is impossible at four late prime powers

Let $m$ be a covered 105 prefix as in the three-tail theorem, and let $k$ have four distinct larger fresh prime factors with arbitrary positive exponents. In the late case where the smallest exceeds $T(m)-35$, a weird $mk$ cannot have excess $2m$. The prefix is assumed deficient and nonempty past 105, so $m\ge1155$. This result excludes one previously plausible target; it does not classify the four-prime sector. [Four-prime fringe analysis](anchor105_four_fringe.md) · [Three-prime result](anchor105_three_gaps.md)

The strict reciprocal bound $p(2m-\sigma(m))<8m$ and $p>T-35\ge29m/35-35$ force $2m-\sigma(m)=6$. The deficiency is six times the odd integer $35u-32\sigma(u)$, for $m=105u$, so the next possibility would have been 18. The full divisors of $m$ attain all multiples of 3 through $2m-6$ except possibly $m-3$. Since $35u=32\sigma(u)+1$, we have $m\equiv3\bmod96$, and the actual excess of the odd multiple is 6 modulo 12. It cannot be $m-3$. Thus any missing excess is at least $2m$.

For $e=2m$, if a tail prime $p\le2m$ and $2m-p$ is attained by the full core divisors, add $p$ to represent $e$. Apply the proper fringe pattern and its translate by $m$. The only possible primes are $m-2,m+2,m+4,m+8,2m-17$ and primes above $2m$; divisibility by 5 or 7 removes the other offsets. The pair $m-2,m+2$ directly represents $2m$. If at most two of the four core-near offsets occur, bound the tail index by saturating at $m-2,m+4,2m-17,2m+1$. Even this index falls short of abundance. The remaining three near primes have offsets $(c,4,8)$ for $c=-2$ or $2$. The small divisor-sum sieve in the three-tail checker leaves just $m=1155$ below $10^8$, where $m+4=19\cdot61$. [Exact small-root sieve](anchor105_three_powers.py)

For larger $m$ write $h$ for the product of the three near prime powers, and $q^a$ for the fourth. Set $A=(m-3)\sigma(h)$, $B=mh$, $D=B-A$. The exact equation is
\[
 A\sigma(q^a)=Bq^a+m.
\]
The following bounds apply uniformly in all three exponents. For each near prime freeze an exponent in $\{1,2,3,4\}$ or leave it at least 5. The minimum exponents bound $A/B$ from below; saturation bounds it from above. Turn these into lower and upper bounds $L,U$ for $A/D$ using the increasing function $t/(1-t)$. The checker verifies $D>16m^2$ by multiplying the minimum $B$ by one minus the upper bound on $A/B$. It also verifies $m^2/100<L\le U<m^2$.

If $a=1$, the integer $q$ lies in $[L-1/(16m),U]$. If $a\ge2$, then $q>A/D$: otherwise $A\sigma(q^a)-Bq^a=(A-Dq)q^{a-1}+A\sum_{j=0}^{a-2}q^j>m$. Multiplication by $q-1$ gives
\[
 B-Dq=\frac{A+m(q-1)}{q^a}.
\]
Thus $q-1=A/D-(B-Dq)/D$ lies in the same interval, since the correction is at most $10000/m^2+100/(16m^3)<1/(16m)$.

In all 250 boxes the interval contains no integer. Divide the numerator of $L$ by its polynomial denominator and call the polynomial quotient $P$. If $h_0$ clears its coefficients, then $h_0P(m)$ is an integer. The checker proves that $[L-1/(16m),U]$ lies strictly between $P$ and $P+1/h_0$, or strictly between $P-1/h_0$ and $P$. Each inequality is checked by clearing positive denominators and translating $m$ to $10^8+x$. The constant term is positive and all other coefficients are nonnegative. This excludes the exact equation even when all four prime exponents are unbounded. [Rational-polynomial checker](anchor105_four_excess.py)

Reproduce with the pinned Python environment and assertions enabled by running `~/.cache/lefttosolve470/python/bin/python anchor105_four_excess.py`.
