# Two fresh prime powers over a fixed core

For each of the 90,608 distinct integers m in sweep.csv, no integer m p^a q^b is weird for distinct odd primes p < q coprime to m and positive integers a,b. The calculation uses no size cutoff or lower bound on p other than odd primality. This is a proof by exact calculation, with the layer insertion step separately formalized in Layer.lean. The full enumeration has not been checked in Lean.

The list comes from all literal two-tail cases recognized by coverage.py, taking each slot at its displayed minimum exponent. For a variable slot this proves only that particular exponent. The 18,336 distinct fully fixed prefixes account for 56,478 distinct literal boxes. Several boxes can contribute to one proof or overlap. No inference about the other variable exponents is needed or made.

## Seed and propagation

Put S = σ(m), R = S−m, D = 2m−S > 0. Let the sorted proper divisors d of m have maximum insertion gap G = max(d−sum of earlier d). Find L with subset-sum coverage of [L,R−L] and put W=R−2L+1. The bitset starts with bit zero, and each insertion ORs in a copy shifted by d. Complement symmetry lets the checker inspect the lower half. The remaining digits are appended only if each d is at most the previous sum minus 2L plus 1. The program retains the initial bitset as a sufficient test for smaller sums.

Use the weights ud for u dividing t and d a proper divisor of m. These are distinct proper divisors of mt by coprimality. When adding a layer u, if the previous weight total plus 1 minus 2L is at least Gu, each digit joins the covered interval to its translate. Indeed ud minus the weight already added in that layer is at most Gu. The new upper endpoint is the new total minus L.

For t=p^a q^b process u=p^i q^j in increasing j and then increasing i, beginning with the seed u=1. A preceding layer v alone guarantees available width at least Wv, since 2L≥1. For i>0 use v=u/p. At i=0,j>0 use v=p^a q^(j−1). Thus Gp≤W and Gq≤Wp^a suffice. The same argument works for t=p^a with just the first test.

The resulting interval is [L,Rσ(t)−L]. For the excess E=Sσ(t)−2mt its upper slack before subtracting L is m(2t−σ(t))≥m, since the index of a product of two distinct odd prime powers is strictly below (3/2)(5/4)<2. Thus E≥L gives a representation of E. For smaller nonnegative E the bitset must supply it. Complementing in all proper divisors gives a representation of mt, which scales to any multiple.

## Exhaustive prime and exponent split

Abundance requires Dp<4m by σ(t)/t < (1−1/p)^−2 and (1−1/p)^2 ≥ 1−2/p. The sieve covers the largest required cutoff. For each p and exponent a let A=mp^a, B=σ(A), C=2A−B. If C≤0, the representation check for A suffices for every larger a and all q,b. Otherwise abundance requires Cq<2A. All q with B−Cq≥L already give a representation at b=1. The checker verifies the width condition up to the entire ceiling and tests all odd candidates in the short intervening range. Composite candidates only add checks.

If Dp>2m, the limiting bound for both powers requires (Dp−2m)q<2m(p−1). This gives a common ceiling for all a. When close enough to the fixed ceiling the program switches to this larger one, retaining the same sufficient representation at the current a for the lower range. On the remaining edge, pair() checks successive corners (i,j) starting at (a,1). For fixed i it either reaches a nonnegative represented excess, covering every larger j, or proves nonabundance even at the infinite q-power limit. In the unbounded i case, after a represented corner it can stop when the limit at infinite p-power and exponent j−1 is nonabundant, or immediately if j=1. Otherwise it advances i. The whole rectangle can also close by the two-power limiting bound. Exhausting a search budget is an unresolved outcome.

## Replay

Run python3 research/erdos470/pilot/coverage.py to rebuild the source index if needed, then python3 research/erdos470/pilot/sweep.py. The CSV includes the minimum source threshold as provenance. The screen itself starts at 3. The proof applies only to rows marked covered.
