# Single-excess refinement for the seven-prime branch with 7 present

Use the hypotheses and primes 3,7,p,r,t,u,v from [sevenbranch.md](sevenbranch.md), or the application to all odd weird numbers having seven distinct prime factors in [rankseven.md](rankseven.md). Here E=σ(N)−2N.

## Local tests and terminal equation

In each search the target E is fixed. The local gcd test uses the product F of exactly fixed local sums, and the product n of minimum powers in the current box. A proposed exponent a at an open q requires gcd(2n,F σ(q^a)) dividing E. Odd exponents require gcd(2n,F(q+1)) dividing E because q+1 divides every such local sum. In the E=26 rows, p=11 and r≥29, hence 13 does not divide N. Consequently 13 cannot divide σ(N), excluding local sums divisible by 13 and odd exponents at primes −1 modulo 13. The local skips have bounded iteration counts, after which the ordinary search continues even if another skip would be possible.

The faster search uses the signed sieve's deficiency and saturation bounds with a strict upper bound at positive E. With k fresh primes left and current saturated index U/V below two, the first fresh prime z satisfies (2V−U)z<2kV. Its k remaining factors have index product strictly below (z/(z−1))^k. At the minimum corner with product n, sum s and deficiency d, n z must still be deficient when k>1. With k=1 use s−dz≤E. If the last prime must have exponent at least two, use s+z(s−dz)≤E as well. A nondeficient corner only has to be checked for equality, because every subsequent single exponent increase multiplies the excess by the prime and adds a cofactor divisor sum greater than E. Here the initial support always includes 3,7,p,r, and even removing any one leaves a product greater than 26.

With the prefix fixed and the last prime still missing, z must divide s−E, by reduction modulo z. If all primes are present, with a single open exponent a at q and N=m q^a, let S=σ(m). The exact equation becomes

    (q S − 2m(q−1)) q^a = S + E(q−1).

The right-hand side is positive. Thus the coefficient must be positive, the quotient must be integral and it must be the minimum power times an allowed power of q. The implementation stops on such a match. The remaining splits partition each exponent into its minimum and all strict successors, or enumerate the complete permitted prime interval. Budget limits and exceptionally wide ranges give open rows. Only rows marked complete are used. These are computer-assisted arguments with no Lean kernel verification.

## Replays

Use Python with python-flint and assertions enabled in this directory.

    python -B sevennew.py 14 3500000
    python -B sevennew26.py 26 2000000
    python -B sevennewfast.py 16000000 19,23,14 17,19,14
    python -B sevennewfast.py 12000000 11,37,26 11,31,26 11,29,26

The [initial 14 search](sevennew14.log) clears (17,23). The [initial 26 search](sevennew26.log) clears (11,41), (11,43), (11,47). The [fast 26 search](sevennewfast26.log) clears (11,37) and (11,31).

The [last 26 search](sevennewprune26.log) clears (11,29) in 11,848,321 visited boxes. The [refinement](sevennewprune.py) checks the prime interval before normalizing exponents. A short interval with no prime is discarded immediately. When at most one prime is missing it tests local skips only on the first power selected for splitting. Untested powers remain unrestricted. Prime-enumeration thresholds only affect branch order.

    python -B sevennewprune.py 120000000 11,29,26

**Consequently E=26 is excluded throughout the seven-prime problem**, conditional on the reduction in rankseven.md. In its sector with second prime 5 the prior list already omits 26, and in the sector with second prime 7 these are the six remaining pairs. The proof uses neither a bound on N nor an exponent cutoff.

## When E=14

Here σ(N)≡2 modulo 3 and σ(N)≡0 modulo 7. Every local sum must be nonzero modulo 3. A prime l≡2 modulo 3 therefore has even exponent, and its local sum is 1 modulo 3. A prime l≡1 modulo 3 must have length a+1 not divisible by 3. At 3 the local sum is 1 modulo 3. Thus if the fixed product of local sums is not 2 modulo 3, some open prime must be 1 modulo 3.

At least one local sum must supply a factor of 7. For a prime l other than 3 and 7 the possible cases, before considering the minima, are

* l≡1 modulo 7, requiring length divisible by 7,
* l≡6 modulo 7 and l≡1 modulo 3, requiring even length,
* l≡2 or 4 modulo 7 and l≡2 modulo 3, requiring length divisible by 3.

Indeed the remaining residues 3 and 5 have order 6 modulo 7, so the length would be both even and divisible by 3, impossible in either class modulo 3. The base 3 can supply a factor of 7 at lengths divisible by six. The base 7 never does. If the fixed local product lacks this factor, at least one free prime must be a possible supplier. [The E=14 solver](sevennew14.py) invokes these rules only when all prime identities are known, including when testing a proposed last prime.

    python -B sevennew14.py 70000000 19,23,14 17,19,14

The [E=14 refinement](sevennewprune14.log) clears (19,23) in 22,389,080 visited boxes and (17,19) in 45,384,368. Together with (17,23), this **excludes E=14 throughout the seven-prime problem** under the inputs in rankseven.md. The second-prime-5 sector already excluded 14.

## When E=18

    python -B sevennewprune.py 4500000 13,31,18 13,29,18 13,23,18 13,19,18 19,23,18

The [E=18 run](sevennewprune18.log) clears (13,31) and (13,29) in 3,079,533 and 1,370,024 boxes respectively.

The [extended search](sevennew18.py) can use a further test when 27 divides the minimum product n and 9 divides the fixed local product F. Then σ(N)≡18 modulo 27, so all remaining local sums are units modulo 3. Unless an open prime is 1 modulo 3, every such sum is 1 modulo 3. In this case F must itself be 18 modulo 27. This rule is applied only on the whole support. The [run](sevennewmore18.log) clears (19,23) in 7,751,012 boxes.

    python -B sevennew18.py 30000000 19,23,18 13,23,18 13,19,18

## Smallest excesses

    python -B sevennewprune.py 4000000 13,31,2 13,31,6 13,29,2 13,29,6 17,23,2 17,23,6 11,47,2 11,47,6 11,43,2 11,43,6

[The small-excess search](sevennewsmall.log) clears both 2 and 6 for (13,31), (13,29), (17,23), (11,47) and (11,43). Combined with the checks above these pairs are fully excluded.

The [continuation](sevennewsmall2.log) uses

    python -B sevennewprune.py 9000000 11,41,2 11,41,6 11,37,2 11,37,6 11,31,2 11,29,2

This continuation also closes (11,41) entirely, and eliminates E=2 for (11,37) and (11,31).

## Two fresh prime test

The [two-prime extension](sevennewpair2.py) sieves odd prime candidates z for the next-to-last prime, and considers exponent one and exponents at least two separately. In each class let S,D be the divisor sum and deficiency at minimum powers including z, and J/K the index upper bound including z. With original minimum divisor sum s and index bound U/V the two choices are

    S = s(z+1),    J/K = U(z+1)/(Vz)
    S = s(z²+z+1), J/K = Uz/(V(z−1)).

If D≤0, the last prime would increase the excess past the target. If B=2K−J≤0 the ordinary search is invoked. Otherwise a final prime w at exponent one requires (S−E)/D≤w<J/B. At exponent at least two it requires S/D<w<2K/B and S+w(S−Dw)≤E. Indeed the quadratic at the minimum cannot already overshoot. Since S>E, the inequality requires w>S/D, and the quadratic decreases there. Thus it suffices to test this inequality at the largest permitted integer. If either interval still has a prime candidate passing the necessary tests, the standard recursion checks all exponents for z. The sieve of odd z marks multiples starting at the larger of the square of the sieving prime and the first odd multiple in the interval.

    python -B sevennewpair2.py 20000000 11,37,6 11,29,2
    python -B sevennewpair2.py 60000000 13,23,18

The [two-prime run](sevennewpair2.log) eliminates (11,37,6) in 5,161,886 boxes, fully closing this pair.

[The reconciliation](sevennewaudit.py) independently tests the modulo-7 supplier classes by recurrence modulo 21 and compares 50 segmented intervals with individual FLINT primality tests, then reads the supplied sevennew*.log files and subtracts only rows explicitly marked complete from the 15-pair input. It checks the accounting, not the search code.

    python -B sevennewaudit.py

[The same run](sevennewpair2.log) also excludes E=2 for (11,29) in 11,326,486 boxes, and the [E=18 continuation](sevennewpair18.log) excludes (13,23) in 14,636,127 boxes. The remaining (13,19) E=18 replay uses

    python -B sevennewpair2.py 80000000 13,19,18

The [E=2](sevennewfinal2.log) and [E=6](sevennewfinal196.log) rows for (19,23) clear in 737,283 and 2,940,077 boxes. The [last E=6 row](sevennewfinal6.log) for (11,31) clears in 13,444,633 boxes. Both pairs are fully excluded.

    python -B sevennewpair2.py 25000000 19,23,2
    python -B sevennewpair2.py 25000000 19,23,6
    python -B sevennewpair2.py 25000000 11,31,6

## Final scope of this pass

The [last E=18 run](sevennewfinal18.log) reached its 80-million-box budget at 669.7 seconds and remains open. There is no exclusion inferred from its progress. Under the initial hypotheses only the following 12 triples remain, down from 44.

| p | r | possible E |
|---|---|---|
| 11 | 19,23 | 2,6 |
| 11 | 29 | 6 |
| 13 | 19 | 2,6,18 |
| 13 | 23 | 2,6 |
| 17 | 19 | 2,6 |

With the second-prime-5 sector as reported in rankseven.md, the combined seven-prime excess list is contained in {2,6,7,11,18,22}. Other reductions might narrow that list further. No candidate in this table is asserted to exist.
