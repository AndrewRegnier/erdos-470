# Odd squarefree numbers with at most eight prime factors

Using Fang's exclusion through \(10^{21}\), the accompanying exact integer computation rules out an odd squarefree weird number with at most eight prime factors. Run `python3 squarefree.py` with assertions enabled. This is a partial result for Erdős 470 and has not been checked in Lean. [Fang](https://arxiv.org/abs/2207.12906)

## Which candidates have to be checked?

Choose the least counterexample in this class. Every proper divisor must be deficient. Indeed, any abundant proper divisor would either be a smaller counterexample or be pseudoperfect. A perfect or pseudoperfect divisor makes every multiple pseudoperfect by scaling its representation. The numbers 1 and odd primes are deficient.

Write a prefix product as \(m\), its divisor sum as \(s\), and its deficiency as \(D=2m-s>0\). If the next prime is \(p\) and there are \(r\) primes left including \(p\), abundance requires \(s(p+1)^r>2mp^r\). The ratio decreases with \(p\), giving a finite endpoint. For any strict prefix \(mp\), deficiency requires \(Dp>s\).

For the last two primes \(p<q\), abundance requires
\[
 q<\frac{s(p+1)}{Dp-s},\qquad Dp^2<2sp+s .
\]
Consequently \(p<2s/D+1\). The checker uses a slightly larger integer endpoint. The rational upper bound on \(mpq\) as a function of \(p\) is convex for \(p>s/D\), since \(p(p+1)/(p-t)=p+t+1+t(t+1)/(p-t)\) with \(t=s/D\). If both endpoint bounds have floor at most \(10^{21}\), Fang covers every integer in the range. Keeping a larger range than necessary is harmless.

## Certifying a whole interval of primes

Let \(y_1=1<\cdots<y_k\) be the proper divisors of \(m\), \(S=s-m\) their sum, and \(B=\max_i(y_i-\sum_{j<i} y_j)\). For each remaining prefix, the checker exhibits an \(L\) for which their subset sums cover \([L,S-L]\) and every positive multiple of six below \(L\). It verifies small sums with a bitset. If subset sums of elements of total weight \(T\) cover \([L,T-L]\), adjoining a positive weight \(w\le T-2L+1\) preserves coverage of the enlarged interval. The old interval and its translate touch or overlap.

The proper divisors of \(mp\) consist of the old proper divisors, \(m\), and all \(py_i\). Let \(W=S-2L+1\). There are two sufficient tests for extending coverage.

- If \(Bp\le W\), insert all \(py_i\) in order. The definition of \(B\) checks each insertion. Then insert \(m\) if \(m\le (1+p)S-2L+1\).
- If \(p\le W\), insert \(p\) first, then insert \(m\) if \(m\le W+p\). Insert the remaining \(py_i\) if \(Bp\le W+m\).

The resulting proper divisors of \(mp\) have total \(S'=Sp+s\) and their subset sums cover \([L,S'-L]\). Their sorted insertion deficits are again at most \(B\). In the exhibited insertion order the original deficits are at most \(B\), and each new weight is at most the weight already present. Sorting can only improve this bound, by swapping adjacent inverted pairs.

Write \(D'=Dp-s\). For each possible \(q\) the checker verifies \(Bq\le S'-2L+1\) using the upper bound on \(q\) at the left endpoint of the interval for \(p\). This works because \(s(p+1)/(Dp-s)\) decreases and \(S'\) increases. Starting with the proper divisors of \(mp\), insert their \(q\)-multiples in sorted order within that second group. This covers \([L,(1+q)S'-L]\) using distinct proper divisors of \(mpq\).

The excess \(e=\sigma(mpq)-2mpq=2S'-D'(q-1)\) is positive and less than \(2S'\), hence below the top of this interval. The checker verifies \(6\mid\gcd(2m,s)\), so \(6\mid e\). If \(e<L\), the small-sum check already represents it. In either case the complementary proper divisors sum to \(mpq\), excluding weirdness.

For eight prime factors the checker visits 44,088 six-prime prefixes. Exactly 11,049 require interval certificates. For each smaller number of prime factors the numerical upper bounds alone suffice.

## Allowing the largest prime to repeat

The companion checker `largest_prime_power.py` allows an arbitrary exponent on the largest prime. The other primes still occur once, with at most eight distinct primes overall. Prime powers alone are deficient for odd primes.

Write the last two prime factors as \(p<q\), set \(M=mp\), \(Z=\sigma(M)\), and \(D'=2M-Z\). If \(Mq^j\) is the least weird number in this class and \(j\ge2\), then \(Mq\) is deficient. The limiting abundancy as the exponent grows must exceed 2. These bounds put the integer \(q\) strictly between \(Z/D'\) and \(Z/D'+1\). Also \((1+1/p)q/(q-1)\le(p+2)/p\) since \(q\ge p+2\). This gives \(p<2s/D\). At earlier stages a safe upper factor for \(r\) remaining primes is \((1+1/p)^{r-1}p/(p-1)\).

Set \(g=2M-D'q>0\). Then
\[
 (q-1)(\sigma(Mq^j)-2Mq^j)=gq^j-Z.
\]
Only the first nondeficient exponent can be a least weird example. Its prime power is at most \(qZ\). The checker uses that upper bound for discarding small candidates.

Write \(T=Z-M\). Suppose the proper divisors of \(M\) cover \([L,T-L]\) with insertion bound \(B\), as in the squarefree argument. If \(Bq\le T-2L+1\) and \(M\le(1+q)T-2L+1\), the interval property persists for every power of \(q\). Indeed, the proper divisors at step \(j\) consist of those at step \(j-1\), the additional divisors \(q^j y_i\) for proper divisors \(y_i\) of \(M\), and \(Mq^{j-1}\). The preceding total is at least \(q^{j-1}T\). Thus the two inequalities verify insertion of the scaled proper divisors and then of the last divisor, at every step. The sorted insertion bound at step zero suffices. Small positive excesses are covered by the same divisibility-by-six check. For excess at least \(L\), the distance to the upper endpoint is sufficient because the number itself is at least \(L\).

The checker certifies 41,723 prime ranges and tests the remaining possibilities directly. Its direct checks include composite integers for the possible final prime. Every prime candidate is covered. Run both scripts to cover both exponent one and higher exponents.

## An unconditional bound counting prime factors with multiplicity

The independent checker `omega_eight.py` allows repeated factors anywhere and verifies that the sum of all prime exponents must exceed eight in any odd weird number. This computation uses exact trial division, subset sums, and interval certificates throughout. Run `python3 omega_eight.py` with assertions enabled. It works independently of Fang's bound.

Let the factors be ordered with repetitions allowed. A least counterexample has deficient proper divisors as above. Appending a repeated prime contributes an abundancy factor at most \(1+1/p\), so the bound for pruning earlier prefixes still applies. The program uses the exact finite geometric sum to update the divisor sum. For the last two positions it considers all possibilities.

- If the next prime already divides the prefix, it must equal the last prefix prime. After this fixed extension the last prime is either the same again or is fresh.
- If a fresh prime \(p\) occurs twice at the end, deficiency of \(mp\) and abundance of \(mp^2\) give \(0<Dp-s<s/p\). Since \(p>s/D\), this forces \(p=\lfloor s/D\rfloor+1\).
- Two distinct fresh primes use the interval argument above. When an interval certificate only handles part of a range, the checker enumerates the remaining primes and tests their subset sums. For small excesses it checks the actual attainable values below \(L\); here the necessary stride is \(\gcd(2m,s)\). An explicitly tested zero excess also excludes weirdness, since the number is perfect.

At the end of the run, 50,652 prefixes have been visited. The checker records 48,943 certificates for ranges of the penultimate prime, 74,492 for ranges of the final prime, and 2,608 direct checks. The cases with at most two prime factors are deficient since \((1+1/3)^2<2\).
