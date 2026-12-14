# Excess two: local parity at the 105 anchor

**Question.** Do the known 105-anchor restrictions and elementary local necessary conditions force the exponent of 7 to be odd? This would be a potential new restriction on the unbounded excess-two problem, beyond the existing exclusions of multiples of 315 and 1155. The bounded experiment falsifies that inference from these local conditions alone.

Let an odd solution satisfy σ(N) = 2N + 2 and 105 | N. The checked 315 exclusion in `../AnchorExcessTwo.lean` forces v₃(N) = 1. Also gcd(N, σ(N)) = 1. If M = 3^a 5^b 7^c is the exact 3,5,7 part of N, multiplicativity gives σ(M) | σ(N), so gcd(M, σ(M)) = 1. Every proper divisor of N is deficient (see `../oddpart_inverse.md`); Here M is proper because a solution would be odd weird and must have at least six distinct prime factors by the [six-prime theorem](../../../six-prime-publication/README.md). In particular 3 divides σ(5^b) when b is odd, so b must be even.

The test enumerates all 1,728 triples 1 ≤ a,b,c ≤ 12, retaining precisely those with a = 1, σ(M) < 2M and gcd(M,σ(M)) = 1. There are 36 retained triples: 24 have even c and 12 odd c. The first even-c example in lexicographic order is (1,2,4): M = 180075, σ(M) = 347324, gcd(M,σ(M)) = 1, and σ(M) < 360150. It is deficient, so it is **not** a solution of σ(N) = 2N+2. It is a counterexample only to deriving odd c from the tested prefix conditions.

The missing inference must use more than these conditions, for example compatibility of a cofactor K with the exact equation σ(M)σ(K) = 2(MK+1), with gcd(K,105)=1. The search neither constructs such a K nor rules one out. It imposes no claim on exponents above 12 or on actual solutions.

Reproduce from the workspace root with `python3 research/erdos470/pilot/excess.py`. The script uses exact integer arithmetic and atomically replaces `excess.json`.
