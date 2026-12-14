# Adding two unrestricted prime powers at small excess

Let an odd deficient base have value \(m\), divisor sum \(s\) and deficiency \(D=2m-s\). Fix \(0<e<s\). There is a finite search for **all** completions \(n=mp^bq^a\) at excess \(e\), with distinct fresh odd primes \(p<q\) and arbitrary positive exponents. The implementation in [two_prime_powers.py](two_prime_powers.py) handles several excesses together.

Write \(P=p^b\), \(Q=q^a\). Since \((p/(p-1))^2>2m/s\) is necessary, the smaller prime satisfies

\[
 p\le \left\lfloor(2m+\sqrt{2ms})/D\right\rfloor .
\]

For the base \(mP\) put \(S=s(pP-1)/(p-1)\) and \(d=2mP-S\). If \(d\le0\), adjoining \(q\) already gives excess at least \(S>e\), and all larger exponents of either prime exceed the target. Otherwise exponent one requires \(q=(S-e)/d\). At exponent two or higher one must have

\[
 S/d < q < S/d+1,\qquad
 (2mP-dq)Q=S+e(q-1).
\]

Indeed, the excess at exponent one is \(S-dq\), and each exponent step multiplies the old excess by \(q\) and adds \(S\). An initial nonnegative excess would already exceed the target at the second step. The displayed equality follows by multiplying the original divisor-sum equation by \(q-1\), and gives the strict upper bound on \(q\).

To finish all \(b\), write \(H=Dp-2m\). This is nonzero since \(p\nmid2m\), and \((p-1)d=HP+s\). If \(H<0\), positive deficiency eventually ends. If \(H>0\), the ratios \(S/d\) and \((S-e)/d\) increase to \(sp/H\) from below. Set \(q_*=\lceil sp/H\rceil\). Once \((S-e)/d>q_*-1\), no integer can meet the exponent-one condition, and only \(q=q_*\) can meet the higher-exponent condition at any subsequent \(b\).

For this remaining pair of primes set \(K=spq-2m(p-1)(q-1)\), \(c=e(p-1)(q-1)-s\). Positive excess requires \(K>0\). The exact equation is

\[
 KPQ=spP+sqQ+c.
\]

Enumerate powers \(P\) until \(KP>2sq\), solving for \(Q\) by exact division. For all larger powers, rearrangement gives \(KQ\le2(sp+\max(c,0))\). Enumerate those finitely many powers \(Q\) and solve for \(P\).

For odd \(3\le m\le3{,}000{,}001\), the checker examined all positive excesses through 32 satisfying \(e<s\). It discarded excesses already represented by divisors of the base or incompatible with \(\gcd(2m,s)\). There were 1,374,436 eligible bases and 48 exact completions. Every completion had a representation of its excess by distinct proper divisors. Repeating the same calculation for \(m=y^2\), odd \(3\le y\le1{,}000{,}001\), gave 438,003 eligible bases and no exact completions after the preliminary filters. Independent brute force on odd bases through 601, primes below 100 and exponents through five reproduced all 22 matching tuples before the representability and gcd filters. These enumerations used Python integer arithmetic and FLINT primality tests.

## Searching without an excess bound

The [primitive checker](two_prime_primitive.py) drops the excess bound by requiring each proper divisor of a candidate to be deficient. A least odd weird number has this property. It is sufficient to check the divisors obtained by removing a single prime, since the abundancy index is increasing under divisibility. The search uses Fang's published exclusion through \(10^{21}\).

For fixed \(P=p^b\), write \(S_0,d_0\) for the sum and deficiency at \(mP/p\). For exponent one at \(q\), primitivity requires \(S_0/d_0<q<S/d\). In long ranges the checker constructs a central interval \([C,T-C]\) of subset sums of the proper divisors of \(mP\), where \(T=S-mP\). It removes every \(q\) for which \(S-dq\) is in this interval or in its translate by \(mP\). All the divisors used for either representation are proper divisors of the completed number. At higher exponents the one possible prime lies strictly between \(S/d\) and \(S/d+1\), and only the first exponent that reaches nondeficiency can be primitive. The [Lean lemma](PrimePowerCompletion.lean) gives the prime-power identity and the interval for any prescribed excess below \(S\). In a primitive completion the last excess is below \(S\), since the previous exponent was deficient and the new excess equals \(S\) plus \(q\) times the previous excess.

As before, for \(H>0\) the upper endpoint stabilizes. Once \(S_0/d_0>q_*-1\), every prime below \(q_*\) already produces a nondeficient proper divisor at exponent one with \(P/p\). For \(q=q_*\), nondeficiency is equivalent to \((KP-sq)Q\ge spP-s\). Any finite solution also satisfies \(KQ>sp\). Take the smallest power \(Q_*\) of \(q\) with this property. When \((KQ_*-sp)(P/p)\ge sqQ_*-s\), the divisor \(m(P/p)Q_*\) is already nondeficient, so all later candidates can be discarded. This gives finite loops in both exponents without an assumed cap.

Both full runs completed. For ordinary bases through 3,000,001 the checker discharged 449 prime ranges by intervals and checked 9,359 large primitive candidates individually. For square bases with roots through 1,000,001 it discharged 17,005 ranges and checked 62,924 large primitive candidates individually. Every individual candidate had a subset representation of its excess. A separate brute-force enumeration removing the size cutoff reproduced all 461 primitive tuples for odd bases through 349, primes below 75, and exponents through four with interval pruning disabled.

For a fixed exponent on the smaller completing prime, the exponent-one
search now combines both divisor layers at the final prime. Suppose the
proper divisors of the prefix $b$ represent $[L,R]$. Write $s=σ(b)$ and
$d=2b-s$. At an odd prime $q$ coprime to $b$, the excess is $s-dq$.
The base-layer interval can be shifted by $o=0$ or $o=b$. A fixed
coefficient $j$ furnished by the proper divisors of $b$ gives the
attainable sums $[L+o+jq,R+o+jq]$. For $q≤R-L+1$, all the shifts
by $L≤j≤R$ touch or overlap, and their union is
$[L+o+Lq,R+o+Rq]$. The base and scaled divisors are disjoint since
$q$ is coprime to $b$, and all are proper in $bq$.

Each of these intervals yields two linear inequalities in $q$.
The implementation removes the resulting integral range before
enumerating the remaining primes. An independent subset-sum bitset
checked all eight additional prime candidates removed on deficient
odd bases up to 180,001 with final-prime cap 5,000 and a range at least
243 integers long. The interval decomposition and sum construction are
also checked in Lean. [Lean argument](DivisorIntervals.lean)
