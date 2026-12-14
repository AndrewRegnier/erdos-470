# Two exact prime squares force a size bound and a gap

Suppose N=m q² r² is odd, q<r are distinct primes, gcd(m,qr)=1, and E=σ(N)−2N>0. There is no restriction on the prime powers in m.

* If E≤2r, then q² < (3·18³)^(1/8) N^(3/8).
* If E=2, then q² < (8N)^(3/8).
* If E is even, E≤2r and m≤q²/6, then (r−q)² > q²r²/(m(q+r)).

In particular the first conclusion applies to every candidate in the [conditional seven-prime reduction](rankseven.md) whenever the larger of the selected prime bases is at least 11. The second conclusion applies to every odd solution of excess two, regardless of squarefree part. The hypotheses concern **exact** exponents two.

## Elimination

Set s=q+r, P=qr and A=(q²+q+1)(r²+r+1)=P²+P(s−1)+s²+s+1. Put

    d=2m−σ(m),    h=2m(s−1)−dP,    b=3d+h.

From (2m−d)A=2mP²+E one obtains

    dA=2m(A−P²)−E,     hA=2m(q³+r³−1)+EP.

Thus d,h are positive integers for E≤2r. Multiplying the first equation by d and replacing dP by 2m(s−1)−h gives

    (bs−h) 2m = f(s),
    f(x)=d²(x²+x+1)−hd(x−1)+h²+Ed.

Consequently the positive integer bs−h divides the integer b² f(h/b), by reducing b² f(s) modulo bs−h. Since 0<h/b<1,

    0 < f(h/b) ≤ 3d²+hd+h²+Ed ≤ b²+Ed.

Using bs−h>b(s−1) we get

    r < s−1 < b³+Ed/b ≤ b³+E/3.

This leaves r<3b³. For y=r/q we have

    d < 2m(1/q+1/r),
    h ≤ 2m(q³+r³)/P² + E/P,
    b ≤ 2m s³/P² + 2/q ≤ 18my/q.

The first inequality follows from P²/A>(1−1/q)(1−1/r). Therefore q⁴<3·18³ m³ y², whence q^16<3·18³ N³ since N=m q⁴ y² and y≥1.

## The sharper excess-two bound

For E=2, use d,h,b **divided by two** throughout the elimination, with E replaced by 1 and 2m by m. These are integers since A is odd. The same proof now gives f(h/b)≤3d²+hd+h²+d≤b², hence r<b³. Also h≤m(q³+r³)/P², since (q³+r³)(s−1)≥P² by q³+r³≥Ps and s(s−1)≥P. Indeed the extra P in the numerator of h is absorbed by the P(s−1) term of A. Thus b≤m s³/P²≤8my/q, giving q^16<8³ N³ as asserted.

## An obstruction to closely spaced squares

Return to the original unscaled notation. For even E, σ(m) is even and

    h−d=σ(m)(P+1)−2m((q−1)(r−1)+1) ≡ 2 modulo 4.

Subtract the two identities for hA,dA to obtain

    (h−d)A = 2m [s(r−q)²−(s²−P+s+2)] + E(P+1).

Since s²−P+s+2≤4r² for 3≤q<r and m≤q²/6, the right side is greater than −2A. Hence h−d≥2. Finally E(P+1)≤2r(P+1)<2(A−P²), since s−1≥r+2 and P>r. Substitution gives m s(r−q)²>P², as claimed.

[Symbolic replay](squaresdet.py) checks the polynomial identities over the integers using FLINT and exercises the auxiliary inequalities on 18,825 ordered odd pairs. [Output](squaresdet.log). No Lean verification.

## Which unequal exponents can approach the two-fifths scale?

Suppose E=2 and take any two exact powers A=q^a and B=r^b with a,b≥2, writing N=mAB, without ordering the bases. In this section X=min(A,B), S=σ(A), T=σ(B). The following bounds use absolute implied constants.

* Always X≪N^(2/5).
* If a,b≥3, or if a=b=2, then X≪N^(3/8).
* If b=2 and a≥9, then X≪N^(72/181).

Thus only the pairs (2,3) through (2,8), in either order, can still approach the two-fifths scale under these results. For two even exponents this leaves (2,4), (2,6), (2,8). These are possible exponent patterns under the bounds, with no assertion of existence.

Since S,T are odd or even and σ(m) need not be even, use the positive half-integer

    H = qr σ(m)/2 − m(q−1)(r−1)
      = [m(rB+qA−1)+qr]/(ST).

The equality uses σ(m)ST=2mAB+2. If a,b≥l≥2 then

    1/2 ≤ H ≤ N/(A² B^(1−1/l)) + N/(B² A^(1−1/l)) + X^(−2+2/l).

For large X this gives N≫X^(3−1/l), proving the first two statements with the earlier two-square bound.

For b=2 and a≥9 use doubled variables h=2H, k=2(mr²+q)/S. Both are positive integers since S divides 2mAr²+2 and qA≡1 modulo S. Direct substitution gives

    hT = rk + 2m(q−1),
    j = h(r+1)−k,      rj = 2m(q−1)−h,
    k(qA−1) = jr³ + hr² + 2q(q−1).

Reducing the last equality after multiplication by h³ modulo k gives

    k | R = (j−h)² [j(j−h)+h²] + 2q(q−1)h³.

R is strictly positive even if j≤0. Set Z=N/X^(5/2), bounded below by an absolute positive constant. The preceding H estimate gives h≪Z. Also

    |j| ≤ 2Nq/(Ar³)+h/r ≪ Z X^(1/9),

using q/A≤X^(−8/9). From the H inequality with the actual denominators we get A≪Z²X: the first term is at most Z(X/A)², the second at most Z(X/A)^(1/2), and the last tends to zero. Therefore q²h³≪Z^(3+4/9) X^(2/9)≪Z⁴ X^(4/9). It follows that

    √X ≤ r ≤ k+|j| ≤ R+|j| ≪ Z⁴ X^(4/9).

Consequently Z≫X^(1/72) and N≫X^(181/72). This last argument places no ceiling on a.

## Further restriction for the pair (2,8)

For a=8, b=2 and E=2, we have X=o(N^(2/5)). This is a qualitative gain. The proof gives no explicit cutoff and allows individual solutions.

Suppose instead there is an unbounded sequence with Z bounded. Then A,B are comparable to X by the two terms in the bound for H (if one ratio tends to infinity both terms vanish). Hence q is comparable to X^(1/8), r to X^(1/2), h is bounded, and j=O(q). Thus k=h(r+1)−j is comparable to q⁴, and t=R/k is a bounded positive integer. Pass to a subsequence fixing h,t.

Write x=j−h. Substituting hr=k+x in the equation for k(q⁹−1), multiplying by h³, and cancelling k gives

    h³(q⁹−1) = jk²+(3jx+h²)k+3jx²+2h²x+t.

Set k=R/t in this equation and clear t². The resulting polynomial in j,q has terms of degrees 9,8,7 given by

    j⁹−h³t²q⁹ −6h j⁸ +17h²j⁷ +4h³q²j⁵.

The projective closure therefore meets the line at infinity in nine distinct smooth points, exactly one real. An absolutely irreducible component of degree D meets that line at D distinct points, since the top homogeneous form has only simple factors. By Siegel's theorem on integral points (the criterion of at least three geometric points at infinity), components of degree at least three have finitely many integral points. Components not defined over the rationals can contribute only finitely many rational points, since each lies also on a distinct conjugate component, and Bézout applies.

An unbounded real sequence on a rational component must approach the real point at infinity. A rational conic cannot contain it, as its second distinct point at infinity would also have to be real by complex conjugation. A line would have q=λj+c with λ>0 and h³t²λ⁹=1. The degree-eight term forces c=−2hλ/3. Now the degree-seven coefficient is h²+4h³λ²>0, also impossible. This proves the claim. The remaining even pairs at this scale are (2,4) and (2,6). No formal verification is claimed.
