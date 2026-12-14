# Exact continuation for the last excess-18 row

Under [the previous reduction](sevennew.md), E=18 requires support 3,7,13,19,t,u,v. **Every remaining candidate is divisible by 3⁶·7³·13²·19² = 15,255,117,423.** This is a computational implication, with no Lean check. The arithmetic below further limits the large powers of 13.

## How to resume a deterministic traversal

[The 80-million-box log](sevennewfinal18.log) records an exact state at entry to node 80,000,000. In the same deterministic traversal, follow the path to that node by skipping any child whose exponent box cannot contain the recorded state. Fixed powers must match, and a flexible minimum must divide the recorded power. These necessary conditions suffice for a safe resume because the code insists on reaching exact equality before declaring a continuation. Every descendant refines the existing support and raises or freezes its powers. Thus a subtree rejected on the way cannot contain that entry. The branching rules separate supports or disjoint exponent ranges, and the only single-child changes are strict minimum increases. Hence the state cannot have occurred in a different branch. Upon equality, replay that node inclusively and all subsequent DFS siblings. All earlier nodes were executed before the log entry. This argument relies on the original run using the same deterministic source, and an uninterrupted replay is preferable for independent verification.

[The continuation](sevencont.py) reached equality after skipping 402 subtree roots, then reached [another logged state](sevencont.log) after 5,000,000 counted visits including a few replayed ancestors. The continuation was intentionally interrupted after this entry to fork the remaining traversal. [The splitter](sevenfork.py) applies the same path recovery to the second state. This time it saves the entry and unvisited siblings as roots, instead of running them immediately. The internal '35 complete' line refers only to the path extraction, not a mathematical exclusion. [The frontier check](sevenfrontcheck.py) verified that all 15,046 roots contain the displayed factor. The first 15,044 have at least five primes. Their minimum product is at least 704,253,403,140,346,650,609,837. The two final roots are

* x=6, y≥3, a≥4 even, b≥2
* x≥7, y≥3, a≥2 even, b≥2

where x,y,a,b are exponents of 3,7,13,19. Run python -B sevenfrontcheck.py and python -B sevenfork.py j for j=0,1,2 with python-flint. The logs on disk supply the path targets. To reproduce the prefix from scratch, rerun sevennewpair2.py 80000000 13,19,18 and sevencont.py through its first 5,000,000 visit print, checking equality with the recorded states. The three parts use the same pair sieve with the additional modulo-27 test from sevennew.md. Only a final line starting with part and giving status complete proves exclusion for the corresponding part.

## Arithmetic refinements

Since E is coprime to 7,13,19, none divides any local divisor sum. Thus x+1 is not divisible by 3 (order of 3 modulo 13), y+1 is not divisible by 3 (order of 7 modulo 19), and a must be even (13≡−1 modulo 7). In particular 7 supplies no factor of 3 to σ(N), and since 27 divides N, the local sums at 13,19,t,u,v must supply exactly two factors of 3 altogether.

If a≥4, then x=6 or else y=3 and x belongs to {7,9}. Indeed the prefixes with exponent tuples (7,4,4,2) and (10,3,4,2) are both abundant, and x=8 is excluded above.

## Lower bounds from the leftover roots

**E=18 forces t≥1693 and N≥5,964,188,484,441,712,675,896.** The first 15,044 roots have t≥2999 and already exceed the asserted size by the direct [frontier check](sevenfrontcheck.log). At either four-prime root let m be its minimum product, s=σ(m), D=2m−s. Deficiency of mt gives t>s/D. The two (m,s) pairs are (2,578,114,844,487, 5,153,941,381,200) and (45,765,352,269, 91,476,576,000), giving t≥2267 and t≥1693 respectively. Because N is divisible by mtuv and the divisor-sum index increases under divisibility,

    (s/m)(1+1/t+1/u+1/v) < σ(N)/N = 2+18/N < 2+1/m.

Thus 3/(tuv)^(1/3) ≤ 1/t+1/u+1/v < (D+1)/s and N > m(3s/(D+1))³. The floors of the right sides are 795,318,599,931,266,896,758,258 and 5,964,188,484,441,712,675,895 respectively. This step uses exact arithmetic and AM–GM.

The abundant tuples above have excesses 23,619,744,426 and 3,263,406,306 respectively. The prefix search advances by exact arithmetic. The original missing E=18 case remains open unless every residual root has a completed exclusion.

The short experiment ended with part 0 at its 13-million-box budget and parts 1 and 2 intentionally interrupted after 10-million and 5-million-box progress entries respectively. No part was treated as closed. The evidence for the displayed restrictions uses only the common frontier before these three experimental runs.
