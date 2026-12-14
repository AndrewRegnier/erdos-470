# Squarefree excess two through 10⁷⁶

There is no odd squarefree n≤10⁷⁶ satisfying σ(n)=2n+2. This is a computer-assisted exclusion and does not presume any lower bound on the number of prime factors. Such an n would be weird since two cannot be represented by distinct odd positive divisors. The conclusion does not cover other excesses or repeated prime factors.

## Proof of the search

For squarefree n the product of the successors of its prime factors is 2(n+1). Hence gcd(n,σ(n))=1. If p has already been chosen, no larger base q≡−1 modulo p can occur. Every proper divisor m of a solution is deficient. If abundant, scaling its proper divisors by n/m supplies excess at least n/m≥3. Equality σ(m)=2m would contradict coprimality except at m=1, which is deficient.

Maintain m, s=σ(m), and a sorted list of remaining small primes. At each split either include the first base and remove forbidden successors, or omit it. If the prefix is already nondeficient check it for equality with the target and stop that branch. For a deficient prefix form a list of lower bounds on the remaining primes using the ordered available bases without enforcing their mutual conflicts. After the list runs out, consecutive integers starting at the sieve boundary are valid lower bounds. Stop at the first number r of entries for which multiplying s/m by their factors 1+1/p exceeds two. When 3 divides m, every further prime must be 1 modulo 3. Thus σ(n)≡(−1)^(ω(n)−1)≡2 modulo 3, so the total number of primes must be even. Extend the list by one if needed. The real tail has at least r primes by monotonicity, and its product R is at least the product of the listed entries. This discards the entire node if the resulting lower bound exceeds X=10⁷⁶ after multiplying by m.

The key change from enumerating the final primes separately is to determine their product first. Each omitted prime contributes an even factor to σ(n), giving

    R ≡ −m⁻¹  (mod 2^(r−1) s),       R ≤ X/m.

When m>1 and the modulus is at least one eighth of the upper bound, enumerate this single progression exactly. Check coprimality and parity, then require the remaining divisor sum T=(2mR+2)/s. For each available small factor q of R strip q and q+1 from R and T respectively, rejecting squares or nondivisibility. Any leftover prime below the boundary is forbidden. A residual product u made of primes ≥2000 has at most c=⌊log₂₀₀₀ u⌋ factors and index at most (2001/2000)^c. If even this upper bound permits the required divisor sum, factor the original R, check primality and the full factorization, and evaluate the equation. Exhausting the sieve without reaching a stopping rule raises an error.

[Primary implementation](sfwindow.py) · [Completed output](sf76.log). The search visited 4,701,721 nodes. Of those, 460,840 were discarded by the product bound and 1,890,021 ended with residue enumeration. Only 24 tail products reached the final factorization check. Run with assertions enabled and python-flint from this directory.

    ~/.cache/lefttosolve470/python/bin/python -B sfwindow.py 76

The proof uses exact integer arithmetic. It has no Lean verification.

## Independent replay

[Second implementation](sfverify.py) · [Output](sfverify.log). Run with standard Python and assertions enabled.

    python3 -B sfverify.py 76

This version constructs the primes by Eratosthenes, allows both parities for the final support size, and uses the first 500 odd primes for the branching tree. It switches to residue enumeration when the modulus reaches one third of the real upper bound. The test uses trial division through 100000, with no factorization library. After testing primes through p, let u be the unstripped product, T its required divisor sum, and b its bit length. Since fewer than b primes can remain and each exceeds p, for p>b we require T/u≤1/(1−b/p) by the product inequality applied to the reciprocal index. We also require T≥u+1 if u>1. If the tests and divisions ever leave a nontrivial unresolved cofactor, the program fails. This traversal completed at 5,464,067 prefixes with 2,265,515 terminal residue searches and 582,784 tail products tested. The implementations share the mathematical residue argument.
