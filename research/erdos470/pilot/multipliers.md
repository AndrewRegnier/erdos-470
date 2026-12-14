# A simultaneous crossing need not have a common deficit

The missing implication in [the three-prime crossing reduction](../small_prime_profile_crossing.md) cannot follow from the layer equations alone, even with genuine divisors and all three crossings. The even weird number 70 is an explicit counterexample to the claim that the three representations can be chosen with a common deficit. In fact, its possible deficits for 5 and 7 are disjoint. This is an **even surrogate**; it neither constructs nor excludes an odd weird number.

For a weird integer $w$ and a prime $p$, put $m=w/p^{v_p(w)}$. Let $A$ be the subset sums of the proper divisors of $w$, and $B_p$ the subset sums of all divisors of $m$. Then the possible deficits in representations of $pw$ are exactly
\[
 H_p=\{h\in\{1,\ldots,w\}: w-h\in A,\quad ph\in B_p\}.
\]
Indeed, the divisors of $pw$ divisible by $p$ are exactly $p$ times the divisors of $w$; the proper ones correspond to proper divisors of $w$. The remaining divisors are precisely those of $m$. Their two sets are disjoint. In a representation the scaled contribution is $pa$ with $a\le w$; weirdness rules out $a=w$, so $h=w-a>0$. Conversely any such two subset sums provide a proper-divisor representation of $pw$. This criterion handles both $p\mid w$ and $p\nmid w$ and applies to odd $w$ without further assumptions.

For $w=70$, the proper divisors are $1,2,5,7,10,14,35$; they sum to 74 but cannot sum to 70, since that would require their complement to sum to 4. The exact criterion gives $H_5=\{2,3\}$ and $H_7=\{1\}$. For 5, the unscaled divisors are $1,2,7,14$, whose subset sums divisible by 5 are only 0, 10, and 15; both positive possibilities match old deficits. For 7, the unscaled divisors are $1,2,5,10$, and their only positive subset sum divisible by 7 is 7, which matches old deficit 1. For 3, deficit 1 works: $69=1+2+7+10+14+35$, while $3=1+2$ is a sum of divisors of 70. Thus all three sets are nonempty, but their intersection is empty.

Reproduce the exhaustive finite subset calculation with `python3 research/erdos470/pilot/multipliers.py`. The earlier [prescribed-multiplier argument](../prescribed_multipliers.md) also gives the three flips at 70; this calculation strengthens that example by excluding a common deficit for *every* possible choice of representations. Any argument forcing a common deficit in the odd setting must use additional structure beyond the general decomposition and simultaneous nonemptiness. Whether oddness supplies such structure is unresolved here.
