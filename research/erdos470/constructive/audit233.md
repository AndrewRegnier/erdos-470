# Run 233 — Independent audit of the Run 232 bound

**Verdict.** The strict relative excess estimate at least prime
440000 and both uniform estimates for odd weird numbers survive
review. No repair is needed. Line numbers refer to
[bound232.md](bound232.md). I use Rosser and Schoenfeld (1962),
Theorems 5 and 7, as external inputs and inspected the statement
of [Window229.cube](Window229.lean). This is a mathematical review,
with small independent numerical checks, not a Lean verification.

## Lines 3–28 — Quantifiers and support

Keep P, T and δ fixed from the original number, including when
a divisor has a larger least prime. The support counts each prime
once, regardless of multiplicity. The finite Euler factors give
log 2 < ∑ −log(1−1/s), and the total cost of replacing the summands
by 1/s is bounded by ∑_{n≥P} 1/(n(n−1)) = 1/(P−1). Both arguments
of the reciprocal-prime estimate exceed 286. The two endpoint
errors sum to at most 1/a². Adding 1/P covers the possible left
endpoint and including X₀ can only enlarge the amount removed.
Since log X₀ = 2a−log 28, subtraction gives exactly M as stated.

## Lines 30–58 — Narrowest numerical margins

Dividing the count threshold by X and summing uses ratios
2^(−1/3) and 1/2, with log X bounded below by log X₀. I recomputed
the three expressions at 45-digit decimal precision. The following
values are rounded to nine decimal places.

| P | −a log(1−log(28)/(2a)) | 1/a+a/P+a/(P−1) | aF |
| ---: | ---: | ---: | ---: |
| 440000 | 1.783021089 | 0.077014523 | 1.697981732 |
| 500000 | 1.781774174 | 0.076258274 | 1.574975812 |

For reproducible enclosures one can bound each cube root by
successive multiples of 10^(−12) using cubing. For logarithms,
reduce the argument by powers of 2 to [1,2], then sum
2∑ t^(2k+1)/(2k+1) for k=0,…,19 with t=(x−1)/(x+1).
The remaining error is at most 2(1/3)^41/(41(1−1/9)) for each
reduced argument, including 2.

The positive power series in 1/a gives the decreasing first
column with limit log(28)/2 > 1.6661. The other columns decrease
by differentiation, including the term proportional to
a/(2a−log 28). The rounded bounds in the proof leave margins
1.7817−.0771−1.6980=.0066 and 1.6661−.0763−1.5750=.0148.
Even the global estimates give aM>1.6661−.0771>1.58.
Counting surviving primes and multiplying by log X₀ gives a
coefficient greater than 1.58·1.74/28>.09 in log v. The first
qualifying dyad exists because M>F. Only the preceding dyads
must be removed to retain mass >.006/a. At 440000 the ratio
.006P/a exceeds 203 and increases thereafter.

## Lines 60–82 — Initial interval

Write w=X^(1/3)>1900. Then R/w≤2^(1/3)+1/1900<1.261,
R<X and R³≥2X. The reserve costs one prime and
51.19>20·1.261². These are the size and primality hypotheses of
the cube lemma. Its endpoint loss obeys

    L/w⁵ ≤ 8·1.261⁵ + 1.261⁴/1900 < 25.508686.

Consequently (U−2L)/U > 1−51.02/51.19 > .0033209.
In particular the span exceeds 2X, permitting every consecutive
translation by b. Unique factorization separates S from bS, and
more than two support primes guarantee properness. The combined
span exceeds .003·51.19 X^(8/3)>4X². The loss B is below
3·25.51 X^(8/3)<X³.

## Lines 83–123 — Exchange and base case

At a proposed unused digit z all smaller proper divisors are
already counted once, including any in the initial interval
construction. Adding a fitting digit extends [B,A−B] by its
value at the right and increases the relative span.

For absent primes take the product W of i choices. Then
W<(2X)^i≤t<(2X)^(i+1) and W≥X^i. This gives the required
lower bound for (z/t)W, a divisor since W is absent from z.
For present primes X^(i−1)≤t<X^i≤W<(2X)^i. The image
(z/W)t divides zu even if W and t share primes, and is strictly
smaller than z. Both maps are injective for fixed t. First
crossings allow equality at 4X² and X and give
2≤i≤3+log q/log X≤r/8. The factor binom(r,i)≥(r/i)^i
and derivative log(r/(2i))−1>0 for i≤r/8 give a mass ratio

    ≥ n²/(128X) > 51.19²·1900/128 > 38896.

Thus even .003 of the mass pays z. In the base case
n≥51.2X^(2/3)−1+16T/log X≥48+16 log q/log X.
If u<X, every v/s for s≥X precedes z. Under E≥B the resulting
mass exceeds 8v/P≥2E≥E+B. Exhaustion gives A=v+E with v>B.
Either event represents E and its complement represents v.
This proves E<B<X³≤q³ under the stated assumptions.

## Lines 125–162 — Choice of divisor and failed payment

Scaling a representation excludes perfect and semiperfect
divisors. For minimal v above the threshold, each deletion puts
the index strictly below 2+δ. Reinstating one prime adds at most
the factor 1+1/P by the geometric sum, and δ<1/P suffices for
the upper bound. The index cannot increase on taking divisors.

Put y=log q>T. Then 6 log y<y/2, so H<q. With no block, removal
of full powers costs at most 3·51.2/(1−2^(−1/3)) times H^(−1/3),
well below the allowance even for an empty prefix. With a block,
n/16≥(51.2X^(2/3)−1)/16>3+X^(1/6)/log X. Also
δv/2≥X^(h−1/5)/2>B and 2B/v<2X^(3−h)<min(1,h/6)/X.
Exhaustion would represent E. Failure thus occurs at an unused
z with 1<u<X. Failure gives A−2B+1<z, and weirdness gives
A−B<E. All h complementary divisors precede z, so

    h/(2X) ≤ A/v < 1/u+2B/v < 1/u+h/(6X).

This gives u<3X/h≤(3/51.2)X^(1/3)<√q. Every discarded divisor
is above u and has complement below z. Thus the index loss is
at most A/v<2/u. No equality with A/v is needed.

## Lines 164–196 — Small prefix and induction

The prefix retains all divisors through u, including equality.
Deficiency gives the integer gap 1/v′ and perfection is excluded.
In the abundant case the base case applies with the original P,
since log q′≤log u≤T/4. Here log v′>9000T>log 2+5 log u.
The first partial prime product strictly above u is at most u²,
even with repeated factors. Its omitted reciprocal exceeds
(E(v′)+1)/v′, giving the claimed bound for J. All block primes
are absent from the prefix, so v/v′≥X^h. Counting complements
of d>u gives A≥v(I(v)−J)≥E+X^h, impossible.

For the induction include the candidate step in a finite path
whose source bounds have already been established. A destination
of 1 or with q′≤exp T is terminal and costs at most
10⁵ exp(−T/3)+3 exp(−T/4) directly. Otherwise q′≤√q and
the loss is at most 10⁵(q′)^(−1/3) since q′<H or q′≤u.
Reading nonterminal destinations backwards bounds their total
by 10⁵ x/(1−x) for x=exp(−T/3). Total loss divided by δ is
below 3·10⁵ exp(−2T/15)+3 exp(−T/20)<1/2. This excludes a
destination of 1 before needing its greatest prime. Strict
decrease forces termination. At the base case the excess ratio
is below exp((3−9000)T)<δ/2, also covering zero steps.

## Lines 198–245 — Uniform bounds and certificates

The full-power split is coprime. A rough factor of 1 has index
1, a perfect factor is excluded, and an abundant one inherits
weirdness. The odd saturated product omits the factor 2.
Theorem 7 applies at 440000, and the stated rounded inputs give

    1.0000005·1.781073·12.9946·(1+.5/12.9945²) < 23.212876.

Direct summation over positive divisors gave σ values 1920,
7488, 32256 and 48384 respectively. Subtracting twice each
integer gives 30, 558, 2226 and 1974. Each listed summand
divides its integer properly, the summands are distinct within
each row, and their sums agree. Scaling the complementary
representations excludes every multiple.

The local ratio for exponent k is 1−p^(−k−1), including k=0.
Missing any of 3,5,7 gives at most 6/7. With all three present,
the 11-present branch gives at most 96/117<.821, and the
11-absent branch gives at most 4160/5049<.824. Both are
below 6/7. Thus the uniform bound is strictly below
23.22·6/7=19.902857142…<19.91. This supplies no existence
claim for odd weird numbers.
