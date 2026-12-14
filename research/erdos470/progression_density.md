# Density in a progression and an upper bound to attack

Let \(W_{q,a}(X)\) count odd weird integers through \(X\) congruent to \(a\bmod q\); \(W(X)\) counts all odd weird integers. If \(w\) is odd weird, \(s=\sigma(w)\), \(q\ge1\), and both \(w,a\) are coprime to \(q\), then
\[
 \liminf_{X\to\infty} W_{q,a}(X)/X\ \ge\ 1/(16wsq).
\]
The finite form uses \(Y=\lfloor X/w\rfloor, B=16s^2\) and gives
\[
 W_{q,a}(X)\ \ge\ Y/(16sq)-B!-s\sum_{B<d\le Y}1/d .
\]
Both bounds are kernel-checked. They strengthen the previous infinitude-in-units result. [ProgressionDensity.lean](ProgressionDensity.lean)

**Proof chain.** Choose \(k\equiv a/w\bmod q\) coprime to \(B!\). Every block of length \(qB!\) supplies at least \(\varphi(B!)\) such integers. In the desired unit class the number of multiples of \(d\) through \(Y\) is at most \(Y/(qd)+1\); when \(d\) shares a prime with \(q\), there are none. Summing this estimate with weight \(1/d\) bounds how many rough \(k\) fail \(s(\sigma(k)-k)<k\). The surviving multipliers give distinct odd weird \(wk\). The harmonic error is logarithmic. In particular a vanishing lower density in **one fixed odd class modulo a power of two** would disprove existence. The finite estimate also remains informative for varying dyadic moduli with \(q\log X=o(X)\) at fixed \(w\). [Residue count](ResidueCount.lean) · [Multiplier](Multipliers.lean) · [Global count](DensityReduction.lean)

## Computable upper estimates

Choose a finite prime cutoff \(P\), exponent cap \(K\ge1\), and certificate cutoff \(C\). Partition odd integers by \(\min(v_p(n),K)\) for odd \(p\le P\). For an exact entry \(j<K\) the weight is \((p-1)/p^{j+1}\); for a capped entry it is \(p^{-K}\). The density of each box in the positive integers is half the product of its weights, by CRT. Its minimum core is the product of the specified prime powers. If this core is divisible by a certified pseudoperfect number, all members are pseudoperfect. The checker obtains certificates by subset-sum backtracking on odd cores up to \(C\), and checks the distinct proper divisors and their sum before using any certificate.

For another box let \(A\) bound the small-prime part of the abundancy index. Use the exact factor \(\sigma(p^j)/p^j\) for an exact entry and \(p/(p-1)\) for a capped one. Charge the full weight if \(A\ge2\). Otherwise either of the following gives an upper bound on the proportion of the box that is abundant.

1. Write \(k\) for the part of \(n\) supported on primes above \(P\). The conditional mean of \(\sigma(k)/k-1\) is \(T=\prod_{p>P}(1-p^{-2})^{-1}-1\). Abundance requires this quantity on the individual integer to exceed \((2-A)/A\). Charge at most \(TA/(2-A)\) of the box by Markov's inequality.
2. Put \(Z=\sum_{p>P,\ p\mid n}1/p\), \(\delta=1-A/2\), and \(c=1/(P+1)\). Since \(\prod(1-1/p)\ge1-Z\), abundance requires \(Z\ge\delta\). Let \(E_j\) be the sum of \(1/(p_1\cdots p_j)\) over **ordered distinct** tail primes dividing the integer. On \(Z\ge\delta\), each summand at depth \(i\) has at least \(\delta-ic\) remaining reciprocal weight for extension. Thus \(E_j\ge\prod_{i=0}^{j-1}(\delta-ic)\) when all factors are positive. Its conditional mean is at most \(\mu^j\), \(\mu=\sum_{p>P}p^{-2}\). Charge at most the quotient of these bounds. Stop increasing \(j\) when the next factor \(\mu/(\delta-jc)\) reaches one.

For finite collections of tail divisors, the means follow by CRT because their primes do not divide the period of the box. In the first estimate the unconditioned contribution from reciprocal divisors \(d>H\) is at most \(\sum_{d>H}1/d^2\), uniformly in the counting cutoff. In the second, tuples with a prime above \(H\) contribute at most \(j\mu^{j-1}\sum_{p>H}1/p^2\) unconditionally, using \(\lfloor X/(p_1\cdots p_j)\rfloor\le X/(p_1\cdots p_j)\). Each fixed box has positive density; divide by that density before letting \(H\) increase. This justifies using the infinite tail in an upper-natural-density bound.

The program rounds all probabilities **upward**. It bounds products beyond 2,000 by the telescoping product over all larger integers and bounds the omitted inverse squares by the integral test. With \(P=29,K=3,C=100000\), it finds 47 seeds and gives
\[
 \overline d(W)\le
 \frac{2245310135930874662061871744268359}{1692509373885782294556882918750000000}
 < 0.001327 .
\]
The first-moment estimate alone gives an upper bound of 0.008771 with the same boxes. Ordered distinct moments materially reduce the cost of boxes far below abundance. These are upper densities among *all* positive integers. They are exact-arithmetic bounds from ordinary mathematics, with no claim of optimality. [Reproducible program](density_upper.py)

~~~sh
python3 density_upper.py 19 3 100000
python3 density_upper.py 29 3 100000
~~~

The inherited 61-smooth theorem supplies another exclusion immediately. If the 61-smooth part of a box minimum is nondeficient, that divisor is perfect or pseudoperfect, so every member is pseudoperfect. Run `python3 density_upper.py 29 3 100000 --smooth61`. The upper density bound improves to
\[
 \frac{102983371711508566545437714012779}{80595684470751537836042043750000000}<0.001278.
\]
The original estimate above is independent of that external computation.

## What would close the chain?

If the infimum of the upper estimates over increasing cutoffs is zero, the global lower-density theorem gives the disproof. A fixed list of pseudoperfect divisors cannot achieve this. For *any* finite list of integers greater than one, there is a full arithmetic progression of odd abundant integers divisible by none of them. The Lean construction uses squarefree numbers on primes above an arbitrary cutoff, with arbitrarily large abundancy. The listed-divisor sieve still has to decide whether the remaining abundant integers have other representations. [RoughAbundance.lean](RoughAbundance.lean)

Nor does choosing another odd residue create a bias in any fixed odd-prime valuation box. For fixed power-of-two \(q\ge2\) every such box has exactly the same relative frequency in each odd class, by CRT. New information specific to the target excess or the residue is needed to beat the valuation-box estimate this way.

The next test is to bound the total weight of boxes still close to or above abundance *without* an available pseudoperfect divisor. The exact three-layer lemma can sometimes certify such a core by counting missing transfer parameters. An unbounded estimate on this weight would advance the disproof; one extra numerical cutoff alone would not establish it. [Three layers](FirstGapLayers.md)

## Which exact cores dominate the tail estimate?

For \(P=61\) the smooth exclusion permits an adaptive calculation using all exponents. For an actual 61-smooth index \(A\), define \(g(A)\) to be zero on \(A\ge2\) and the optimized ordered-moment bound on \(A<2\), with the program's stated upward rounding for \(\mu\). Its integral over odd integers is an upper bound for the odd weird density. In any exponent box with minimum index \(L\) and saturated index \(U\), the integrand is zero if \(L\ge2\), lies between \(g(L)\) and \(g(U)\) if \(U<2\), and otherwise lies between zero and one. Split a free exponent between its current value and the next-or-larger values, weighting the branches by \((p-1)/p\) and \(1/p\). The priorities only affect the order. The interval endpoints are rounded outwards and summed over **all** boxes, including those still ambiguous. After 10,000 splits the integral is in \([0.000472872,0.000560085]\). Its positive lower endpoint is a limitation of this estimator alone. It gives no lower bound on the density of odd weird numbers. [Quadrature](smooth_density.py)

The two leading small cores are 315 and 1155. The core \(m\) means the *entire* 61-smooth part; its natural density is \(w_m=m^{-1}\prod_{p\le61}(1-1/p)\), including prime two. Set \(s=\sigma(m),d=2m-s>0\). For every tail prime \(p\) with \(s-dp\ge0\), test whether the divisors of \(m\) attain \(s-dp\). A positive answer certifies \(mp\) pseudoperfect by complementation: the divisors used are proper in \(mp\). If all primes in \((61,Q]\) pass, then an odd weird number with this core avoids all of them. Its allowed fraction is at most
\[
 w_m\prod_{61<p\le Q}(1-1/p)\,g_Q(s/m),
\]
where \(g_Q\) uses only the tail above \(Q\). These exact-core events are disjoint. Subtract the proven gain over their original integral contribution, rounding each gain downwards. The first 58 tail primes through 384 all pass at 1155; that core alone saves 88,580 billionths. At 315 the cutoff is 104 and the saving is 68,119 billionths. On cores through 100,000 there are 44 positive rounded improvements, totaling 197,761 billionths. The result is
\[
 \boxed{\overline d(W)\le 0.000362324.}
\]
This calculation uses the ordinary 61-smooth exclusion, integer subset sums, and the finite-moment bounds above. It is separate from the kernel-checked lower-density theorem. An independent exact computation reproduced the 1155 correction. [Core corrections](anchor_density.py)

~~~sh
python3 smooth_density.py 61 10000
python3 anchor_density.py 100000 10000
~~~

The seven-prime computation independently closes the first unrepresentable excess window above 624 at anchor 315 for **all exponents** through seven distinct fresh primes. It eliminates one potential witness family. It does not eliminate all weird extensions of this core in the density calculation: the actual excess can exceed the smallest tail prime. [Seven-prime proof](anchor_gap.md)

For each of 315 and 1155 the calculation also splits on the **least allowed** tail prime through a finite threshold. If it is p, the probability of exact exponent one after excluding earlier primes is (p−1)/p²; higher exponents have probability 1/p² and are admitted in full. At exponent one the new core is mp. Test its next fresh primes by the same subset-sum criterion, then recompute its remaining rough-tail score. The event with no first prime through the threshold retains the original core, with the new tail cutoff. These branches are disjoint. Taking the best of the tested thresholds is valid because each gives an upper bound for the whole event. Splitting through 587 at 315 saves a further 61,662 billionths, and through 1999 at 1155 saves 17,594. The combined upper density is **0.000283068**, or 70,767/250,000,000. Reproduce with `python3 anchor_density.py 100000 10000 --second-layer`.

A separate uniform argument now shows the deficient-core contribution tends to zero as the support grows, using squarefree-index separation. The remaining asymptotic question is the weight of the weird smooth cores. [Reduction and proof](smooth_core_reduction.md)
