# Searching the excess gap above 315 and 1155

Let \(m\) be 315 or 1155, with \(\sigma(m)=2m-6\). Let \(n=m\prod_{i=1}^k p_i\), where the distinct fresh primes are in increasing order. A witness would follow from

\[
 \sigma(m)<\sigma(n)-2n<p_1.
\]

Every divisor of \(n\) smaller than \(p_1\) divides \(m\), so those divisors have total at most \(\sigma(m)\). All other proper divisors exceed the target. Complementing a subset of proper divisors shows that failure to represent this positive excess is equivalent to weirdness.

## Exact enumeration

Write \(A=\sigma(m)/6\). The scaled numerator and denominator at a prefix are \(F=A\prod(p_i+1)\) and \(G=(A+1)\prod p_i\). The final scaled excess \(h=F-G\) must be odd because \(\sigma(n)\) is divisible by four and \(n\) is odd. Its required range is \([A+1,\lfloor(p_1-1)/6\rfloor]\).

An intermediate prefix containing at least one fresh prime must be deficient. If it were nondeficient, adjoining another prime would yield excess at least the prefix divisor sum, which exceeds \(p_1\). At a deficient prefix with \(r\) slots left, any possible next prime \(p\) satisfies \((p+1)(G-F)<rG\). Indeed the product of the remaining reciprocal index factors is at least \(1-r/(p+1)\), and is strictly less than \(F/G\) when the completion is abundant. Within that bound, the product of the index factors of the smallest \(r\) available primes beginning at \(p\) gives a stronger upper bound. This bound decreases as \(p\) increases.

When only the last prime \(q\) is unknown, the excess equation is \(h=F-(G-F)q\). The checker starts at the largest integral \(q\) with \(h\ge A+1\) and decreases \(q\) while the excess remains in the range and \(q\) exceeds the last selected prime. Exhausting even the integral candidates suffices when no odd \(h\) survives.

| Anchor | Fresh primes | Nodes visited | Largest intermediate prime cap |
| --- | ---: | ---: | ---: |
| 315 | 7 | 455,208 | 1,112 |
| 315 | 8 | 651,053,283 | 7,088 |
| 1155 | 7 | 638,058,688 | 4,423 |

No integral completion with odd \(h\) survived any of these searches. For both anchors, the bound on the first prime with at most six slots lies below the smallest prime greater than \(\sigma(m)\), so those cases are excluded directly. The checker uses exact integer arithmetic and fails if the intermediate prime table is too short. Products use at most eight prime or successor factors of at most 10,001 plus a coefficient of at most \(8\cdot385\), so 128-bit unsigned arithmetic suffices. The enumeration concerns squarefree fresh factors.

Run from the repository root with a C++ compiler that supports `__uint128_t`.

```sh
c++ -std=c++20 -O3 research/erdos470/anchor_gap.cpp -o /tmp/erdos470-anchor-gap
/tmp/erdos470-anchor-gap
```

For larger searches one can group the possible \(h\) by \(d=\gcd(h,A+1)\). The normalized equation gives \(\gcd(h,A)=1\), and every fresh prime must satisfy \(\gcd(p_i+1,A+1)\mid d\). Using these residue restrictions in the upper bound reduces the number of prefixes. The smallest possible odd target, \(h=A+1\), still allows all residues.

## Virtual factors that preserve the divisor sum

Suppose \(p^a\) exactly divides a true base \(m\). A virtual factor \(x\) multiplies its virtual divisor sum by \(x+1\) and multiplies the integer by \(x\). The choice \(x=p^{a+1}\) preserves the actual divisor sum because \(\sigma(p^{2a+1})=\sigma(p^a)(p^{a+1}+1)\).

There is also exact cancellation between a virtual factor \(p^b\) with \(1\le b\le a\) and a virtual factor \(qr\) with fresh distinct primes \(q,r\). Set \(B=\sigma(p^{a+b})\) and \(C=p^b\sigma(p^{a-b})\). The virtual factor \(p^b\) yields local divisor sum \(B+C\), whereas the true sum is \(B\). The virtual pair yields the same result as actual factoring precisely when \(B(q+r)=C(qr+1)\), or

\[
 (Cq-B)(Cr-B)=B^2-C^2.
\]

The right side admits an explicit factorization since \(B+C=(p^b+1)\sigma(p^a)\) and \(B-C=(p^{a+1}+1)\sigma(p^{b-1})\). Examples with \(a=b=1\) are \((p,q,r)=(3,5,31),(3,7,11),(5,7,53),(7,11,31),(23,31,107)\). The choices \((p,a,b,q,r)=(3,3,3,79,83)\) and \((3,5,3,31,293)\) also satisfy the identity. A targeted search from these examples found no low-excess completion.

If both primes \(p,q\) already divide the base, a single virtual factor \(p^bq^c\) cannot preserve its actual divisor sum. Write \(p^a,q^d\) for their exact base powers. Each local ratio has the form \(\sigma(p^{a+b})/\sigma(p^a)=p^b+\sigma(p^{b-1})/\sigma(p^a)\). If \(b>a+1\) or \(c>d+1\), the product of the local ratios already exceeds \(p^bq^c+1\). Otherwise, reducing the supposed identity modulo \(q^c\) gives \(q^c\mid\sigma(p^{b-1})\), and reducing modulo \(p^b\) gives \(p^b\mid\sigma(q^{c-1})\). Multiplying the bounds contradicts \(\sigma(p^{b-1})\sigma(q^{c-1})<p^bq^c\) for odd primes.

## Seven fresh primes with arbitrary exponents above the 315 gap

Put \(n=315k\) and suppose \(624<e(n)<p\) where \(p\) is the least prime of \(k\). All the fresh primes are at least 631. The target becomes
\[
 105\le 104\sigma(k)-105k\le \lfloor(p-1)/6\rfloor.
\]
Six prime supports cannot reach abundance even at infinite exponents. For seven supports, let \(U/V\) be the product of \(r/(r-1)\) for the six smallest permitted primes. It is strictly below \(105/104\). For the largest prime \(q\), abundance requires \((U/V) q/(q-1)>105/104\), hence \(q\le3735\). At an actual six-prime prefix write \(M=\prod r,S=\prod(r+1),V'=\prod(r-1)\). Use \(M/V'\) as the sharper saturated bound. The exponent-one value on the seven-prime tuple must satisfy \(104S(q+1)-105Mq\le\lfloor(p-1)/6\rfloor\), since a positive excess only grows when an exponent increases. These two endpoints leave a finite interval of possible \(q\).

For each surviving tuple, a box records the minimum exponents and the primes whose exponents can still grow. Freeze an exponent at its minimum or increment the minimum; both branches partition the box. A saturated index at most \(105/104\) cannot reach the target. Once \(E=104\sigma(k)-105k\) is nonnegative, raising an exponent at \(r^a\parallel k\) replaces it by \(rE+104\sigma(k/r^a)\), already above the target range. Thus only the minimum itself needs testing there. In a hypothetical infinite branch, some free exponent would tend to infinity and the growing exponents and finite ones have a mixed limiting ratio. The largest growing prime cannot divide 105, the fixed core, or any growing prime's predecessor. The limiting ratio is consequently unequal to \(105/104\). A limit above the threshold makes the minimum excess eventually too large; a limit below it makes the upper bound eventually too small (the split order always attends to the smallest next prime power). The finite completed traversal also directly establishes exhaustion. [Saturation identity](SaturatedIndex.lean)

The run finished 440,512 six-prime prefixes, 822,770 seven-prime tuples, and 43,235,510 exponent boxes, with zero open branches and zero witnesses. This is an ordinary integer computation for this gap, extending the earlier exponent-one result. Run `python3 anchor630.py`; `--first 631` tests one disjoint sector. [Checker](anchor630.py)
