# Killing the zero class and counting near-dominant powers

Consider an odd solution of σ(n)=2n+2 with n=pm, p a prime larger than m>1. Then p=2m−3, σ(m)=2m−1, and m is a square coprime to 3, as in [the earlier argument](oneprime.md). Write m=M q^(2k) with q an exact prime base and k≥1. Here and below an exact power means that the base does not divide the cofactor.

**New exclusion.** If q≤10^9 then 3q^(4k)<2m, with no restriction on k. This removes the entire small-base exception of the earlier dichotomy. In particular the alternative 3q^(4k)≥2m now forces both q>10^9 and the earlier k≥24.

**New asymptotic bound.** For every fixed C>0, the count of such n≤X with an exact power Q in m satisfying Q²≥m/C is X^o(1) as an upper bound. The argument allows all q. It also applies to all odd almost-perfect m≤X, without requiring 2m−3 prime. A second version below handles near-dominant powers of odd exponent ≥3 in an excess-two integer with square cofactor. Neither estimate implies nonexistence.

## A test at a prime dividing the square root

Put S=1+q+⋯+q^(2k). The earlier identity 2M=jS+q gives a positive odd j. If j≥3 then 2M>3q^(2k), as desired. If j=1 then σ(M)=q^(2k)+q−1. The [previous square sieve](oneprime.md) leaves 1,741 pairs (q,b) with k≡b modulo T=720720 for q≤10^9. All have q=2t²−1. The formal residue b=0 passes every square test whose period divides T. The next test uses multiplicativity of σ.

Factor

    M=t² G,    G=1+q+q³+⋯+q^(2k−1).

If r^a exactly divides t, then q≡−1 modulo r, so G≡1−k modulo r. Unless k≡1 modulo r, we have r^(2a) exactly dividing M. Therefore w=σ(r^(2a)) divides σ(M). Since r≥3, w<1.5 t²<q for these bases. For any prime ℓ dividing w, the following is then necessary:

    [(1−q) q^(−2b)]^((ℓ−1)/gcd(ℓ−1,2T)) = 1  modulo ℓ.

Indeed the expression inside brackets equals q^(2(k−b)) modulo ℓ. Thus a failed test forces k≡1 modulo r. When r divides T, this contradicts b≢1 modulo r. Otherwise compute the unique class c modulo Tr with c≡b modulo T and c≡1 modulo r. For any prime L=2dr+1 with d|T and q≢0,1 modulo L, the value

    2[(q^(2c+1)−1)/(q−1)+q]  modulo L

must be a square, being 4M modulo L. The division here is in the finite field. Finding a nonsquare excludes the class.

| Class | Forced residue impossible | Nonsquare after CRT |
|---|---:|---:|
| b=0 | 693 | 808 |
| b≠0 | 116 | 124 |

[Replay](excessfresh.py) · [Output](excessfresh.log). Run with python-flint and a C++17 compiler, assertions enabled. The replay uses the existing oneprime.cpp, changing only the printed fields in a temporary copy. This is a computer-assisted exclusion, without Lean verification.

## Why a fixed quotient gives few candidates

More generally let m be an odd square with σ(m)=2m−D for a fixed positive odd D. If Q=q^(2k) exactly divides m and M=m/Q, then S divides 2M−Dq by multiplying the divisor-sum equation by q. This difference is odd. If negative, S≤Dq implies Q≤Dq, so only finitely many Q are possible, and m≤CQ² bounds m. Otherwise

    2M=jS+Dq,    1≤j≤2C

under the hypothesis Q²≥m/C. For fixed j,k the curve

    y²=2[j(1+x+⋯+x^(2k))+Dx]

contains the integer point (q,2√M). For k≥2 its polynomial on the right is squarefree. To prove this write a=2k, and multiply the bracket by x−1 to obtain P=j(x^(a+1)−1)+Dx(x−1). A multiple root must satisfy

    (a+1)P−xP′ = D[(a−1)x²−ax]−(a+1)j = 0.

The roots of that quadratic are real with opposite signs, and the positive one cannot be a root of the bracket. Therefore a multiple root would be rational, as otherwise its positive conjugate also vanishes. Write it as −t, t>0. The function (t^(a+1)+1)/(t²+t) would be stationary there, so

    (a−1)t^(a+2) + a t^(a+1) − 2t − 1 = 0.

This polynomial has just one positive root by Descartes' rule, located strictly between 1/2 and 1 for even a≥4 by substitution. The rational root theorem forbids it.

For k≥2 the smooth hyperelliptic model has genus k−1≥1. Siegel's theorem gives finitely many integral points for each fixed j,k. For k=1 the equation becomes

    (2jq+j+D)² − 2j y² = (j+D)²−4j².

When j=D the zero-norm equation is impossible since 2j is nonsquare (j is odd). Otherwise the standard fixed-norm Pell equation has O_{j,D}(log X) solutions of size polynomial in X, by the finite number of unit orbits and geometric growth within each orbit.

For k≥K, Q≤X gives q≤X^(1/(2K)), and k=O(log X). Each triple j,k,q determines m. First fixing K and then taking K arbitrarily large gives the stated subpower bound. For D=1, oddness of σ(m) forces any odd almost-perfect m to be a square. Each such m fixes at most one dominant prime p.

## Related odd powers in the original excess-two equation

For odd n=p^a M with σ(n)=2n+2, p prime, a odd ≥3, M a square coprime to p, and p^(2a)≥n/C, write

    2M=j(1+p+⋯+p^a)−2p.

The positive integer j≤2C+2 follows by multiplying σ(n)=2n+2 by p. Here the analogous polynomial j(1+x+⋯+x^a)−2x is positive for x≥0 since 1−x+x²>0. The same elimination with D=−2 gives a quadratic with discriminant 4a²−8(a²−1)j, which is negative. The two potential complex roots can be ruled out by taking norms. If a multiple root z exists it satisfies

    2(a−1)z²−2az+(a+1)j=0,   |z|²=(a+1)j/(2(a−1)).

Moreover j is odd since the original identities give σ(M)=jp^a−2(p−1), which is odd. From P′(z)=0 obtain j(a+1)z^a=2(2z−1). Taking squared absolute values and using z+conjugate(z)=a/(a−1) gives

    j^(a+2) (a+1)^(a+1) = 2^(a+2) (2j−1) (a−1)^(a−1).

Put u=v₂(a+1), v=v₂(a−1). The displayed equality implies

    (a+1)u = a+2 + (a−1)v,

which is impossible since the left side is even and the right side is odd. Thus the polynomial is squarefree. Its degree a≥3 gives positive genus, and the same Siegel and large-exponent split yields at most X^o(1) such n through X. This includes all dominant prime powers of exponent ≥2 in odd excess-two solutions, since [dominance forces odd exponent and a square cofactor](openroute.md).

The finiteness arguments are ineffective as presented. They do not bound the largest possible solution for any small fixed exponent.
