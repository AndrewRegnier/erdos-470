# A counting criterion for the existence question

Write \(W(X)\) for the number of odd weird integers in \([1,X]\). If \(w\) is any odd weird integer, \(s=\sigma(w)\), and \(A=w(16s^2)!\), then \(X\le 16wsW(X)\) at every multiple of \(A\) and \(X<16wsW(X)+A\) at every integer cutoff. In particular,
\[
 \liminf_{X\to\infty} W(X)/X\ \ge\ 1/(16ws).
\]
Consequently, a subsequence along which \(W(X)/X\) tends to zero would settle Erdős 470(i) negatively. The remaining upper-bound problem is to prove that for every positive integer \(c\) and every bound \(H\), some \(X>H\) satisfies \(cW(X)<X\). The counting inequalities and this implication are checked in Lean in [DensityReduction.lean](DensityReduction.lean). Benkoski and Erdős used multiplicative methods to study the density of weird numbers. [On weird and pseudoperfect numbers](https://doi.org/10.1090/S0025-5718-1974-0347726-9)

## Which multipliers preserve weirdness?

For \(k\) coprime to \(w\), suppose \(s(\sigma(k)-k)<k\). The divisors of \(wk\) of the form \(kd\), with \(d\mid w\), sum to \(ks\). All other divisors have total \(s(\sigma(k)-k)<k\), by multiplicativity. In a representation of \(wk\) by distinct proper divisors, the contribution from the second group must be divisible by \(k\); hence it is zero. Dividing the remaining representation by \(k\) would represent \(w\) by its proper divisors. Abundance passes to multiples. This multiplier lemma and the resulting equivalence between existence and infinitude are checked in Lean in `Multipliers.lean`.

## How many odd multipliers satisfy it?

Set \(B=16s^2\) and consider integers \(k\) with no prime divisor at most \(B\). They are odd and coprime to \(w\). Set \(M=B!\). In each complete block of length \(M\), the proportion of these integers is \(\delta=\varphi(M)/M=\prod_{p\le B}(1-1/p)\). Including all odd integers from 3 to the largest odd integer \(J\le B\) in place of the odd primes only decreases this product. For odd \(j\ge3\),
\[
 (1-1/j)^2\ge (j-2)/j .
\]
The squared product telescopes, giving \(\delta\ge1/(2\sqrt J)\ge1/(2\sqrt B)\).

For one of these rough integers, \((\sigma(k)-k)/k=\sum_{d\mid k,\ d>1}1/d\) has only terms with \(d>B\). Its sum over all rough integers \(k\le Y\) is at most
\[
 \sum_{B<d\le Y}\frac{\lfloor Y/d\rfloor}{d}
 \ \le\ Y\sum_{d>B}\frac1{d^2}\ \le\ Y/B.
\]
The number failing the strict multiplier condition is therefore at most \(sY/B\). When \(Y\) is a multiple of \(M\), at least \(Y(1/(2\sqrt B)-s/B)=Y/(16s)\) multipliers succeed. Their distinct multiples by \(w\) yield the bound at cutoffs divisible by \(A=wM\). Rounding a general cutoff down to the preceding multiple of \(A\) gives the additive error.

## Congruence classes and prime denominators

If an odd weird integer \(w\) exists, then for every modulus \(q\) coprime to \(w\) and every unit \(a\bmod q\), there are arbitrarily large odd weird integers congruent to \(a\bmod q\). Choose a prime \(p>\sigma(w)\) in the class \(a/w\bmod q\), using Dirichlet's theorem. The multiplier lemma gives the witness \(wp\). In particular, one can fix any odd residue modulo any power of two in a nonexistence proof.

One can also require the reduced denominator of the abundancy index to be prime. Choose \(p>\sigma(w)\) with \(p\equiv-1\pmod w\). Then \(w\mid\sigma(w)(p+1)=\sigma(wp)\), and \(p\nmid\sigma(wp)\). Consequently \(\gcd(wp,\sigma(wp))=w\) and the reduced denominator is \(p\). These witnesses have \(w\) as a proper divisor. Both assertions are checked in `Multipliers.lean` against the pinned Mathlib revision. Conversely, every weird number with prime reduced denominator $p$ has a canonical weird divisor $n/p$. [Checked descent](PrimeDenominatorDescent.lean) · [Effect on the reduced denominator](prime_denominator_descent.md)

The quantitative lower bound now holds in every unit progression coprime to the witness. An exact-arithmetic upper sieve attacks the remaining counting estimate. [Progression proof and upper sieve](progression_density.md)

## Sharp order of the rough-multiplier lower bound

For $s=\sigma(w)$, $q$ coprime to the odd weird witness $w$, and a unit residue $a$, the improved lower density is at least
\[
 \frac{1}{2wq}\prod_{p\le s,\ p\nmid q}\left(1-\frac1p\right).
\]
The earlier rational bound is still available without analyzing a prime product. The kernel now checks the stronger main term at every cutoff, with an explicit logarithmic error for fixed $w,q$. Its proof counts the rough residue classes before estimating the contribution of large divisors. Among the possible reciprocal divisors, only odd $d>s$ occur. Summing $1/d^2\le(1/(d-1)-1/(d+1))/2$ on these odd $d$ costs at most $1/(2s)$. Markov's inequality therefore retains at least half the rough class in the limit. [SharpMultiplierDensity.lean](SharpMultiplierDensity.lean)

In ordinary asymptotic form this method is nearly optimal for its own sufficient condition. Every successful multiplier has no prime divisor $\le s$. Conditional on roughness and on a unit progression, the mean proper-divisor reciprocal sum is exactly
\[
 \prod_{p>s,\ p\nmid q}(1-p^{-2})^{-1}-1.
\]
For each fixed divisor term the formula follows by CRT, and the unconditional tail after truncation at $Z$ is at most $\sum_{d>Z}d^{-2}$. Taking the cutoff limit first and then $Z\to\infty$ proves the identity. By the Chebyshev upper prime-counting estimate and partial summation the Euler product minus one is $O(1/(s\log s))$, uniformly in $q$. Thus a fraction at least $1-O(1/\log s)$ of the rough multipliers satisfies the sufficient condition. Mertens' product theorem gives the global main order $1/(w\log s)$ and the asymptotic factor $e^{-\gamma}$ from the rough product. These prime-distribution asymptotics have ordinary proofs here; the finite Lean theorem does not depend on Mertens. The missing upper estimate for all odd weird numbers remains open.

## A fixed squarefull part suffices

Let $H(n)$ be the product of the full exact prime powers in $n$ whose exponent is at least two. An odd weird witness $w$ forces positive lower density among odd weird numbers with $H(n)=H(w)$, at least $1/[16w(\sigma(w)+1)]$. Take the rough multiplier cutoff $16(\sigma(w)+1)^2$ and remove both multipliers that violate the abundancy bound and those divisible by a prime square. The second loss costs at most $Y/B$ at roughness cutoff $B$. A coprime squarefree multiplier leaves $H$ unchanged. Therefore a disproof needs only a zero-lower-density subsequence **for each fixed squarefull part separately**. The cutoffs may depend on $H$; no uniform bound in $H$ is needed. The missing upper estimate covers arbitrary squarefree cofactors, including nonprimitive numbers. [Checked finite bounds and disproof implication](SquarefreeMultiplierDensity.lean)

The Benkoski–Erdős gap threshold is sharp for arbitrarily rough squarefree multipliers. Its proof gives a disproof criterion via abundancy of primitive pseudoperfect integers. [Threshold and criterion](sharp_flip.md)
