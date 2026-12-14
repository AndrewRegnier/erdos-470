# Comparing opposite roots removes the square-coefficient exception for a growing range

Let N=m p^a be odd weird with p a prime, a≥1 and p∤m. Put E=σ(N)−2N, d=sf(m), where sf means squarefree part. For some absolute c>0 put H=floor(c (log X)^(1/3)). Require

    p≤X,    max(E, m/p^a, d) ≤ exp(H/2).

Then O(X exp(−H)) possible bases p suffice for **all such N with a≤exp(H^(3/4))**, with no extra square-class hypothesis. In particular each fixed power of log X is eventually below this exponent cutoff. The bound counts distinct p, not N.

Use G_k(Z)=1+Z+…+Z^(k−1), k=a+1. As in uniformorder.md set

    j=(2m+Ep)/G_k(p),   g=gcd(j,E),   J=j/g,   F=E/g,   D=sf(2dg).

The same conclusion holds without any bound on a when D>1 (previous proof) or when D=1 and J is even (below). This is an ordinary proof for review. The constants are asymptotic and not practical.

## D=1

Since d is odd squarefree, g=2d v² for a positive integer v. Also g divides 2m, hence v divides y where m=d y². Therefore

    x²=J G_k(p)−Fp,   x=y/v odd,   gcd(J,F)=1,   Jk−F odd.

For a=1 we have x²=J+(J−F)p. If J=F then J=F=1, m=g/2 and σ(m)=jp−E(p−1)=g=2m. A perfect divisor makes N pseudoperfect by scaling its representation, impossible. For either nonzero sign of J−F, each positive x determines at most one p. Since j≤exp(H) eventually, x≤sqrt(exp(H)(1+X)). Even summing over exp(3H) choices of d,j,E gives o(X exp(−H)).

## An obstruction at two roots of unity

Let h≥3 be odd, ζ a primitive h-th root of unity and K=Q(ζ). Consider

    A(Z)=J G_k(Z)−FZ.

If both A(ζ) and A(−ζ) are squares in K (allowing zero), their square roots are algebraic integers. Their squares agree modulo 2, and so do the roots, since 2 is unramified in K and the residue ring modulo 2 is reduced. Their squares must therefore agree modulo 4. Subtract and divide by 2ζ to get, at any prime above 2 with z the reduction of ζ,

    J G_floor(k/2)(z²) = F     in characteristic two.

Here z² has order h since h is odd and roots of order dividing h remain distinct. If J is even the equality is impossible. Otherwise, for even F the sum must vanish, so h divides floor(k/2). Parity forces k odd, hence h divides a. For odd F the sum must be one, forcing floor(k/2)≡1 mod h. Parity now forces k even, hence h divides a−1.

Thus when J is odd and a≥2, failure of this obstruction requires h dividing the positive integer M=a for even F or M=a−1 for odd F. The argument needs no bound on a for even J.

## Supply of usable orders

For a≥2 and J odd take odd h≤H with a prime divisor r>H^(3/4) not dividing M. Different such r cannot occur in one h. The number of orders before removing r dividing M is

    ∑_{H^(3/4)<r≤H prime} (H/(2r)+O(1)) = (log(4/3)/2 + o(1)) H

by Mertens and the prime number theorem. At most log M / ((3/4) log H) of the primes divide M. Each removes at most H^(1/4) orders, so the loss is O(H/log H) if log M≤H^(3/4). At least H/10 orders remain for large H. For even J simply use all odd h from 3 to H.

## Applying the uniform sieve

For each usable h choose one nonsquare among A(ζ), A(−ζ). Its order of evaluation is h or 2h. These orders are distinct across h because their odd parts are distinct. Fixing k modulo twice lcm(1,…,H) determines all these values and the usable orders (separate a=1). Indeed at a nontrivial root the sum depends only on length modulo the order. The divisibility tests on M also depend only on this residue.

Both roots lie in K. The chosen value is nonzero and all conjugates have size ≤2H J+F by period reduction. Consequently its absolute norm has logarithm O(H²), and adjoining its square root gives degree ≤2H and log absolute discriminant O(H²), as in uniformorder.md. For primes r≡1 mod h in that proof's windows, reductions of −ζ have order 2h and distinguish the degree-one ideals just as reductions of ζ do. Hence the same logarithmic derivative argument gives at least 0.04 in reciprocal weight per order per window. In particular, the field argument does not require the coefficient D to be nonsquare once the evaluated value is known to be nonsquare.

With the same 2000 windows we get at least 8H total weight from H/10 orders. The mean log of the Selberg product remains at most 40H V_max, and the pointwise number of forbidden classes is at most H². Choose c sufficiently small as before. The resulting bound per parameter triple and exponent residue is 2X exp(−8H)+O(X^(1/2)). Summing costs at most 2 exp(5H), proving the assertion. In the D=1 case d≤E already follows from g=2d v².

## Controls and limitations

opposite.py checks 17,898 predicted obstructions by direct enumeration of squares at finite primes, with witnesses through 311. It skips 456 eligible exceptional residues, without claiming that both values are squares there. A separate divisor-sum sieve through one million finds 143 D=1 decompositions of odd abundant numbers, including 96 with a=1 (14 with J<F) and 47 with a≥2 (42 with J even). These are arithmetic controls, not weird examples. See opposite.log.

For D=1 and odd J, much larger exponents can make M divisible by every small order tested here. Also the size conditions on the excess, cofactor ratio and squarefree part remain important. No implication of nonexistence follows from a sparse set of bases.
