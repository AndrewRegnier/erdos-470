# The intermediate-scale quadratic relation fails modulo eight

No offset triple in the squarefree near-degree-three, far-exponent-two problem satisfies both the exact excess equation and the eventual quadratic relation of the intermediate scale under the core congruences. The contradiction needs only \(m\equiv3\pmod8\) and odd \(x,q\). An independent check modulo 3, 5, and 7 also excludes all twenty profiles. [Quadratic relation](affine_middle_curve.md) · [Residue checker](affine_middle_residues.py)

Write \(h(X)=\prod_i(X+c_i)=X^3+\beta X^2+\alpha X+\gamma\), \(S(X)=h(X+1)\), and \(G=q^2+q+1\). Choose integral \(R,T\) and the least positive \(K\) from the rational inverse of \(S\) modulo \(h\), so \(SR=K+hT\) and \(\deg R=2\). Put \(r=[X^2]R\). The coefficients of \(x^{-2}\) and \(x^{-3}\) in \(S/h\) are \(B=3-\beta\) and \(C=1-\beta+\beta^2-2\alpha\). Hence
\[
\delta=3C-B^2=2(\beta^2-3\alpha-3)=2d.
\]
Set \(L=3x-B\) and use the integral expressions for the two quotients,
\[
 I=m(L+9q)-3q(L+9),\qquad J=2mq^2R(x)-2(m-3)G T(x).
\]
With \(w=-I/\delta\), the exact relation is \(J=2K(w^2+w/3-1/9)-2r\). Clearing its denominators and dividing the polynomial identity by 2 over the integers gives
\[
18d^2J-9K I^2+6K d I+(4K+36r)d^2=0.
\]

All offsets are even, so \(d\) is odd. The determinant of multiplication by \(S\) on \(\mathbb Z[X]/(h)\) is odd. Indeed, modulo 2 this map is multiplication by \(1+X+X^2\) on \(\mathbb F_2[X]/(X^3)\), where it has inverse \(1+X\). Its rational inverse therefore has odd denominators, \(K\) is odd, and \(R\equiv1+X\pmod2\). In particular \(R(x)\) and \(r\) are even for odd \(x\).

Under \(m\equiv3\pmod8\), one has \(I\equiv3L(1-q)\pmod8\), a multiple of 4 because \(L\) is even and \(q\) is odd. Also \(J\equiv6R(x)\pmod8\). The displayed cleared identity then has left side
\[
4\bigl(R(x)+K+r\bigr)\equiv4\pmod8,
\]
a contradiction. This uses the exact expressions for \(I,J\) supplied by the excess equation. Once those expressions are used, no additional residue test of the excess equation is needed.

## Independent odd-prime checks

The checker forms the primitive integral polynomial of the quadratic relation in \((x,q,m)\) by dividing the full coefficient content before reduction. It separately imposes the exact excess polynomial
\[
2(m-3)S(x)(q^2+q+1)-2mh(x)q^2-m-x=0.
\]
The conditions \(105\mid m\), \(m\equiv3\pmod{32}\), and \(12\mid x-m\) are projected to each modulus, and the three near primes and \(q\) are required to be units. No inversion of an evaluated denominator or deletion of a singular residue is needed. Exhaustive digit lifting tests powers through \(2^8,3^3,5^2,7^2\). At moduli 2 and 4 every profile has surviving rows. At modulus 8 all are empty. Modulo 5 only \((-2,2,4)\), \((-2,2,8)\), and \((2,4,8)\) survive. The first and third die modulo 7, and the second dies modulo 3. The odd-prime check uses the unit assumption, which holds once the tail primes exceed 7. The parity proof does not require this size condition.

There are no remaining offset profiles once the exact quadratic relation holds. The intermediate-scale estimate forces this relation eventually along any sequence with \(q/x\to\infty\) and \(q^2/x^3\to0\), so no such sequence exists under the core congruences. Finite candidates at which the quadratic relation has not yet become exact remain outside this certificate. The replay does not give an effective cutoff for that step.
