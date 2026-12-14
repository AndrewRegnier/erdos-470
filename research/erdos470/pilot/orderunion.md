# A sparse set of bases even after taking the union over all exponents

Fix a positive integer E and an odd positive integer j. For every fixed A>0, at most

    O_{E,j,A}(X / (log X)^A)

positive integers b ≤ X admit **any** k ≥ 1 and integer x satisfying

    2x² = j G_k(b) − Eb,    G_k(b) = 1 + b + … + b^(k−1).

No primality or size relation between b and k is required. The constants are qualitative. This is an ordinary proof for review.

## Consequence for odd weird numbers

Write N = m p^a odd, p prime, a≥1, p∤m, with σ(N)=2N+E. Multiplication by p modulo G_{a+1}(p) gives an integer j=(2m+Ep)/G_{a+1}(p), and multiplication by p−1 gives σ(m)=j p^a−E(p−1). Thus odd j forces m to be square by pairing complementary divisors. For odd E, j is automatically odd.

Fix C>0. If m≤C p^a then j≤2C+E, so for odd E the result applies to all such prime bases together. It also applies to E=2, a≥2 and m<p^a, since then 2m+2p<2G_{a+1}(p) and j=1. For E=2, a=1 and m<p, we have m>1 and (p+1)(2m−σ(m))=2m−2. The second factor is a positive integer below two, so p=2m−3 and j=3. Thus the bound covers all dominant prime powers at excess two and three. The almost-perfect cofactor problem remains. Even the sum of (log p)^B/p over the possible bases converges for every fixed B>0 by partial summation. Sparsity of bases does not exclude a single example or bound the exponents at a surviving base. No uniformity in growing E or C is asserted.

## Local obstruction for every exponent residue

Choose any odd prime h not dividing 2E. Put K=Q(ζ), with ζ a primitive h-th root of unity. For every 0≤t<h the element

    α = 2(j G_t(ζ) − Eζ),    G_0=0,

is nonsquare in K. For even E and t≠0 the geometric sum is a unit at every prime above 2, since ζ has exact order h after reduction (Φ_h(1)=h is odd). As 2 is unramified, α has valuation one. For even E and t=0, ζ is a square in K but −2E is not. Its imaginary quadratic field has discriminant divisible by some prime other than h, whereas K ramifies only at h.

For odd E suppose G_t(ζ)=ζ modulo every prime over 2. By complex conjugation the same equality holds for ζ inverse in place of ζ at the same prime. Writing z for the reduction, the identity G_t(1/z)=z^(1−t)G_t(z) forces z^(3−t)=1. Therefore G_t(z)=G_3(z), which would give 1+z²=0 in characteristic two, impossible at order h. Thus at some prime above 2 the parenthesis is a unit and again the valuation is one.

## Counting forbidden residue classes

For a fixed h,t consider primes of K inert in the quadratic extension K(√α). By the prime ideal theorem and Chebotarev their count up to norm Y is asymptotic to Li(Y)/2. Equivalently, use the prime ideal theorem in both fields, since split primes give two primes upstairs and inert primes upstairs contribute only O(√Y) at this cutoff. Prime ideals of absolute residue degree greater than one also contribute O_h(√Y). Ignore finitely many primes dividing 2h or α.

Each remaining degree-one prime over a rational prime r yields a class b=z mod r of exact order h where α reduces to a nonsquare. Distinct ideals over r give distinct z because the ring of integers is Z[ζ]. When k≡t mod h, G_k(z)=G_t(z), so the displayed equation would make α equal to (2x)² there. Thus the class is forbidden.

Choose H distinct eligible primes h and fix k modulo their product. At each r the excluded classes from different h are disjoint by exact order. Their total ν(r) is bounded by the fixed sum of h−1. Discard small r so ν(r)<r. Partial summation gives

    ∑_{r≤Y} ν(r)/r = (H/2 + o(1)) log log Y.

For clarity, the elementary Selberg upper bound used in ../split_tail_sieve.md applies to these classes. On squarefree products put g(r)=ν(r)/r and extend multiplicatively. The sieve bound at z=X^(1/8) is X/G(z)+O(z^4), with G(z) the sum over squarefree d≤z of ∏_{r|d} g(r)/(1−g(r)). Indeed the CRT remainder for a pair of weights of indices d,e≤z is bounded by ∏_{r|lcm(d,e)}ν(r)≤z² and the weights have absolute value at most one. In the Euler product over r≤z^δ the mean log of the selected product is ∑g(r)log r=O_H(δ log z) with constant also depending on the chosen orders. Taking δ small, at least half the mass has product ≤z. Hence G(z)≥(log X)^(H/2+o(1)). Choose H>2A and sum over the fixed finite list of exponent classes. This last step is why the result is uniform in k.

## Controls

orderunion.py and orderunion.log test E in {2,3,5,6}, j in {1,3}, and h in {7,11,13,17,19,23}. For every one of the 720 combinations including t, a forbidden class occurs at a prime ≤461. Direct square enumeration checks each witness with exponent length t+h. This finite check illustrates the local obstruction, independently of the asymptotic argument.
