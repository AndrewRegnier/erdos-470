# Six fresh primes above 1155 in the affine gap construction

For m=1155 fix excess e=2m+s, s>4. The only tail primes at most e may be m+s+c, c in {−2,2,4,8}. The remaining primes must exceed e. A solution to the exact equation σ(n)=2n+e in this family gives an odd weird number by the argument in ../affine_gap_witness.md. Failure to find a solution here leaves other excesses and supports open.

The shift is divisible by 12 since 4 divides σ(m), n and m are odd and both n and σ(m) are divisible by 3. Abundance requires 3/m less than the sum of the six reciprocal primes, which is at most 6/(m+s−2). Thus s<m+2. For every such shift enumerate every subset of the prime offsets, including the empty set. The remaining primes are chosen in increasing order above e. All exponents vary independently.

night/affine.py runs ../affine_gap_free_tail.py on each of these disjoint choices. The proof of the saturated upper bound, the last prime range and the exponent splits is in ../affine_gap_four_near.md. Each completed choice is checkpointed in night/affine1155.sqlite with a hash of the wrapper and the four solver inputs. Only a complete screen with zero exact hits rules out this family. The finite search has no Lean verification.
