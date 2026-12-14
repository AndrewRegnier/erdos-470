# A cost-budget exclusion when the other divisor-sum prime is \(1\bmod120\)

Suppose \(n\) is odd, \(3\nmid n\), and
\(\sigma(n)=2n+3=5^A r^B\) with \(r\equiv1\pmod{120}\) prime and
\(A,B>0\). The computation below excludes \(B<10^{20}\).
At \(B<4\cdot10^{16}\), a certificate using just one incompatible
pair of small bases suffices.
[Exact replay](mixed_budget_audit.py)

The mixed length-five argument gives \(A\le637\). All remaining
local sums are \(r^j\) with prime length, and \(j\) is odd by the
square-repunit theorem. A pure base with \(j>1\) is at least
\(10^6\) by the effective Nagell–Ljunggren base bound. The lower
bound \(r>10^{442}\) makes the reciprocal mass of the mixed bases
less than \(10^{-5}\). Indeed \(G_5(p)<2p^4\), each mixed sum
exceeds \(r\), and there are at most 637 of them.
[Mixed length-five structure](mixed_five_support.md) ·
[Multiplicity bound](fifth_cost_bound.md) ·
[Pure-base bound](https://doi.org/10.7146/math.scand.a-15038)

The congruence modulo 24 makes \(A\) odd. Each pure base \(p\) is a
quadratic residue modulo \(r\) because its order is odd. Quadratic
reciprocity for \(r\equiv1\pmod4\) and the equation modulo \(p\)
give \((3/p)=(5/p)\). The eight resulting residue classes are
\(1,7,11,17,43,49,53,59\bmod60\). Also \(5^A r^B\equiv3\pmod p\)
and \(r^j\equiv1\pmod p\) imply
\(p\mid 5^{Aj}-3^j\).

## The small bases

Every pure base below \(10^6\) has \(j=1\). The replay generates
all prime divisors below \(10^6\) of \(5^A-3\) in the eight classes,
for every odd \(A\le637\). It multiplies the saturated factors
\(p/(p-1)\), subject to incompatibilities between pairs below 100.

Two bases \(p<q\) of cost one would give
\(G_\ell(p)=G_m(q)=r\) for prime lengths \(\ell,m\ge3\).
Necessarily \(G_\ell(p)\equiv1+q\pmod{q^2}\), and
\(G_m(q)\equiv1+p\pmod{p^2}\). Both sums are \(1\bmod120\).
For each proposed testing prime, the replay computes the exact
geometric-sum periods by iterating the pair consisting of the
current power and partial sum. For prime lengths coprime to each
period, it keeps each residue compatible with the requirements
modulo 120 and the opposite prime square. It permits every residue
pair passing the separate compatibility tests, so disjoint value
sets at the testing prime certify impossibility. The finitely many
prime lengths dividing any period are tested directly. If a small
length could give equality, the program declines to use that
testing prime. This checks all prime lengths.

All 23 pairs below 100 occurring in any of the small rows have
a certificate. For \((7,11)\) the testing prime is 23.
The largest resulting indices are as follows.

| Incompatible pairs used | Largest small-base index | \(A\) | Bases at the maximum |
| --- | ---: | ---: | --- |
| None | \(224383/161280\) | 557 | 7, 11, 17, 67, 197 |
| \((7,11)\) only | \(224383/177408\) | 557 | 7, 17, 67, 197 |
| All 23 | \(1198988647/1014983424\) | 587 | 7, 113, 283, 37493 |

All primes at least 100 in a row are included in its upper bound.
The maxima are for these explicit relaxations of the small-base
conditions.

## Large bases

For cost-one bases above \(10^6\), the product of the distinct
bases divides \(5^A-3\). Therefore their number is at most
\(2A/12\) by \(\log 5<2\) and \(\log 10^6>12\).
Their reciprocal sum is at most \(2A/(12\cdot10^6)\).

Take an endpoint \(P=10^e\) and an even cost threshold \(J\).
The product of all bases \(p>P\) with costs \(3\le j\le J\)
divides \(\prod_{3\le j\le J,\ j\ {\rm odd}}(5^{Aj}-3^j)\).
The sum of these costs counted once per odd value is at most
\((J/2)^2\). Taking logarithms bounds the reciprocal sum of
these bases by \(2A(J/2)^2/(2eP)\). The bases with cost above
\(J\) have reciprocal sum at most \(B/(JP)\).

On \([10^6,P]\) the prime-product bound in eight reduced classes
modulo 60 is \(\sqrt{e/6}/(1-z)\), where the explicit rational
error \(z<0.00508\) follows by the same partial summation as in
the interval proof, using \(\log P>2e\).
[Prime-product bound](split_fifteen_mertens.md)

Multiply this bound by the small-base index and by
\(1/(1-R)\), where \(R\) is the sum of the reciprocal bounds
for the mixed bases, the cost-one tail, and the high-cost tail.
The inequality \(\prod_p(1-1/p)\ge1-\sum_p1/p\) justifies the
last factor. Any overcount between the ranges only enlarges the
bound. The following comparisons use exact rational arithmetic.

| Multiplicity range | Small-base rule | \(P\) | \(J\) | Strict index bound |
| --- | --- | ---: | ---: | ---: |
| \(B<10^{20}\) | All 23 pairs | \(10^{16}\) | \(2{,}000{,}000\) | 1.956672 |
| \(B<4\cdot10^{16}\) | \((7,11)\) only | \(10^{14}\) | \(200{,}000\) | 1.955478 |

The reciprocal arithmetic does not require a prior upper bound on
the sizes of the bases. It applies in the stated residue class and
bounded multiplicity ranges.
