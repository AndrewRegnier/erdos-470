# Liddy–Riedl and the branch with exact valuation one at 3 and a factor 5

Jacob P. Liddy and Jeffrey M. Riedl state that all odd primitive abundant numbers with three, four, or five distinct prime factors are pseudoperfect and conclude that an odd weird number has at least six distinct prime factors. Their definition includes perfect numbers among abundant numbers. The repository metadata lists Liddy as author and Riedl as sponsor. The title page names both as authors. The original PDF endpoint returned a Cloudflare challenge. The Internet Archive copy has the full text. [Repository](https://ideaexchange.uakron.edu/honors_research_projects/728/) · [Archived paper](https://web.archive.org/web/20261012072905id_/https://ideaexchange.uakron.edu/cgi/viewcontent.cgi?article=1719&context=honors_research_projects)

The paper states the pseudoperfectness computation in its introduction on printed page 2. It gives the exact abundancy formula, an exponent traversal for fixed support in §3, and a lexicographic support traversal in §5. The §5 proof ends with “THIS PROOF NEEDS WORK.” on printed page 14. The pseudoperfectness claim has no published subset-sum procedure or witnesses in this copy. The upper-bound test in Theorem 2.4 is printed in the reverse direction from the proof's use of it. For an open exponent, every finite index is strictly below its saturated factor, so a saturated product at most two rules out abundance.

## Independent finite coverage

Assume \(n\) is odd, \(\nu_3(n)=1\), \(5\mid n\), \(2n<\sigma(n)\), all proper divisors are deficient, and \(n\) has at most five distinct prime factors. The [checker](LiddyRiedl.py) excludes weirdness under these hypotheses with exact integer arithmetic and no prior exclusion bounds.

A state stores an odd lower cutoff \(p\) for the remaining primes, their exact count \(r\), and rows \((q,w,g,o)\) for the increasing primes already introduced. Here \(w=q^a\), \(g=\sum_{i=0}^{a}q^i\), and the actual exponent equals \(a\) if the row is closed or is at least \(a\) if open. Introduced primes are below \(p\). The initial rows are \((3,3,4,\mathrm{closed})\) and \((5,5,6,\mathrm{open})\), with \(p=7\) and \(r\in\{0,1,2,3\}\). The prime factorization of any \(n\) in the branch matches one root.

- Put \(m=\prod w\) and \(S=\prod g=\sigma(m)\). If \(S\ge2m\), any matching primitive candidate must equal \(m\) since \(m\mid n\). Equality \(S=2m\) cannot match a strictly abundant candidate. If \(r>0\), \(m\) is proper. Otherwise record \(m\) only if every one-step deletion at a row prime \(q\) satisfies \((S/g)(g-w)<2(m/q)\). Checking these deletions is sufficient since every proper divisor divides one of them and the abundancy index is monotone under divisibility.
- If \(S<2m\), upper-bound the abundancy index by the product of \(g/w\) over closed rows, \(q/(q-1)\) over open rows, and \(\prod_{i=0}^{r-1}(p+2i)/(p+2i-1)\). The last factors follow by ordering the \(r\) unknown odd primes, so their \(i\)-th element is at least \(p+2i\) for zero-based \(i\), and \(x/(x-1)\) decreases for \(x>1\). Discard the box if its upper bound is at most two.
- Among open rows choose one minimizing \(qw\), with the earliest row breaking ties. If there is such a row and either \(r=0\) or \(qw<p\), split it into a closed row and an open row with \(w'=qw,\ g'=g+qw\). These two decisions partition the actual exponent at the threshold.
- Otherwise \(r>0\), as a fully closed deficient state with \(r=0\) already had upper bound at most two. A candidate either omits \(p\) or includes it as the next prime. Increase the cutoff to \(p+2\) for each child. The child including \(p\) occurs only if \(p\) is prime, adds an open row \((p,p,p+1,\mathrm{open})\), and reduces \(r\) by one.

For a Lean proof, the four worklists can be processed with fuel \(1,1,63,8034\). At each step a matching candidate is either the recorded leaf or matches a child. Induction on the fuel lifts this statement to the whole worklist. The computational obligation checks that the pending list is empty, along with the witness checks for the recorded leaves.

| Distinct primes | Visited states | Strict primitive abundant leaves | Largest leaf | Longest excess witness |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 1 | 0 | — | — |
| 3 | 1 | 0 | — | — |
| 4 | 63 | 13 | 17,658,375 | 10 |
| 5 | 8,034 | 1,511 | 602,916,189,887,376,108,515,625 | 16 |

## Divisors witnessing pseudoperfectness

For each leaf the checker constructs a list of distinct positive proper divisors summing to \(e=\sigma(n)-2n\). Complements inside the proper divisors sum to \(n\). To find a short list, it omits one row prime \(q\), searches for a subset of the divisors of \(n/q^{\nu_q(n)}\), and allows a single additional weight from \(q\) or \(q\ell\) for another row prime \(\ell\). Each candidate witness is then checked directly against the original \(n\) and \(e\). The search procedure is optional for proof replay if the emitted lists are supplied as data.

Run the checker for the summary. Add the flag shown below to emit all 1,524 witness rows sorted by \(n\).

~~~sh
python3 research/erdos470/subproblems/LiddyRiedl.py --lean
~~~

For the largest leaf the excess witness is

~~~text
7 25 35 37 3125 1129625 9370805 851324971 28185759175 26071827236875
203326199448785 2733174963435875 26785114641671575 262494123488381435
~~~
