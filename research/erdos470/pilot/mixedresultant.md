# A divisor bound for mixed powers

For fixed E>0 consider N=m q^a r^b≤X, σ(N)=2N+E, with q,r distinct primes and both powers exact. Put A=q^a, B=r^b, S=σ(A), T=σ(B). For each fixed q,a,b and positive integer

    h=qrσ(m)−2m(q−1)(r−1)

there are at most X^o(1) possible N, uniformly even for growing exponents. The implied estimates allow dependence on E. In particular in the remaining [two-fifths scale](squaresdet.md) cases E=2, a=4 or 6, b=2 and N≤C min(A,B)^(5/2), the total counts through X are respectively at most X^(1/10+o(1)) and X^(1/15+o(1)) for fixed C.

Indeed multiplicativity gives

    hST=2m(rB+qA−1)+Eqr,

so h>0. Write D=qA−1>1. Then F(r)=r^(b+1)+D divides hST−Eqr. Multiply by r−1 and use (r−1)T=r^(b+1)−1 to conclude F(r) divides G(r)=Eq r(r−1)+hS qA.

The polynomials F,G have no common complex root. A real root of F is negative and G is positive there. If α is a nonreal common root then its conjugate β is the other root of G. Thus α+β=1 and αβ is rational and strictly greater than one, by |α|=D^(1/(b+1)). Also α/β is a root of unity, making α/β+β/α=1/(αβ)−2 a rational algebraic integer strictly between −2 and −1, impossible.

Consequently F(r) divides a fixed nonzero integer, the resultant of F and G. If b≤√log log X, its log magnitude is O_E((b+1) log X) by the Sylvester determinant and polynomial bounds on h and the coefficients. The divisor bound yields X^o(1) choices of F(r), each fixing r and then m by the identity above. For larger b just use r≤X^(1/b).

In the two-fifths cases A and B are comparable, as follows from the H estimate in squaresdet.md, and h is bounded in terms of C. Thus A≪_C X^(2/5), giving the claimed counts by summing over q. These bounds do not imply finiteness.
