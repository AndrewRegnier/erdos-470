# A common divisor of the shifted divisor-sum primes

Let $n$ be odd, $\sigma(n)=2n+3$, and let $d$ divide $s-1$ for every prime $s\mid\sigma(n)$. Then **$d\mid4$**.

Indeed $\sigma(n)$ and each local sum $G_{a+1}(p)$ at $p^a\parallel n$ are $1\pmod d$ by their prime factorizations. A prime dividing both $n$ and $d$ would divide $\sigma(n)-1-2n=2$, and $n$ is odd. Thus $n$ is coprime to $d$. Reducing $(p-1)G_{a+1}(p)=p^{a+1}-1$ modulo $d$ and cancelling $p$ gives $p^a=1\pmod d$. Multiplying yields $n=1\pmod d$, so $1=2n+3=5\pmod d$.

The implication from the local sums to $n=1\pmod d$ works for arbitrary $n$ coprime to $d$. At positive excess $e$, a common prime of $n$ and $d$ must divide $e-1$. When $n$ is coprime to $d$, we obtain $d\mid e+1$. These distinct conditions matter for applying the argument at other excesses.

## Two divisor-sum primes

Suppose $\sigma(n)=q^A r^B$, primes $q<r$ and $A,B>0$. Then $\gcd(q-1,r-1)\mid4$. At each odd geometric length $m$, a primitive divisor for every $k>1$ dividing $m$ gives a support prime of order $k$. If $m=\ell^2$, the primes of orders $\ell$ and $\ell^2$ would both equal 1 modulo $\ell$. Thus all lengths are prime. A mixed sum of length $\ell$ cannot have both primes of order $\ell$ either. By the prime-length order and valuation rule it is necessarily
\[
                G_q(p)=q r^b,\quad p\equiv1\pmod q,\quad r\equiv1\pmod q.
\]
Every other sum is a pure power of one prime. The ramified bases alone have reciprocal mass at most $1/(2q+1)+1/[q(r-1)]<1/2$. Consequently an abundant candidate must have a pure coordinate. This closes the all-mixed child at **every** smaller prime, superseding the bounded traversal. [Order and spacing proofs](mixed_lengths.md) · [Earlier traversal](all_mixed_small.md)

For each fixed $q$ the full contribution to $A$ from pure $q$ powers is effectively bounded by the fixed-support theorem. The number of mixed bases is also effectively bounded in $q$ alone: apply the superelliptic exponent bound to $\Phi_q(p)=q r^b$, then use $p'>q r^b$ at a later mixed base to get $b'\ge(q-1)b+1$. Thus $A$ is effectively bounded before specifying $r$. The norm bound in two logarithmic arguments then bounds $B$ in terms of $q$. [Pure powers](fixed_sigma_support.md) · [Explicit instance at 5](fifth_cost_bound.md) · [Norm estimate](mixed_norm_cost.md)

## A product identity at the smaller prime

When a mixed local occurs, write $P$ for the product of the distinct bases of the pure $q$ local sums, with empty product one. Then
\[
                      3P+2\equiv0\pmod q .
\]
In fact $r=1\pmod q$. At a pure $r$ base, $G_m(p)=1\pmod q$ implies $p^{m-1}=1\pmod q$, by multiplying the geometric sum by $p-1$ and cancelling $p$. At a mixed base $p=1\pmod q$, the full power is also one. At a pure $q$ base, $p^m=1\pmod q$, hence the full power $p^{m-1}$ is $p^{-1}\pmod q$. Multiplying gives $Pn=1\pmod q$, and $q\mid 2n+3$ gives the claim. The same reasoning applies whenever $r=1\pmod q$, including when there are no mixed sums.

In particular if $q\ne5$ then **some pure $q$ local sum must occur**, regardless of whether any mixed sum occurs. In their absence all occurrences of $q$ would be mixed, giving $q\mid5$ by the empty product. Thus ruling out $q$ as a pure prime-power repunit at all admissible bases eliminates its entire sector. This is decisive at $q=7,11,29$: the admissible prime lengths divide $q-1$; for $q=7$ the only length is 3 and the only positive base giving 7 is 2 (the proper-power exception at length 3 has composite base 18); for $q=11$ length 5 gives $G_5(p)=1\pmod4$ against $11^j=3\pmod4$; for $q=29$ length 7 gives $G_7(p)=1\pmod3$ against $29^j=2\pmod3$. The last two use oddness of $j$ from the square-repunit theorem for bases $p\ge5$. [Published repunit theorems](https://doi.org/10.7146/math.scand.a-15038)

The one-sided hypothesis for a mixed sum also has a short standalone test: all bases making up $P$ have odd order modulo $q$. Therefore $-2/3\pmod q$ must have odd multiplicative order if a mixed local sum occurs. This test is independent of both global multiplicities.

## A mixed sum forces an exceptional perfect-power repunit

Suppose $q>5$ and a mixed local sum occurs. At least one pure $q$ sum then has cost **greater than one**. Otherwise every base counted in $P$ satisfies $G_m(p)=q$, whence $p\mid q-1$. The bases are distinct odd primes, so $2P\mid q-1$. But $q\mid3P+2$ and $0<3P+2<2q$, giving $q=3P+2$. Reducing this equality modulo $P$ and using $P\mid q-1$ gives $P\mid1$. Then $q=5$, a contradiction.

In particular the mixed child for every $q>5$ requires a solution of the Nagell–Ljunggren equation at an odd prime base $p\ge5$, odd prime length $m$, and pure prime-power value $q^j$ with $j\ge3$. All three classical solutions fail these hypotheses. The theorem gives a necessary condition without assuming the conjecture or asserting that its other solutions are known.

If every pure local cost is one and $q>5$, the two-prime case is consequently entirely unmixed. Every base then gives an odd prime-length repunit representation of either $q$ or $r$. Moreover an odd abundant integer coprime to 3 needs at least seven distinct bases: even the six largest available saturated ratios, at $5,7,11,13,17,19$, have product less than two. Therefore one of $q,r$ would have **at least four distinct odd prime-base representations** as repunits of odd prime length. This gives an exhaustive split of the remaining rank-two problem between a proper perfect power and a prime with at least four such representations.
