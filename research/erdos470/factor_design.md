# Designing an excess-two factorization

For an odd base \(m\) with \(S=\sigma(m)\) and \(D=2m-S>0\), two distinct fresh odd primes \(p<q\) give excess two precisely when
\[
 (Dp-S)(Dq-S)=S^2+D(S-2).
\]
Multiplying out and cancelling the positive \(D\) recovers the divisor sum. At a solution with \(S>2\), both factors are positive since \(q(Dp-S)=S(p+1)-2\). The implication from a factor pair to a weird number is checked in Lean. [FactorDesign.lean](FactorDesign.lean)

## Split the polynomial before choosing the exponent

Write \(m=bR\), \(R=r^a\), where \(r\) is an odd prime coprime to \(b\) and \(a\ge1\). Write \(s=\sigma(b), d=2b-s\). A solution has \(\gcd(b,s)=1\) since \(\gcd(n,\sigma(n))=1\). A nondeficient \(b\) already overshoots excess two after extension. For \(b>1\), the right hand side of the factorization, multiplied by \((r-1)/2\), is the quadratic
\[
 F(R)=bsrR^2+[s(r-b)-2b(r-1)]R-s .
\]
The design asks that \(F\) split over the rationals *as a polynomial*. Put \(h=b(s-2)\). Its discriminant is \(\Delta=(dr+h)^2+4bs^2r\). Set \(U=d(dr+h)+2bs^2\). Then
\[
 (U-dz)(U+dz)=4b^2s^2[s^2+d(s-2)]\qquad(z^2=\Delta).
\]
Conversely every valid \(r\) occurs by enumerating positive divisor pairs of this fixed integer, recovering \(z\) and \(r\), and checking integrality, freshness and primality. Both factors are positive since \(U>0\) and their product is positive. This leaves no search cutoff on \(r\). The identity is kernel-checked as `movingBaseSplitIdentity`.

For each resulting \(r\), let \(L=dr-2b\), nonzero because \(r\nmid2b\). The base deficiency is \((LR+s)/(r-1)\). If \(L<0\), there are only finitely many positive deficiencies. Enumerate them and factor the original right side. If \(L>0\), \(S/D<sr/L\), and \(p<1+2S/D\) follows from \(p<q\) and the factor-pair identity (or the quadratic bound on \(p\)). Fix such a \(p\) and put \(B=s(p+1), H=Lp-sr,u=rB,v=B+2(r-1)\). The equation becomes
\[
 q(HR+B)=uR-v.
\]
Here \(H\ne0\) by reduction modulo \(r\). The positive denominator divides \(uB+Hv\) by the checked `movingBaseDenominator`. If that constant vanishes then \(q=-v/B<0\), impossible. Each positive divisor recovers at most one \(R\), tested for being an exact power of \(r\).

The completed run covered \(3\le b\le10001\), odd, all fresh \(r,p,q\), and all positive \(a\) under the splitting condition. It considered 3,514 eligible bases, obtained 40 split pairs, and found zero witnesses with zero open branches. A direct discriminant scan independently agreed for \(b<160,r<1201\). For instance \(b=9,r=5\) splits but gives no completion. Splitting by itself does not enforce the two congruences modulo the moving deficiency. [Checker](factor_design.py)

## Choose the factor 2 directly

Setting \(Dp-S=2\) gives \(D(p+1)=2(m+1)\), and the second prime is forced to be \(q=mp-2\). Equivalently \(N=mp\) has \(\sigma(N)=2N-2\). The earlier prime-neighbor theorem then gives the witness. The new Lean theorem `fixedTwoWitness` connects these paths. At the boundary \(m=3,D=2\), the formula gives \(p=3\), which violates freshness; using multiplicativity there would be incorrect.

For \(N=br^ap\) with \(r,p\) distinct fresh odd primes, it is possible to test **every** exponent and prime at fixed \(b\) without splitting the quadratic. Let \(t=\min(r,p)\). Multiplicativity and \(N\ge bt^2\) give
\[
 (2b-2/t^2)(1-1/t)^2 < s.
\]
Expansion gives \(dt<4b+1\) for \(t\ge3\). If \(p=t\), then \(r\mid s(p+1)+2\) by reduction modulo \(r\). With \(L=dr-2b\) as above, solve
\[
 (pL-sr)R=2(r-1)-s(p+1).
\]
The coefficient is nonzero since \(r\nmid 2bp\). If \(r=t\), put \(v=2(r-1)-s\). The positive denominator \(LR+s\) of \(p=(srR+v)/(LR+s)\) divides \(s^2r-Lv\). At zero determinant a solution would give \(pL=sr\), already excluded. In each direction the code checks that \(R\) is a positive power of the recovered prime. It recomputes the exact divisor sum for any tuple before testing the final prime.

For all odd \(1\le b\le1{,}000{,}001\), all fresh \(r,p\) and all \(a\ge1\), the run produced zero deficiency-two tuples. It tested 327,933 eligible bases and 353,802 smaller-prime choices. No branches remained open. Numbers with a different factor choice, or whose cofactor cannot be reduced to this range, remain possible. [Checker](deficiency_two_design.py)

Reproduce using `python-flint` with Python assertions enabled from this directory.

~~~sh
python factor_design.py 10001
python deficiency_two_design.py 1000001
python harness.py check FactorDesign
~~~
