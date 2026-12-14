# At least four odd factors of n+1 for every odd excess-two candidate

For every odd positive $n$ satisfying $\sigma(n)=2(n+1)$,
\[
 \Omega(\operatorname{oddpart}(n+1))\ge4 .
\]
The count includes multiplicity, and the exponents in $n$ are unrestricted. This is a computational exclusion using exact integer and rational arithmetic. The [squarefree four-distinct-prime statement](excess_two_smooth.md) has a stronger conclusion under its additional hypothesis.

Call a full prime power exceptional when the odd part of its divisor sum exceeds one. All other full prime powers have exponent one and Mersenne prime base. This follows because an odd prime dividing the geometric length contributes an odd geometric factor, and a length divisible by four contributes $p^2+1$ with odd part greater than one. With odd-part count at most three, multiplicativity permits at most three exceptional prime powers.

The [missing-prime exclusion](omega_three_branch.md) forces $15\mid n$. The [nine-divisibility exclusion](omega_three_nine.md) then forces $3\parallel n$, and $5$ has positive even exponent: otherwise $6\mid\sigma(n)$, impossible since $3\mid n$ and $\gcd(n,\sigma(n))=1$. Five is exceptional. If it is the only exception, the index is at most $(5/4)M_1<2$ with the Mersenne bound in those notes. If there are exactly two exceptions, the [two-exception calculation](omega_three_two_exceptions.md) excludes the case even without restrictions on the two odd parts.

Suppose there are three exceptional bases $5,p,q$ with $7\le p<q$. All three local divisor sums have prime odd part. All other factors of $n$ are distinct Mersenne primes with exponent one. At an odd exponent a prime odd part permits only exponents 1 and 3. Indeed, if an odd prime $l$ divides the even length, the geometric sum contains both odd factors $G_l(p)$ and $(p^l+1)/(p+1)$ as a product, each greater than one. If eight divides the length then both $p^2+1$ and $p^4+1$ supply nontrivial odd parts. At an even exponent the entire sum is odd, so a composite length is impossible. The checker tests exponents $1,2,3,4,6,10,12$ separately, and covers all remaining possible exponents by the interval starting at 16. The omitted even exponents 8 and 14 have composite lengths. At fixed exponents partial trial division of the odd part safely keeps additional boxes; divisibility by three or five always rules out the exponent.

Put $K=31$. All Mersenne primes $t=2^j-1$ with $j\le K$ are found by trial division. The product of index factors at all larger such primes is at most $1/(1-2^{-K})$, using the sum of all possible successor reciprocals above the cutoff. First maximize the Mersenne contribution over its whole pool, the contribution at five by $5/4$, and both other contributions by $p/(p-1)$. This decreasing upper bound falls below two at $p=223$.

For each earlier prime $p$, exponent boxes at five and $p$, and subset of the eligible small Mersennes, let $m$ be the product at minimum exponents, including three. Compute lower and upper index bounds $L,U$ before adjoining $q$, with the upper bound allowing all larger Mersennes. Omit Mersenne bases that already divide a fixed local divisor sum. Every possible completion satisfies
\[
 L(1+1/q)\le 2+2/n\le 2+2/(mq),\qquad 2<Uq/(q-1).
\]
For $L\ge2$ the first inequality is impossible because $m>1$. An upper bound $U(p+2)/(p+1)\le2$ rules out every $q\ge p+2$. In every other visited prefix the exact bounds verify $U<2$. Thus
\[
 (L-2/m)/(2-L)\le q<2/(2-U).
\]
Enumerate primes in this interval, excluding bases already used and conflicts with known divisor sums. For each surviving prime and its exponent box with minimum power $h$, the new upper index is at most two or the new lower index exceeds $2+2/(mh)$. This covers arbitrarily many omitted Mersenne factors and all larger exponents in an open box.

The [last checker](omega_three_once.py) visits 77,120 prefixes, 1,408 prime completions (counting across prefixes), and 4,436 final exponent boxes, with zero unresolved. The greatest computed integer upper endpoint for $q$ is 5,627. An independent replay using proven primality of local odd parts, and direct checks of the bounds' endpoint inequalities, gave the same exclusion. From the repository root the four required replays are

~~~sh
python3 research/erdos470/omega_three_branch.py
python3 research/erdos470/omega_three_nine.py
python3 research/erdos470/omega_three_two_exceptions.py
python3 research/erdos470/omega_three_once.py
~~~

What escapes is explicit: odd excess two with four or more odd factors of $n+1$, and every other possible excess. The count alone supplies no odd weird number. For at most four *distinct* odd primes in $n+1$ and least prime of $n$ at least 11, the [successor-support bound](rough_four_successors.md) also forces a nontrivial contribution from even exponents.

A later four-exception traversal strengthens the lower bound on the odd factor count from four to five. [New theorem and replays](excess_two_four_complete.md)
