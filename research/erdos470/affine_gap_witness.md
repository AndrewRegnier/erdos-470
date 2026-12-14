# Affine tail gaps and exact completion checks

[AffineGapWitness.lean](AffineGapWitness.lean) gives a conditional odd weird witness. The core \(m\ge9\) is odd with \(\sigma(m)=2m-6\), and the product must have exact excess \(e=2m+s\) with \(s>4\). The only eligible tail primes at most \(e\) are the four values \(m+s+c\) for \(c\in\{-2,2,4,8\}\). An excess representation would have to use exactly one such prime. Subtraction leaves one of \(m+2,m-2,m-4,m-8\), all missing from the full core divisor sums.

## Exhaustive search with one far prime

The audited scope of [affine_gap_all_powers.py](affine_gap_all_powers.py) is \(m\) times positive powers of **three distinct fresh primes selected from the four offsets and one fresh prime exceeding \(e\)**. Coprimality with \(m\) is tested for the nearby primes and follows from the size condition for the far prime. The checker allows all four exponents to vary independently.

Every shift in the scope satisfies \(4\mid s\), since \(\sigma(m)\) is divisible by four and both the core and the product are odd. If \(3\mid m\), both \(\sigma(n)\) and \(2n-2m\) are divisible by three, so \(12\mid s\). The sum of the reciprocals of the four primes is at most
\[
 \frac{3}{m+s-2}+\frac{1}{2m+s}.
\]
If this bound is at most \(3/m\), the inequality
\(\prod_j(1-1/p_j)\ge1-\sum_j 1/p_j\) puts even the saturated abundancy index at most two. The bound decreases with \(s\). For \(s\ge m\) the reciprocal sum is at most \(4/(2m-2)\le3/m\), which justifies the outer cutoff.

Write \(A/B\) for the current nearby half-index, \(U/V\) for its upper bound with free exponents saturated, and \(T=m+s/2\) for the target half-excess. The nearby primes alone have saturated reciprocal sum below \(3/m\), so \(A<B\) and \(U<V\). For any near exponents in the box, write the exact half-index as \(A'/B'\). A far prime \(q\) in a successful completion satisfies
\[
 q<\frac{V}{V-U},\qquad
 q\ge\frac{A'}{B'-A'}-\frac{T}{B'-A'}
   \ge\frac{A}{B-A}-\frac{TV}{B(V-U)}.
\]
The upper bound follows from the far prime's saturated factor \(q/(q-1)\). If \(P\) is the smallest nearby prime, then \(1-U/V\ge 3/m-3/P\). Since \(P\ge m+6\), this also bounds every tested far prime by \(m(m+6)/18\), below \(2^{64}\) for all three recorded cores. For the lower bound, the initial half-excess \(A'-(B'-A')q\) can be at most \(T\), since each further increment sends \(x\) to \(qx+A'\). The last inequality uses \(A/B\le A'/B'\le U/V\) and \(B'\ge B\). Rounding the two terms of the lower bound outwards separately gives the code's safe integer cutoff.

At each exponent split, one child fixes the current exponent while the other increments its lower bound. Along an infinite path the set of free exponents would eventually be constant. Choosing the least next prime power then sends every remaining free exponent to infinity. In the near stage, \(A/B\) approaches \(U/V\), and the rounded interval eventually has width at most three. An empty free set also gives a short interval. If \(P\) is the least nearby prime, then \(B-A\ge3(P-m)P^2>T\) throughout the near stage, so the rounding correction is one when \(A=U\) and \(B=V\). This inequality follows from \(B\ge mP^3\) and the reciprocal-sum bound \(3/P\). In the fixed-prime stage, a saturated ratio at most one prunes the box. Otherwise the increasing branch eventually reaches \(A\ge B\). Once there, the next increment adds at least \((m-3)\min p_j>T\) to \(p_j(A-B)\), so only the current node can hit \(T\). These rules rule out infinite paths in both finitely branching stages.

| Core | Shifts tested | Nearby triples | Near boxes | Explicit far-prime entries | Fixed boxes | Open |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 315 | 4 | 1 | 1 | 3 | 27 | 0 |
| 1155 | 17 | 6 | 12 | 31 | 167 | 0 |
| 815634435 | 12265811 | 120760 | 692096 | 230678 | 1129200 | 0 |

All three rows were independently reproduced with `python affine_gap_all_powers.py` using python-flint and enabled assertions. The largest run matched `~/.cache/lefttosolve470/affine-gap-all-powers.log` exactly. These search results are exact integer computations. The conditional witness theorem is checked in Lean.

## Two far primes at the specified apertures

Take all three nearby exponents and both far exponents to be one. Put \(A=(m-3)\prod(p_j+1)\), \(B=m\prod p_j\), \(D=B-A\), and \(T=m+s/2\). For two distinct far primes \(q,r>2m+s\), the exact half-excess condition is
\[
 A(q+1)(r+1)-Bqr=T
 \quad\Longleftrightarrow\quad
 (Dq-A)(Dr-A)=AB-DT.
\]
At both apertures \(D>0\) and \(R=AB-DT>A^2\). Both factors must therefore be positive. Two negative factors would each have absolute value strictly below \(A\) because \(q,r>0\).

| \(m,s\) | Sole nearby triple | \(D\) | Positive divisors of \(R\) | Unordered positive factor pairs | Divisors \(x\) with \(x+A\equiv0\pmod D\) |
| --- | --- | ---: | ---: | ---: | ---: |
| \(1155,60\) | \(1213,1217,1223\) | 287821569 | 288 | 144 | 0 |
| \(815634435,444\) | \(815634877,815634881,815634887\) | 895440311275771123329 | 160 | 80 | 0 |

The fourth offsets are the composites \(1219=23\cdot53\) and \(815634883=7\cdot116519269\). The complete factorizations used in the enumeration were
\[
\begin{aligned}
 R_1&=3^2\,5^2\,7\,13\,337\,373\,1689262141888969,\\
 R_2&=3^4\,13\,3221\,27489801751\,231726806431\,
       9065648356332661094476050510532776116985479.
\end{aligned}
\]
Each factorization was checked by exact multiplication, and its prime factors were verified by recursive Lucas primality certificates with trial division at small leaves. For each tested factor \(N\), the certificate verifies the full factorization of \(N-1\) and checks a witness \(a\) with \(a^{N-1}\equiv1\pmod N\) and \(\gcd(a^{(N-1)/\ell}-1,N)=1\) for every prime \(\ell\mid N-1\). Every divisor was generated by taking the Cartesian product of the factor exponent ranges. The modulus test fails even for a single factor \(Dq-A\), so neither aperture has an integral two-far completion in this exponent-one case.
