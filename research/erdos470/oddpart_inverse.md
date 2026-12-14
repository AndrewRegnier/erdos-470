# Inverting the odd part of the successor at excess two

If an odd integer \(n\) satisfies \(\sigma(n)=2(n+1)\), then \(\operatorname{oddpart}(n+1)>10^7\). The exact replay proves this lower bound. More generally, the same method gives a finite exhaustive search for any prescribed positive odd part \(t\), allowing arbitrary prime powers and unrestricted support in the input. [Replay](oddpart_inverse.py)

## Bounded local candidates

Put \(t=\operatorname{oddpart}(n+1)=\operatorname{oddpart}(\sigma(n))\). Every exact prime power \(p^a\parallel n\) contributes the factor \(c=\operatorname{oddpart}(\sigma(p^a))\) to the product \(t\). Also \(p\nmid t\), since \(\gcd(n,n+1)=1\).

For every Mersenne prime \(q=2^j-1\) dividing \(n\), the equation \(n+1=t2^B\) gives \(t\equiv2^{-B}\pmod q\). The order of \(2\) is \(j\), so the least positive residue belongs to \(\{2^r:0\le r<j\}\). If \(t>1\), then \(q<t\). Indeed, \(q>t\) would make odd \(t>1\) a power of two, and \(q=t\) would give residue zero. In particular, the exponent-one Mersenne factors form a finite pool.

If \(a\ge2\), then \(p^a<c^3\) and \(p^2<2c\). For even \(a\), \(c=\sigma(p^a)>p^a\). For odd \(a=2j-1\) with \(j\ge2\), write
\[
\sigma(p^a)=(p+1)H_j(p^2),\qquad H_j(x)=1+x+\cdots+x^{j-1}.
\]
For \(x=p^2\equiv1\pmod8\), \(\nu_2(H_j(x))=\nu_2(j)\). To see this, repeatedly factor \(H_{2d}(x)=(1+x^d)H_d(x)\), with the first factor exactly twice an odd number, until the remaining number of terms is odd. It follows that \(c>p^{a-1}/j\). Since \(p^{2a-3}\ge p^{3(j-1)}\ge j^3\) and \(p^{a-3}=p^{2j-4}\ge j/2\), these inequalities give both bounds. Thus to check \(t\le T\), it suffices to precompute all local candidates with \(p\le\sqrt{2T}\), \(p^a\le T^3\), and \(c\le T\). For an individual \(t\) keep only those with \(c\mid t\).

For \(t=1\), the bounds force every factor to be an exponent-one Mersenne prime. The index then satisfies \(n/\sigma(n)=\prod(1-2^{-j})\ge1-\sum 2^{-j}>1/2\) for distinct \(j\ge2\), ruling out the target.

## Exponent-one primes outside the bounded pool

Include exponent-one primes \(p\le127\) in the bounded pool whenever \(\operatorname{oddpart}(p+1)\mid t\) and \(p\nmid t\). Group all bounded candidates by base and select at most one power from each group. If the selected powers consume a product of local odd parts \(t/R\), at most \(k=\Omega(R)\) exceptional exponent-one primes remain outside the pool, where \(\Omega\) counts prime factors with multiplicity. In any bounded-pool branch, their total index contribution is at most \((130/129)^k\), since each of their bases is an odd integer greater than 127. The upper index for the remaining bounded groups takes the largest local index in each group, while allowing all groups simultaneously. The same upper bound screens the full pool before its choices are traversed.

Every proper divisor of a solution is deficient. An odd prime power has index less than two, so a solution has at least two prime factors. For any \(p^a\parallel n\), the identity \(\sigma(n)=p\sigma(n/p)+\sigma(n/p^a)\) implies that a nondeficient \(n/p\) would force excess at least \(\sigma(n/p^a)>2\). Any proper divisor divides some \(n/p\), and the index is nondecreasing under divisibility. Thus a nondeficient prefix can yield a solution only when it is itself an exact completion.

After the bounded choices, let \(m\) be the prefix, \(S=\sigma(m)\), and \(D=2m-S>0\). If a completion has one more prime \(q\), then \(q=(S-2)/D\). The replay tests this value directly, including the condition \(\operatorname{oddpart}(q+1)=R\). If there are at least two more primes and \(q\) is the least, then \(mq\) is a proper divisor, so \(q>S/D\). Their combined indices are at most \((1+1/q)^k<(1-1/q)^{-k}\). The inequality \((1-1/q)^k\ge1-k/q\) and abundance imply
\[
q<\frac{2km}{D}.
\]
Within these two strict bounds, enumerate only \(q=c2^b-1\) for proper divisors \(c>1\) of \(R\) and integers \(b\ge1\). Test primality and reject bases already chosen or dividing \(t\). Each recursive step divides \(R\) by \(c>1\) and increases the least permitted prime, so this part has finite branching and depth at most \(\Omega(t)\).

## Results and reproduction

The scan through \(10^7\) tested 5,000,000 odd parts. The full-pool index bound excluded 4,980,667. The remaining 19,333 took 146,343 bounded-factor nodes and 474 large-prime nodes, with no solutions. An additional run through \(10^6\) moved the exponent-one split from 127 to 47 and also found no solutions. The computation uses exact arithmetic, trial division, and Lucas–Lehmer checks for the Mersenne pool. It does not use support-count or missing-prime exclusions.

```sh
python3 research/erdos470/oddpart_inverse.py --t 9999999
python3 research/erdos470/oddpart_inverse.py --through 10000000
```
