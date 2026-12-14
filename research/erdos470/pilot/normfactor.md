# A bound on prime factors of the auxiliary square root

Use the [dominant prime hypotheses](oddnew.md). Thus σ(n)=2n+2, n=pm odd, p>m>1 prime, m=M q^(2k) with q prime not dividing M, and 3q^(4k)≥2m. Write (q+1)/2=d t², d squarefree. We have

    M=d t² G,   G=1+q+q³+⋯+q^(2k−1),   σ(M)=q^(2k)+q−1.

**If d=1 and t is prime then k≥120**, so n>10^8639. This is a restriction on one subcase. Composite t and larger k are not excluded.

## A norm for arbitrary factors

Let r^a exactly divide t, r prime and r∤k−1, and set c=t/r^a. Since d divides k−1, r∤d. As q≡−1 modulo r we have G≡1−k modulo r. Thus r^(2a) exactly divides M, and the integer

    W=1+r+⋯+r^(2a)

divides σ(M). Write b=2dc² and L=2a+1. Modulo W we have r^L≡1, so q=b r^(2a)−1 is congruent to b/r−1. Hence

    W divides Res(1+x+⋯+x^(2a), (b x^(2a)−1)^(2k)+b x^(2a)−2).

Indeed the two integer polynomials vanish at r modulo W, so use the integral Bézout identity for the resultant. It is nonzero. For every nontrivial L-th root of unity ζ, put z=b/ζ−1. If b≥3 then |z|≥2, so |z|^(2k)>|z−1| for k≥1. If b=2 there is a subtlety since |z| can be near one. But any common root of order l>1 would imply the same equality for its primitive-order conjugates. The odd integer l has (l−1)/2 coprime to l, and at exp(2πi(l−1)/(2l)) the real part is ≤−1/2, giving |z|≥√7. This again contradicts the equality.

In particular each root factor in the resultant has absolute value at most 2(b+1)^(2k), so

    r < 2(b+1)^(2k).

Thus for fixed k,d,c and a one can enumerate a finite list of factors by divisibility. Even without fixing a, the base is bounded. No effectiveness theorem on integral points is needed here.

## Exact prime t

For d=c=a=1 reduce (2x²−1)^(2k)+2x²−2 to A+Bx modulo x²+x+1. The resultant is exactly A²−AB+B². The [earlier congruences](oddnew.md) require 24|k. They eliminate 72 since 145 is divisible by 5, and 96 since 95 is divisible by 5. For k=24 or 48, the [replay](normfactor.py) verifies the complete prime factorizations by FLINT and checks all 8 and 32 positive divisors respectively. The only nonnegative r with r²+r+1 among those divisors are 0 for k=24 and 0,183 for k=48. None is prime. The exceptional r|k−1 is impossible in this range because q=2r²−1 must exceed 10⁹ by [excessfresh](excessfresh.md). The size follows from n>10^(72k)/4.

[Output](normfactor.log). The reduction and norm identities were also checked at 12,876 small parameters. No Lean verification is claimed.
