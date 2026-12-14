# Recovering the base from the moving gap

Pick an odd center $x$ and three fresh primes at $x+c$, choosing three offsets in $\{-2,2,4,8\}$. Write $A$ for the divisor sum of their product, $B$ for their product, and let $q$ be a fourth fresh prime of exponent one. Now solve for an odd deficiency-six core $m$ and the far prime. The desired excess is $m+x$, with $x-m>4$ and $q>m+x$. The exact identity is
\[
 m[(2A-1)+2(A-B)q]=6A(q+1)+x.
\]
Put $d_0=2A-1$, $d_1=2(A-B)$. Factor the single positive integer
\[
 (d_0+d_1q)(6A-md_1)=6Bd_0-(x+3)d_1.
\]
This recovers **all** positive eligible $q,m$ at the chosen center, before checking $\sigma(m)$ or any numerical bound on $q$. Across all odd centers $x\le100001$, 1,289 prime triples occurred, and zero integral pairs met the size, parity and gap conditions. [Inverse checker](affine_gap_inverse.py) · [Witness theorem](AffineGapWitness.lean)

There is a structural obstruction to choosing $m$ and $q$ as rational functions of $x$. The right-hand polynomial is irreducible over the rationals in all four squarefree patterns. A polynomial divisor $d_0+d_1 q$ of positive degree must therefore be proportional to the full sextic. The complementary factor would be constant, but $6A$ has a nonconstant remainder modulo $d_1$ in each pattern, whereas $6A-md_1$ must be constant. A rational function taking integer values at arbitrarily large integers must be a rational polynomial: polynomial division leaves a remainder tending to zero, and polynomial values lie on a fixed rational lattice. The checker repeats the polynomial-divisor test with near exponents through four; all 256 polynomials were irreducible and no admissible parametrization occurred. This does not exclude isolated integer factorizations, or a parametrization on a nonlinear subsequence of centers. [Polynomial checker](affine_gap_polynomials.py) · [All-exponent affine-slope obstruction](affine_gap_slopes.md)
