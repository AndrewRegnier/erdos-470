# The intermediate last prime at near degree three and far exponent two

No unbounded sequence of missing affine excesses has squarefree near product $h$, far exponent two, $q/x\to\infty$, and $q^2/x^3\to0$. This result concerns the shift $s=x-m$ allowed to grow. The integer quotients that increase in this range satisfy an additional quadratic equation. The equation reduces each offset triple to an irreducible plane curve to which Runge's theorem applies.

Write $v=q/x$, $z=m/x$, $S=\sigma(h)$ as a polynomial, and $S/h=1+3/x+B/x^2+C/x^3+O(x^{-4})$. Put $\delta=3C-B^2>0$, $C_1=3x-B$, and write $C_1 S=h(C_1+9)+D_1$. Take the rational inverse $R$ of $S$ modulo $h$ with $\deg R=2$, write $SR=1+hT$, and let $r$ be the leading coefficient of $R$. All these polynomials are fixed on each of twenty offset triples. Their denominators are independent of $x$.

With $Y=2(m-3)(q^2+q+1)$, $e=m+x$, and $Z=(m-3)S q-mh(q-1)$, define
\[
 J=(Y-eR)/h=2mq^2R-YT,\qquad I=(Z C_1-(m-3)qD_1)/h=m(C_1+9q)-3q(C_1+9).
\]
Both belong to fixed rational lattices. Let $z_0=3v/(3v+1)$. The exact formula
\[
 m=\frac{6S(q^2+q+1)+x}{2S(q^2+q+1)-2h q^2-1}
\]
gives $z=z_0+O(1/x)$ uniformly for $v\ge1$: divide numerator by $h q^2$ and denominator by $h q^2/x$ and use the expansion of $S/h$. The denominator after scaling has leading term $6+2/v$. Also $Zq^2=(m-3)S+(m+x)(q-1)/2$ and $D_1/h=\delta/x^2+O(x^{-3})$. These exact identities give
\[
 J=2z_0v^2-r(1+z_0)+O(v^2/x),\qquad I=3z_0/v^2-\delta z_0 v+O(v/x).
\]
Set $w=-I/\delta$. Then $w=v-1/3+1/(9v)+O(v^{-2}+v/x)$. Squaring and collecting terms gives
\[
 J-2(w^2+w/3-1/9)+2r=O(1/v+v^2/x)\to0 .
\]
The left side belongs to a fixed rational lattice, so it is exactly zero eventually.

Substitute the displayed rational expression for $m$ into that quadratic identity and clear denominators. For every offset triple, exact factorization over $\mathbb Q[x,q]$ gives a nonzero irreducible polynomial. Its upper Newton polygon for $q$ at $x=\infty$ has two distinct pole orders, $1$ and $4/3$. These assertions include any cleared factors and are reproduced by the [exact checker](affine_middle_curve.py).

If the polynomial is geometrically reducible, a rational point belongs to the intersection of distinct geometric components, giving only finitely many such points. Otherwise the two Newton slopes give two nonempty, disjoint Galois-stable groups of places over infinity on the normalization: the ratio of the pole order of $q$ to that of $x$ is invariant under Galois action. Runge's theorem for integer points on affine curves therefore gives only finitely many integer pairs $(x,q)$. This contradicts an unbounded sequence. An effective cutoff or enumeration of these integral points is a separate task.

The exact quadratic relation itself is impossible for covered cores, by a uniform obstruction modulo 8. This removes every integral point satisfying the core hypotheses after exactness holds. [Proof](affine_middle_residues.md)
