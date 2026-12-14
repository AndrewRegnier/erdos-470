# Thirteen-prime intrinsic affine tails at core 15

No intrinsic affine tail with exactly thirteen distinct primes and arbitrary positive exponents above $m=15$ has the prescribed affine excess. This extends the previous twelve-prime exclusion. In particular any witness from the intrinsic affine aperture at this core needs at least fourteen distinct tail primes. [Intrinsic construction and earlier bound](affine_gap_four_near.md) · [Exact checker](fifteen_thirteen.py)

## Shift and support bounds

At shift $s=12$ the target excess is 42. With $n=15k$ and $\gcd(15,k)=1$, the equation is
\[
 4\sigma(k)-5k=7.
\]
The eligible tail primes are 29, 31 and the primes above 42. For $s=24$, the thirteen smallest eligible primes start with $37,41,43,47$, followed by the primes above 54. For $s\ge36$, every tail prime is at least 49. The checker verifies that the saturated product of the first thirteen eligible primes at $s=24$ falls below $5/4$, as does the product over the thirteen smallest primes at least 49. Hence only $s=12$ can reach abundance.

For this shift it is necessary that $\gcd(\sigma(k),35k)=1$. Reduce the equation modulo 5, modulo 7, and modulo each eligible prime dividing $k$. At any partially specified support, each local geometric sum must therefore be coprime to 35 times the currently specified support product. Raising a local exponent past every value violating this condition loses no solution. If a prime is added to the support, retest this condition for the existing factors. An incompatible fixed exponent excludes that box, and an incompatible open exponent advances to the next permitted value. [Local coprimality condition](fifteen_candidate.md)

The support enumeration stops after the smallest twelve primes. At each step the smallest eligible primes that can fill the remaining slots give an upper bound because $p/(p-1)$ decreases with $p$. There are 15,206 twelve-prime prefixes with room for abundance under that bound. The prefix traversal is finite because even the eleven smallest eligible primes saturate strictly below $5/4$. By contrast, some twelve-prime prefixes saturate above $5/4$, so the same argument alone would leave the last prime unbounded.

## Exponent boxes and the last prime

For the minimum actual tail prefix value $K$ in a box let $A=4\sigma(K)$ and $B=5K$. Let $U/V$ be the upper ratio obtained from $A/B$ by replacing each open prime-power index by $p/(p-1)$. If $A\ge B$, check the target at that point when the full support is present. No strict extension of that point can solve the equation. Indeed increasing a prime exponent sends the old difference $\Delta=A-B$ to $p\Delta+4\sigma(K/p^a)$, where $p^a\parallel K$. Appending a prime sends it to $p\Delta+4\sigma(K)$. The added term is larger than seven for the twelve- or thirteen-prime prefixes in this search.

With one unknown prime $q$ and $A<B$, put $D=B-A$. Its exponent-one extension of the current minimum prefix gives difference $A-Dq$. If that difference exceeds seven, every allowed increase still exceeds seven. Thus
\[
 q\ge\left\lceil\frac{A-7}{D}\right\rceil.
\]
When $U<V$, saturation at the unknown prime also gives $q<V/(V-U)$. If this interval contains no eligible prime, discard the box. If it contains exactly one, insert that prime and continue the exponent search with the expanded coprimality condition. Otherwise split an open exponent into its minimum value and the branch from its next admissible value onward. Choose the prime whose next power is smallest.

When all twelve exponents are fixed, the last prime at exponent one must equal $(A-7)/D$. At exponent $a\ge2$ the equation can be written
\[
 (A-Dq)q^{a-1}+A\sigma(q^{a-2})=7,
 \qquad (B-Dq)q^a=A+7(q-1).
\]
The first equality forces $q>A/D$ since $A>7$. The second forces $q<B/D=A/D+1$. There is at most one integer prime candidate, and the second equation gives its only possible exact power. For a complete support with just one open exponent, the same geometric-series identity solves for its exact power by one division.

The exponent recursion terminates. On an infinite branch, the set of open exponents and the presence of the last prime would eventually stabilize. Selecting the smallest next power makes every exponent still open tend to infinity and makes $A/B$ tend to $U/V$. If $U>V$, the actual lower ratio would eventually cross one. If $U\le V$ and the prime support is complete, the upper test already excludes the box. If the last prime is missing then $U=V$ is impossible: the largest open prime divides $U$ and none of the factors in $V$. For $U<V$, the lower bound on $q$ converges from below to $U/(V-U)$, while the strict upper bound is $U/(V-U)+1$. Eventually at most one integer remains, so the last-prime interval cannot stay open along that branch.

## Completed replay

Run `python research/erdos470/fifteen_thirteen.py --jobs 6` with python-flint installed. The run completed all 15,206 prefixes with 39,502,440 exponent boxes and zero hits. It discarded 8,224,083 boxes at the lower endpoint and 7,789,122 at the upper endpoint. It found 2,023,086 empty last-prime intervals and 3,427,034 single-prime intervals, and checked 5,740 exact last-prime problems and 1,754 equations for the last open exponent of a fixed support. The traversal allows arbitrary exponents and uses no squarefree-only exclusion. [Replay checker](fifteen_thirteen.py)
