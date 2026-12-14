# A sign-sensitive cutoff for the next support event

Consider an odd primitive nondeficient integer of rank \(r\), so every proper divisor has inverse index strictly greater than \(1/2\). At a partial factorization, let \(O\) be the set of opened primes with undecided powers, let \(u\) be the number of unseen primes, and form the inverse-index baseline \(\beta=A/B\). Use the exact inverse factors for fixed powers, \((p-1)/p\) for opened primes, and 1 for unseen primes. Take \(B\) as the product of the fixed divisor sums and the opened primes. At a nonterminal viable node \(2A\ne B\). With no opened primes, the fixed product is proper and deficient. Otherwise the largest opened prime divides \(B\) and cannot divide \(2A\).

For an odd prime and its actual power \(w=p^a\), the inverse factor is
\[
g_p(w)=\frac{w}{\sigma(w)}=\frac{p-1}{p}\left(1+\frac1{pw-1}\right).
\]
An opened coordinate therefore increases the baseline factor by exactly \(1/(p\sigma(w))\). An unseen coordinate lowers its baseline factor by \((w-1)/(pw-1)<1/p\). Deleting a copy of an opened prime leaves the factor \(g_p(w/p)=(p-1)w/[p(w-1)]\), at most \(1/w\) above its baseline factor.

To test whether the next event can be at least \(t\), let \(W_p(t)\) be the least positive power of each opened prime \(p\) that is at least \(t\). Let \(M_t\) be the product of the fixed powers and those \(W_p(t)\). Let \(q_1(t)<\dots<q_u(t)\) be the first \(u\) odd primes at least \(t\) and larger than the last discovered prime. The following strict tests are necessary.

| Baseline and support | Necessary test |
| --- | --- |
| \(2A>B\) | \(\displaystyle \beta\prod_{i=1}^u(1-1/q_i(t))<1/2\). |
| \(2A<B\) and \(u>0\) | \(\displaystyle M_t/\sigma(M_t)>1/2\). |
| \(2A<B\) and \(u=0\) | \(\displaystyle [M_t/\sigma(M_t)]\,S_t/(S_t-1)>1/2\), with \(S_t=\max_{p\mid M_t}\sigma(p^{v_p(M_t)})\). |

In the first case, saturating every opened and unseen prime gives a lower bound on the actual inverse index, since every finite prime-power inverse factor exceeds its saturated value. The smallest allowed unseen primes minimize that lower bound. In the second case, the actual product over the known support is proper, and its inverse index is at most the inverse index of \(M_t\). In the third case, every maximal proper divisor of \(M_t\) divides the corresponding proper divisor of the actual integer and must be deficient. Deleting a copy of a prime with divisor sum \(s\) multiplies the inverse index by \(s/(s-1)\). The least such factor is attained at \(s=S_t\). In each row the test becomes no easier as \(t\) increases.

Writing \(o=|O|\), a finite starting interval for binary search follows from
\[
t<\begin{cases}
2Au/(2A-B),&2A>B,\\
2Bo/[3(B-2A)],&2A<B,\ u>0,\\
2B(o+2)/[3(B-2A)],&2A<B,\ u=0.
\end{cases}
\]
For the first row use \(\prod(1-1/q_i(t))\ge 1-u/t\). For the second row telescope the inverse factors of \(M_t\) against the baseline. Each changed factor contributes at most \(1/(3t)\). For the third row do the same after deleting a copy of any opened prime. Its contribution is at most \(1/t\), while the other \(o-1\) opened factors still contribute at most \(1/(3t)\) each. The integer upper endpoints are obtained by subtracting 1 from each numerator before floor division. Each bound is at most \(2rB\), since \(A\le B\), the nonzero integers \(|2A-B|\) are at least 1, and \(o+2\le3r\). Both discovery and fixation then give \(B'\le 2rB^2\). At depth \(2r\), \(B=\sigma(n)\ge 2n\), yielding \(n\le (2r)^{4^r-1}/2\).

The cutoff retains genuine events on its boundary. At the rank-three root it permits \(t=3\) with saturated inverse \(16/35\) and rejects \(t=4\) with \(48/77\). On the path to \(3465\), with 5 fixed, 3 and 7 open, and one prime unseen, it permits \(t=7\) with inverse \(105/208\) and rejects \(t=8\) with \(245/494\). On the path to \(945\), with 5 and 7 fixed and 3 open, it permits \(t=27\) with least proper-divisor inverse \(105/208\) and rejects \(t=28\) with \(63/128\).

The [replay](effective_support_split.py) returned exactly the same sets as the previous cutoff through rank four, with counts \(0,0,8,576\). The number of visited states fell from 141 to 36 at rank three and from 14,844 to 2,631 at rank four.
