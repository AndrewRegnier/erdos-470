# The denominator of the abundancy index

Let \(n\) be a least odd weird number, \(e=\sigma(n)-2n\), \(g=\gcd(n,e)=\gcd(n,\sigma(n))\), and \(k=n/g\). Every proper divisor of \(n\) is deficient, as shown in `PrimitiveReduction.lean`. The following bound on the reduced denominator \(k\) works for unrestricted exponents. If \(P=p^{a+1}\) is the exact power of a prime in \(n=mP\), then
\[
 e=\sigma(m)+p\bigl(\sigma(n/p)-2n/p\bigr)<\sigma(m)<2m.
\]
In particular \(e<n\). If \(e\mid n\), the singleton divisor \(e\) represents the excess and its complement represents \(n\), a contradiction. Hence \(e/g\ge2\). Combining the inequalities gives \(g<m\) and therefore \(P<k\). The proof is checked in `PrimitiveExcess.lean`.

## Finite search for squarefree candidates

Assume \(n\) is squarefree. Draw an edge from a prime factor \(p\) to each odd prime factor of \(p+1\) that also divides \(n\). Every edge strictly decreases. The primes without incoming edges are precisely those dividing \(k\), since \(\sigma(n)=\prod_{p\mid n}(p+1)\). The largest prime of \(n\) belongs to \(k\). If it were the only prime there, it would equal \(k\), contradicting the strict prime-power bound. Thus at least two primes divide \(k\).

For each odd squarefree \(k\) under the chosen bound, start with its primes and recursively collect the odd prime factors of their successors \(p+1\). Every allowable support for \(n\) is contained in that finite collection. The checker branches from largest to smallest, adding a prime only if an already included prime supplies its incoming edge. It stops at an abundant proper divisor, which rules out a primitive candidate on that branch. For a squarefree candidate, removing the largest prime maximizes the abundancy index among proper divisors. This gives a single test for deficiency of all proper divisors.

The search up to \(k=30{,}000{,}000\) gave 30,670 primitive abundant candidates. Each was certified pseudoperfect by a subset of its proper divisors summing to \(e\). This bound on \(k\) applies to a **primitive squarefree** candidate. A general weird multiple may have a smaller reduced denominator than its primitive divisor. The enumeration is in `squarefree_denominator.py` and is separate from the Lean proof of the prime-power bound.

The two-term shortcut uses \(h=e/g\). For coprime distinct \(u,v\) with \(uv\mid k\) and \(h\mid u+v\mid e\), put \(t=e/(u+v)\). Then \(t\mid g\), so \(tu,tv\) are divisors of \(n\); they are distinct and sum to \(e\). The checker uses an exact subset-sum search for every remaining candidate.

## A finite search with arbitrary exponents

For each prime power \(p^a\parallel n\), draw an edge from \(p\) to every prime divisor of \(n\) dividing \(\sigma(p^a)\). Every prime of a primitive candidate is reachable from a prime dividing \(k\). Otherwise let \(u\) be the product of the exact prime powers at all unreachable vertices and let \(v=n/u\). Then \(u>1\), \(u\) is a proper deficient divisor, and \(u\) is coprime to both \(k\) and \(\sigma(v)\). Since \(n\mid k\sigma(n)\), multiplicativity gives \(u\mid\sigma(u)\), contradicting \(u<\sigma(u)<2u\). The Lean lemma `incomingFactor` in `PrimitiveExcess.lean` verifies this last contradiction directly.

The search in `denominator_chains.py` starts with the primes of \(k\), tries every compatible exact power less than \(k\), and follows the edges supplied by the chosen divisor sums. The same prime-power bound gives \(hP<2k\) for every selected exact power \(P\), restricting the possible numerator \(2k+h\). Each surviving candidate is tested for primitive abundance and a subset summing to its excess.

Running `python3 denominator_chains.py 250000` certifies all 13,402 candidates. Of these, 1,241 have a two-divisor certificate and 12,161 passed the general subset-sum check. The largest tested integer was 14,278,863,754,421,749,834,444,098,998,811. Two independent runs agreed, and direct divisor-sum enumeration below two million agreed on all 142 overlapping candidates at \(k\le4095\). The enumeration is a computational result; the unrestricted graph-free divisibility lemma and prime-power bound were checked in Lean.
