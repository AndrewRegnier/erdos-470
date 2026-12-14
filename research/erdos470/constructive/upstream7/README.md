# Independent replay of the remaining rank-seven inputs

## Standard suite completed

All 351 original cases have now finished, including the unreduced
197. The [standard manifest](desktop195.sha256) binds 351 records
and four source or inventory files. They report 161,048,259 nodes
and 12,235.83 CPU seconds in total. Run `python3 -B ../check200.py`
for offline record checks and `shasum -a 256 -c desktop195.sha256`
for hashes. The combined audit below shares 350 records with this
suite. Its CPU times and counts must not be added to these.

## Earlier combined replay, December 13

All 351 cases have a complete record in the combined audit. On desktop
WSL Ubuntu, Python 3.14.4 and python-flint 0.9.0, 350 standard runs
and one separately reduced run visited 155,116,374 nodes using
5,289.56 recorded CPU seconds. This excludes startup, controls and
the unreduced 197 run. Run `python3 verify195.py` and
`shasum -a 256 -c combined195.sha256` here to check the saved
records and source hashes. These checks validate provenance and
completion, without repeating the traversal.

For job 197, the [separate replay](square197.py) starts the fixed
powers of 3,7,13,19 at 4,6,4,6. The excess 15 makes σ(N) odd, so
N is an odd square. Exponents 2 at 3 and 7 force common factors
13 and 19 of N and σ(N), impossible since neither divides 15.
For the other excluded powers 7⁴,13²,19²,19⁴ the respective divisors
2801,61,127,911 of the local sums do not admit −30 as a square.
This is verified by direct residue enumeration. Each would require
(2√N)² ≡ −30. The reduced traversal completed in 12,491 nodes,
533,371 prime visits and 1.17 CPU seconds. The combined manifest
uses [this record](alt197.json) regardless of when the much slower
unreduced job finishes. No partial is accepted. The combined replay
does not close the separate last17 computation.

## Original scope and assumptions
 The [solver](solver.py) and [driver](replay.py) need only Python and python-flint. They import no earlier search code and read no historical results. [Pricing](price.py) is deliberately separate and reads historical records. See the [upstream audit](../rank7_audit.md) for the prerequisites which these tasks do not cover.

## Scope

[Inventory](inventory.txt) contains 351 distinct signed equations. Positive jobs test for *unrepresented* excess, and negative jobs test for any solution. The 50 even-5 deficiency jobs cover ranks 3–6 with respective deficiencies 1–20, 1–15, 1–10 and 1–5. They start at 9 and 25 with third prime at least 11, without the ranked floors. The 61 other even-5 positive jobs and the single (31,22) job use the 15 third primes through 67. The 207 signed-sieve positive jobs and 32 sevennew jobs start at the 49 ordered supports from the 7 sector. The accounting includes the arithmetic exclusion (13,31,36). The latter need not have a prior completed search log.

Only rank-seven positive equations are needed here. Lower-rank positive equations in the older logs are superseded by the six-prime input of the upstream audit. The 27 survivors before the (11,7) square exclusion have separate downstream proofs or active searches and are deliberately omitted. The solver reconstructs missing sums by enumerating actual proper divisors and taking a bitset through the midpoint. It starts the 7 sector at exponents 2,1,1,1 even when the seed defining the holes had larger minima. This enlarges the searched domain. The position floors 19,29,47,53 come from the upstream ranked bounds. The fresh22 proof still needs those bounds. The job labels do not supply mathematical pruning.

## Proof checks

Write σ(N)=2N+e. At a box let n,s be the product and divisor sum at minimum powers, U/V the saturated upper index replacing open powers by p/(p−1), and F the product of fixed local sums. Then n divides N and F divides σ(N). Thus gcd(2n,F) divides e and 4 dividing F requires e≡2 modulo 4. A proposed odd exponent at p also forces p+1 into the divisor sum. If that gcd test fails, advance to the first even exponent and stride by two. Odd signed e forces a square, and a local factor of its divisor sum cannot have Jacobi symbol −1 for −2e, since (2√N)² ≡ −2e. Symbol zero is allowed. The replay omits the older special 14 and 18 residue filters, the one-open-power terminal formula and the grouped-target normalizers.

A full minimum is tested before pruning a nondeficient corner. Positive equality is resolved by a bitset on the divisors at most e, all proper on these inputs. Raising an exponent multiplies the old excess by that prime and adds the complementary divisor sum. The code asserts the latter is larger than e at each applicable nondeficient corner. Adding a new prime adds s. For e=36, 9+27 is already a representation once the 3 exponent reaches three. An exception halts the job and cannot yield a successful record.

For k missing bases starting at q, telescope their indices against consecutive integers. With d=max(0,−e),

    2 − d/(nq) ≤ U(q−1+k)/(V(q−1))
    (2V−U)(q−1)n ≤ kUn + dV.

The second inequality is strict for positive e. A second upper bound uses the actual first k allowed primes and their product for the correction. The lower bound is q>s/(2n−s) for negative targets or k>1. Otherwise the minimum at nq cannot overshoot e. With a fixed prefix and k=1, q divides s−e. Each exponent split covers the minimum and every allowed successor. Prime enumeration is streamed in ascending order using FLINT is_prime. There is no production node, bit-length, interval or exponent cutoff. Nontermination would leave an incomplete job.

For k=2 and positive e, test first power one and alternatively all powers at least two. In the latter class use q² at the minimum and q/(q−1) at saturation. Write S,D for the new minimum sum and deficiency and J/K for the index bound. A nondeficient intermediate cannot be extended since S>e. If B=2K−J≤0 keep the branch. A final linear prime r needs Dr≥S−e and Br<J. A final repeated prime needs Dr>S and Br<2K. Its minimum excess S+r(S−Dr) decreases on that range, so the largest eligible integer must pass. This is shared mathematical reasoning with the original sieve, implemented separately without a segmented sieve or a prime-existence shortcut inside the final interval.

### Findings on earlier code

* The 13 exclusion in the old 26 filter is valid only where 13 is absent. All credited 26 rows in sevennew have p=11 and r≥29. The new code tests this domain explicitly. The old sevennew26 entry point should not be generalized outside those rows without a guard.
* The 14 supplier test is valid once all bases are known. A local sum at a prime 2 mod 3 must come from an even exponent and be 1 mod 3. At a prime 1 mod 3 its length cannot be divisible by three. The resulting orders modulo 7 give the published supplier list, including the separate base 3. For the 18 test, when 27 divides n and 9 divides F, any further factor divisible by 3 is impossible. Remaining factors are 1 mod 3 if no free base is 1 mod 3. Hence F must be 18 mod 27. Applying these tests to a partial support would be unsafe.
* The signed even normalizer's shortcut when p^a≡1 mod 8 and p≢1 mod 8 is valid because every odd residue squares to 1 mod 8. A fixed product divisible by four forces e≡2 mod 4 for odd N even for negative e. The even-5 deficiency stride using gcd(15,p+1) is weaker than the full gcd, hence safe. In five36 the special nonsquare mod 13 rule depends on v₃=2 and exactly one odd exponent. The replay does not need it.
* No additional invalid inference was found in these checks. Stored completion lines cannot certify the runtime environment or prove absence of implementation errors. Neither the new solver nor the finite enumeration is Lean verified.

## Timing and execution

The [bounded smoke test](smoke.log) used at most 2,000 nodes or 8,000 prime visits per job. It also tested three actual positive endpoint examples, 580 synthetic endpoint cases including repeated powers and 15 planted negative equations. No smoke output is counted as a completed production job. A separate temporary-directory test confirmed record reuse, rejection of a partial status and refusal to overwrite a partial file.

[Price calculation](price.log) charges each target the full cost of its historical grouped traversal, then multiplies by observed CPU seconds per node of this implementation. It assigns longest projected jobs first to 12 hypothetical slots. The baseline is about 34 minutes serial and 5½ minutes on 12 ideal slots. At three times the work, about 1.7 hours serial or 16 minutes on 12 slots. At ten times, about 5.7 hours or 54 minutes. These are sensitivity estimates, not upper bounds. In particular new7 lacks several historical shortcuts and can grow much more. Fresh Python startup, memory pressure, broad prime scans, unequal cores and other workloads are excluded. Recalibrate on complete long rows before relying on a wall-clock estimate.

From this directory, the following commands only regenerate the inventory and run bounded controls and pricing.

```sh
py="$HOME/.cache/lefttosolve470/python/bin/python"
nice -n 20 "$py" -B replay.py inventory
nice -n 20 "$py" -B replay.py smoke
nice -n 20 "$py" -B price.py
```

To reproduce the standard suite in a fresh results directory, run `replay.py one INDEX` once per index 0 through 350. Each invocation uses one process, reserves an exclusive partial file, and publishes only after the entire stack empties. Verify the full set with `replay.py verify`. Records bind both source hashes, inventory, Python and python-flint versions. Preserve interrupted partials for inspection before restarting a job. A detected equality needs mathematical review and never automatically implies an odd weird number. This package does not schedule jobs.
