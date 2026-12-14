# Primitive odd weird numbers with two large primes or a common exponent

The following computations use the exclusion of odd weird numbers through \(10^{21}\) due to Fang. In this note a primitive abundant number is abundant and all of its proper divisors are deficient. A least odd weird number must be primitive abundant. [Fang](https://arxiv.org/abs/2207.12906) · [Lean reduction](PrimitiveReduction.lean)

## Perfect powers with one prime left unrestricted

Suppose \(n=y^k q^b\), where \(k\ge2\), \(k\mid b\), \(y\) is odd, and \(q\) is a prime exceeding every prime factor of \(y\). For \(y\le100{,}000{,}001\) there is no primitive odd weird number of this form. The bounds on \(q,b,k\) in this computation are derived separately for each base. There is no assumed upper bound on those three variables. The case \(y=1\) is deficient.

Let \(A/B=\prod_{p\mid y}p/(p-1)\) and let \(l\) be the largest prime dividing \(y\). If \(y^2\) is already nondeficient or \((A/B)(l+2)/(l+1)\le2\), there is no candidate. The first sieve left 349,217 roots. For each of these, write \(m=y^k\), \(s=\sigma(m)\), and \(d=2m-s\). If \(d\le0\), all larger \(k\) can be discarded. Otherwise, because \(b\ge2\) and \(n\) is primitive, its excess is strictly between 0 and \(s\). The prime-power identity puts \(q\) strictly between \(s/d\) and \(1+s/d\). At that prime the first exponent reaching nondeficiency is the least \(b\) satisfying \((2m-dq)q^b\ge s\). [Lean identity](PrimePowerCompletion.lean)

If \(A>2B\), the base eventually exceeds index two and the loop in \(k\) terminates. Equality is impossible because the largest prime dividing \(y\) divides \(A\) and does not divide \(2B\). If \(A<2B\), then \(s/d\) increases to \(A/(2B-A)\) from below. Put \(q_*=\lceil A/(2B-A)\rceil\). Once \(s/d>q_*-1\), only \(q_*\) is possible for any subsequent \(k\). If it is a fresh larger prime, the limiting index on adjoining this prime is strictly larger than two, since \(q_*<2B/(2B-A)\). Therefore some \(y^k q_*^k\) is nondeficient. It divides all candidates at subsequent \(k\), ending the search.

The complete run found 2,325 primitive abundant tuples for \(k=2\), seven for \(k=3\), and none for \(k\ge4\). There were 712 squares and five cubes above Fang's bound. All 717 had a subset representation of their excess. The exponent loop reached at most 33. Every row was reproduced by the preserved checker.

A related result about a fixed prime support is Theorem 2.3 of Chen, Elsholtz and Jiang. It states that distinct reciprocals of nontrivial integers on that support can have finite sum one exactly when \(A/B>2\). Consequently every abundant integer has a pseudoperfect power: choose a power divisible by all denominators and multiply the reciprocal identity by it. This result allows the exponents in the denominators to grow and does not give a representation in the original abundant integer. [Egyptian fractions with restrictions](https://doi.org/10.4064/aa154-2-1)

## Two larger prime factors

For \(n=m p^a q^b\), \(p<q\), require \(p\) to exceed the largest prime \(l\) of \(m\). An ordinary or square base can be discarded when \(\sigma(m)\ge2m\) or when \((\sigma(m)/m)((l+2)/(l+1))^2\le2\). The remaining bases first pass through the interval criterion proved for two fresh prime slots in the [six-prime note](six_distinct.md). The criterion itself is independent of the number of primes already in the base. Its lower bound for the first prime is \(\max(l+2,\lfloor\sigma(m)/(2m-\sigma(m))\rfloor+1)\), because \(mp\) must be deficient. After applying the criterion, bases with at most four primes use the separate six-prime exclusion. All other bases use the [two-prime primitive checker](two_prime_primitive.py).

For ordinary \(m\le100{,}000{,}001\), 27,966 bases survived the initial sieve. There were 24,691 certified interval boxes, 1,455 uses of the six-prime result, and 1,820 remaining bases. All 38,577 large primitive candidates requiring an individual test had a representation. In particular, after removing the complete powers of its two largest primes, a least odd weird number must still exceed 100,000,001.

For square bases \(m=y^2\) with odd \(y\le100{,}000{,}001\), the initial sieve retained 38,753 roots. There were 20,783 certified boxes and 5,999 uses of the six-prime result. The remaining 11,971 roots required 1,362,273 interval checks and 2,578,516 individual large primitive checks. Every individual candidate had a subset representation. The preserved C++ sieve independently reproduced all 38,753 input rows for this run.

The checks can be reproduced with C++17 and Python with python-flint installed. Select the same mode for both commands. The three modes are `ordinary`, `square` and `powers`.

~~~sh
c++ -O3 -std=c++17 research/erdos470/bounded_cofactors.cpp -o /tmp/erdos470-cofactors
/tmp/erdos470-cofactors 100000001 powers | python3 research/erdos470/bounded_cofactors.py powers
~~~
