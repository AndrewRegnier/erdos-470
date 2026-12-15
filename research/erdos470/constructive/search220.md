# Run 220 — Testing the least-prime spacing bound

Let V be odd deficient with fixed least prime P≥5. Put D=2V−σ(V).
The largest spacing G* between sums of distinct proper divisors equals
the maximum, over proper digits b, of b minus the sum of earlier digits.
Indeed each positive such gap survives all later insertions, and adjoining
a digit creates at most the gap from the prior total to the digit.

## Finite results

The [serial desktop search](search220.py) and [log](search220.log)
exclude (P−1)G*>D in each row through the inclusive bound U. They
also give the stated necessary ranks with **no size limit**. The two
restrictions hold separately. This is a single implementation.

| P | exponents | necessary rank | U | largest-floor candidates | largest candidate G*/D |
|---|---|---:|---:|---:|---|
| 5 | arbitrary | 7 | 10^16 | 7404 | 4/3683330 |
| 5 | squarefree | 9 | 10^16 | 117 | 4/150857210 |
| 7 | arbitrary | 15 | 10^28 | 578 | 6/246383324258311329782 |
| 7 | squarefree | 18 | 10^28 | 5 | 6/7603627742091354168118 |
| 11 | arbitrary | 27 | 10^53 | 3 | 10/535641885147060864193866408797918807524685763194 |
| 11 | squarefree | 31 | 10^56 | 10 | 10/2220762831907566053509220544302471069181256352674 |

These maxima are only among inputs satisfying the largest-prime
floor condition. For example the controls V=P·1000003 give, respectively,
999997/4000006, 999995/6000010 and 999991/10000018.
In general G*(Pq)=max(P−1,q−P−1) and D(Pq)=(P−1)q−P−1 for q>P.
The ratio tends to 1/(P−1) from below. Prime P itself attains
equality. The finite exclusions also exclude G*>D/(P−2) there.

## Why the largest-prime test suffices

Suppose a violation exists, and choose a smallest one of this fixed
least prime (within the squarefree class if required). A prime power
cannot work. Its largest proper step is D(P^(a−1)), and
D(P^a)=P D(P^(a−1))−1. Let Q>P be the largest prime, V=CQ^a with
Q not dividing C. Write d=D(C), S=σ(C), R=S−C. Both C and V/Q
retain the least prime P and are deficient, so their proper spacings
satisfy the bound. We prove Qd<2C. Otherwise

    D(V)=d+(Qd−2C)σ(Q^(a−1))≥(Q+1)d−2C≥d.

Let b witness a step g>D(V)/(P−1). For b>C, we have Q dividing b.
Count the scaled digits from V/Q below b/Q and all C-divisors.
These are disjoint and give

    (P−1)g ≤ Q D(V/Q)−(P−1)S = D(V)−(P−2)S,

impossible. If b<C and some proper divisor of C is at least b,
use the first such divisor. Its step on C is at least g, impossible.
In the remaining cases b≤C, all proper C-divisors are below b,
so g≤d. Hence (Q−P+2)d<2C and I(C)>2−2/(Q−P+2)≥3/2.
If b<C then Q divides b, so repeat the scaled-digit bound with
R in place of S in the subtracted term. This still works since
(P−1)R≥S.

It remains to exclude b=C. If C=P, then (Q−P+2)d≥4(P−1)>2C.
For composite C<Q, d≥(P−1)² by the gap after 1, and
Q−P+2≥C−P+4>C/2 as C≥P². This again contradicts the bound.
So C>Q. Necessarily P≤Q/2. Indeed if P>Q/2, saturation and
(t/(t−1))²≤t/(t−2) over the odd integers P through Q−2 give

    I(C)²≤(Q−2)/(P−2)≤2+1/(P−2)<9/4

for P≥7. For P=5 only Q=7 is possible there and the same
first bound gives 5/3. With P≤Q/2 there is a C-divisor j in
(Q,Q²/2]. If a prime factor t exceeds Q/2 take Pt, otherwise
take a first partial product exceeding Q. Now QC/j is an extra
digit below C, giving g≤d−2C/Q≤D(V)/(P−1). This proves Qd<2C.

Deficiency of CQ gives (Q+1)d>2C. Consequently Q is precisely
the floor of 2C/d, with nonzero remainder. Also Q^(a+1)D(V)<2V
by the recurrence. This argument requires minimality only among
divisors with the same least prime. Thus the three fixed-P searches
do not depend on unsearched larger least primes.

## Enumeration and exact gap evaluation

For rank r, I(C)>2−2/Q is necessary. Pack the first r primes from P.
The first r−1 maximize the index of C (use saturation in the arbitrary
case), and the last minimizes Q. The first rank not excluded by this
comparison gives the rank column.

Under a size bound, enumerate deficient prefixes c with increasing
primes. Check the unique floor Q for c and every admissible exponent
by the recurrence, with sieve or trial primality. Before a nonterminal
extension x pack consecutive primes from x as above, using exact I(c)
and minimal exponent one for size. If every packing length through
the size limit fails the index test, every later start fails too.
Otherwise recurse for every exponent keeping the prefix deficient and
leaving room for a larger terminal prime. Table exhaustion is guarded.

For gap evaluation partition prime powers into two groups with divisor
lists A,B. The total mass of digits through T<V is

    ∑_{x∈A, x≤T} x ∑_{y∈B, y≤T/x} y.

Use sorted prefix sums for B. Start with mass P+1 and gap P−1.
All remaining digits through mass plus gap fit that gap bound. If
there are none, the next digit fixes a new largest gap and is added.
Stop once the threshold reaches V/P. For lists with fewer than 5000
products the verifier also compares with direct sorting. This avoids
materializing billions of divisors at rank 31.

Reproduce with assertions enabled, negative digits selecting squarefree only.

    python3 search220.py 5:16 7:28 11:53 11:-55 11:-56
