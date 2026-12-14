# A quartic condition on every divisor-sum factor in the twin Pell construction

Consider the [coprime twin family](twin_pell_excess_two.md) with larger twin prime q, square core x², Pell parameter k≡1 mod 6, and S=σ(x²). The checked construction gives 6x²+k=kq²+4q+2 and 3S+8+k(2q−1)=6x². Eliminating x² gives
\[
 (k(q-1)+2)^2=3kS+D,\qquad D=k^2+2k+4.
\]
Eliminating q modulo a divisor t of S then gives
\[
 (6x^2-(k+4))^2\equiv4D\pmod t .
\]
Both identities, including the quartic congruence at composite t, are [kernel checked](TwinDivisorSum.lean). These tests apply independently of primitivity. A local factor σ(r^{2e}) for an exact prime power r^e in x divides S, so it must pass both tests.

## Sparsity with a varying twin pair and fixed k

Fix k and an odd h>1. A prime r with h dividing 2e+1 cannot occupy an order-h class modulo any prime t where the quartic has no root. For fixed k, this gives a reciprocal-summable set of possible r, uniformly over q. The reciprocal sum remains convergent over any fixed finite union of orders.

Here is the density calculation for testers. Ignore the finitely many ramified primes and divisors of 6kh. Put K=ℚ(√D). The integer D lies strictly between (k+1)² and (k+2)² and is 3 mod 4. The conductor of K is divisible by four. For t≡1 mod h, exactly half are inert in K, and these automatically forbid the quartic. At split t the two possible x² values are
\[
 u=(k+4+2\sqrt D)/6,\qquad v=(k+4-2\sqrt D)/6,\qquad uv=-k^2/12 .
\]
If −3 is a nonsquare then exactly one value is a square. If −3 is a square the two have the same character. Over the abelian field F=ℚ(ζ_h,√D,√−3), u is a nonsquare. Otherwise its positive square root would belong to F. The real field ℚ(√u) contains √D and has a nonreal conjugate since v is negative. Such a nonnormal field cannot be a subfield of an abelian Galois extension. The quadratic extension F(√u) is normal over ℚ, since it contains √v via the displayed product. For primes splitting completely in F, Chebotarev splits the two Frobenius choices equally. The nonidentity choice forbids both roots.

Among t≡1 mod h the quartic therefore has no root on a proportion 3/4 for 3|h and 5/8 for 3∤h. Indeed K is independent of ℚ(ζ_h,√−3), which has odd conductor, and ℚ(√−3) is contained in ℚ(ζ_h) exactly when 3|h. For each tester the φ(h) order-h classes are forbidden. The [upper-bound sieve calculation](split_tail_sieve.md) now gives O(X/(log X)^(1+c−ε)) admissible primes r through X for any ε>0, with c=3/4 or 5/8 respectively. For the Chebotarev set the reciprocal asymptotic used in that calculation follows by partial summation of its prime-count asymptotic, exactly as for progression primes. This analytic conclusion is an ordinary proof.

In particular for each fixed k and finite order list there is a cutoff P independent of the twin pair. If all primes of x exceed P and each local length 2e+1 has a divisor on the list, the product of local indices is below 97/50, whereas the twin identity at q≥73 forces it above 97/50. The case of a small prime in x and the case of unbounded new orders remain open. This uses the full quartic, including at t=19 for k=1, where 7 is a square but the quartic has no root.

## Unrestricted exponents at k=1

Write α=√3+√2 and αⁿ=y√3+x√2 for positive odd n. The twins are 3y−4 and 3y−2, and S=3y²−2y−2. A cycle modulo 35 gives n≡±1 mod 16. In fact all other odd indices force either 5|3y−2 or 7|3y−4. No 7 can divide S since that would force 5|3y−2. Also 7 cannot divide the index n, since that would force 13|3y−4. The last two implications are [kernel checked](TwinOrbitSieve.lean). Here both twin primes exceed 13.

Let β=α²=5+2√6. If r is an odd prime not dividing 6d, β^d=1 mod r and β^d≠1 mod r², then at all odd multiples n of d we have v_r(x_n)=1+v_r(n). In the ring ℤ[√6] the binomial expansion shows that raising 1+r^a z (z nonzero modulo r) to an r-coprime power preserves its exact congruence depth a, and raising it to r increases a by one. Apply this to β^d. The identity βⁿ−1=αⁿ·2√2·x_n identifies the depth with v_r(x_n), since both multipliers are units at r. Congruences in ℤ[√6] can equivalently be tested in ℤ[√2,√3], using its rational basis 1,√2,√3,√6.

If some prime t dividing r²+r+1 is forbidden in S, then 3 cannot divide 2e+1 at r^e exactly dividing x. The geometric sum with length 3 divides the one with length 2e+1 if 3 divides the length. In particular e≠1 modulo 3, so d|n forces r|n in the preceding situation.

There is a stronger rule for r≡3 mod 4 with r≡2 or 4 mod 7. No prime ℓ≡2 mod 3 can divide 2e+1. Otherwise the cyclotomic sum C=1+r+⋯+r^(ℓ−1) divides S, is 1 mod 4, and equals 1+r mod 7, a quadratic nonresidue (3 or 5). Reciprocity gives Jacobi (7/C)=−1, contradicting that 7 is a square modulo C. Also ℓ=3 is excluded since 7|r²+r+1. Therefore every prime factor of 2e+1 is 1 mod 3, forcing 3|e. In this case r² divides the index n.

The [integer certificate](twin_forced_index.py) checks nine implications using modular powering and exhaustive quartic tests at small primes. For example, 3|n forces 11²·23²|n, and iterating the table yields
\[
 3\cdot11^2\cdot23^2\cdot47\cdot563\cdot1223\cdot2447^2\cdot3541\cdot7237\mid n .
\]
The certificate has no index or exponent cutoff. It supplies necessary conditions. No implication forces 3 to divide an arbitrary n.
