# Small excesses on a fixed prime support

Use a seven-prime box with minimum n and no missing primes. Let S be the product of σ(qᵃ) over the fixed exponents. Every extension N is n times a product of powers of the open bases. A coordinate with parity flag 2 instead uses powers of q². Its excess E=σ(N)−2N is divisible by gcd(2n,S).

Use the existing palette test with zero unseen primes for its central interval and exponent persistence inequalities. The conditional divisor parameter set to max(2,c) only disables the check for holes below c, where c is the lower endpoint. No divisibility by c is assumed. For a nondeficient extension the distance from the upper endpoint of the full proper sums to E is N, so E≥c is covered. The low sums already present at the minimum persist. It remains to exclude each uncovered positive multiple e of the gcd below c.

For any odd prime ℓ dividing S but not n, let d be the lcm of multiplicative orders modulo ℓ of the open generators. Then (N/n)^d ≡ 1, so e^d ≡ (−2n)^d modulo ℓ is necessary. A single failing prime suffices for each e. The implementation tries primes below 1000. It can leave genuine obstructions unresolved.

Alternatively enumerate reachable (σ(qᵃ),qᵃ) modulo a small integer by stepping the exponent until a pair repeats. The next pair is a deterministic function of the old one, so this covers all allowed exponents, including when the modulus shares a prime factor with q. Multiply pairs componentwise across the support, then project to the excess. If e is absent modulo any one modulus, it is impossible.

The deterministic sample in residue.py uses the neighborhood of a rank7 frame at 8,010,000 nodes. It varies three exponents, two patterns of open coordinates, the first ten primes above the crossing threshold and two flags for the final prime. Of 1,080 boxes, 320 failed saturated abundance, four were already nondeficient, 298 passed palette and 86 had a parity refinement. Of the other 372, the multiplicative test eliminated 72 and the pair test eliminated 11 more modulo 13. The remaining 289 are undecided by these tests. This is a selected sample with overlapping boxes, not a tree speed estimate or a proof of an entire sector.

Run check_residue.py with the project Python environment. It independently checks the 83 residue exclusions by closing reachable multiples directly and enumerating geometric sums for the final modulus. It shares the old interval hypotheses. No production search or checkpoint was altered.
