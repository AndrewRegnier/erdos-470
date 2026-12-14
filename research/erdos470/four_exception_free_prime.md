# A free fourth exceptional prime power on seven fixed pairs

There are no odd weird integers of the form
\[
 n=5^b rsq^a L,\qquad b\in\{1,2\},\qquad q>s,\qquad a\ge1,
\]
where \((r,s)\) is one of the seven pairs below, \(q\) is prime, and \(q^a\) is exceptional. Here an exceptional prime power is any full prime power other than a Mersenne prime at exponent one. The factor \(L\) is an arbitrary squarefree product of Mersenne primes coprime to \(5rsq\), including the option of a single factor of three. The pairs are the second and third exceptional bases of the nine distinct four-exception integers in the [two-prime search](four_exception_pairs.md).

## Exact replay

The three fixed rows are \(5^b,r,s\). Enumerate every subset of the eight Mersenne primes through successor exponent 31, including three. The Lucas–Lehmer checks give 61 as the first possible omitted exponent. Since \(\prod(1-x_i)\ge1-\sum x_i\), the full omitted pool has abundancy ratio at most \((1-2^{-60})^{-1}\), allowing every integer exponent from 61 upward in the sum. [Shared replay](mersenne_three_once.py)

For a minimum prefix \(m\) in a subset, write \(U\) for its upper index including that tail bound. If \(m\) is nondeficient, every completion has a nondeficient proper divisor. If \(U(s+2)/(s+1)\le2\), every allowed completion is deficient because its finite \(q\)-power has index strictly below \(q/(q-1)\) and \(q\ge s+2\). In the other prefixes the replay found \(U<2\) and set \(V=\max_{p\mid m,\,p\text{ prime}}I(m/p)\). A primitive abundant completion must satisfy
\[
 V\left(1+\frac1q\right)<2< U\frac q{q-1},
 \qquad \frac{V}{2-V}<q<\frac{2}{2-U}.
\]
The first inequality follows from the proper divisors \((m/p)q\). The second uses the saturated index for the fresh prime. The greatest integer upper endpoint in any sector was 4,358, so the replay's check for Mersenne primes at exponent one covers every candidate \(q\).

For each prime in range, the exponent boxes are \(1,2,3,4,5,[6,\infty)\). The box minimum has the fixed small Mersennes and its least permitted fourth power. A box with an upper index at most two at the screening step is deficient, since the tail bound is strict for a finite tail. A nondeficient prime deletion of the minimum gives a nondeficient proper divisor of every member. Each remaining box had a nondeficient minimum, so only the minimum itself can be primitive. The replay checked that all its prime deletions were deficient and supplied a distinct proper-divisor subset summing to its excess. Thus all larger omitted Mersenne primes and all larger exponents are covered by the same bounds and divisor arguments.

| Fixed bases \((r,s)\) | Largest \(q\) endpoint at \(b=1\) | Primitive abundant minima at \(b=1\) | Largest \(q\) endpoint at \(b=2\) | Primitive abundant minima at \(b=2\) |
| --- | ---: | ---: | ---: | ---: |
| \((11,13)\) | 45 | 9 | 47 | 8 |
| \((13,17)\) | 19 | 1 | 52 | 9 |
| \((19,193)\) | 787 | 94 | 4,358 | 565 |
| \((29,59)\) | 142 | 16 | 167 | 21 |
| \((29,61)\) | 132 | 13 | 153 | 17 |
| \((37,43)\) | 4,331 | 589 | 142 | 19 |
| \((37,47)\) | 461 | 73 | 888 | 142 |

All 1,576 certified minima are distinct. They include all nine original examples. There are 1,565 with fourth exponent one, ten with exponent two, and one with exponent three. The least excess is 750 at \(146418825\). An independent certificate reader recomputed the factorizations and divisor sums and checked 166,814 proper-divisor memberships. A separate enumeration used the first exponent giving an upper index above two at each \(q\), then applied the strict prime-deletion inequalities. It recovered the same 1,576 integers.

Run `python3 research/erdos470/four_exception_free_prime.py` to reproduce the replay. Add `--certificates` with a fresh gzip filename to save the witnesses, and pass that file to `python3 research/erdos470/audit_exception_subsets.py` to check them. [Replay driver](four_exception_free_prime.py) · [Certificate reader](audit_exception_subsets.py)

## Transfer from primitive abundance

An abundant integer whose excess is a sum of distinct proper divisors is pseudoperfect, by taking the complementary proper divisors. Pseudoperfectness passes to multiples. Consequently any weird integer has a weird divisor with every proper divisor deficient. If the divisor of an integer in the displayed family retains four exceptional prime powers, it retains the three bases \(5,r,s\) and an exceptional power of \(q\). The companion cases with \(b=1\) cover the possibility that this divisor retains five and drops its exponent from two to one. Every such divisor is therefore in the displayed family, where the replay excludes primitive weirdness. The three-exception theorem excludes divisors with at most three exceptions. [Three-exception theorem](mersenne_three_complete.md)
