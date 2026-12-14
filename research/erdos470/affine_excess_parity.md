# Parity of cores in affine constant-excess identities

Let \(M\) be odd and deficient, with \(S=\sigma(M)\) and
\(D=2M-S>0\). For \(k\ge3\), let \(b_i\) be integer shifts and \(d_i\)
positive integers with \(L=\sum_i d_i\). Suppose

\[
P(T)=T\prod_{i=1}^k(T+b_i+d_i),\qquad
Q(T)=(T+L)\prod_{i=1}^k(T+b_i)
\]

differ by a nonzero constant. If \(z=LS/D\) is an integer and
\(p_i=(z+b_i)/d_i\) are odd integers, evaluating at \(z\) and at zero
gives

\[
E=S\prod_i(p_i+1)-(S+D)\prod_i p_i
=-\frac{D\prod_i b_i}{\prod_i d_i}.
\]

When the \(p_i\) are distinct primes coprime to \(M\), this is the
excess of \(M\prod_i p_i\).

**For \(k=3\) and every \(k\ge5\), the core \(M\) is a square.**
For a nonsquare core at \(k=4\), \(v_2(D)=5\) and \(v_2(E)=1\).
After removing a common power of two from the shifts and \(z\),
the exception also requires \(v_2(L)=4\) and \(v_2(d_i)=1\) for all \(i\).

## Normalize \(z\)

If \(z\) is even, every \(b_i+d_i\) is even, so \(P(T)=T^{k+1}\)
modulo two. Since \(Q\) splits and differs from \(P\) by a constant,
its offsets are all even or all odd. The all-odd case requires
\((T+1)^{k+1}=T^{k+1}+1\) modulo two, so \(k+1=2^j\).

Newton's identities give equality of the \(r\)-th power sums
of the offsets for \(1\le r\le k\). When \(j\ge3\), use
\(r=2^{j-1}\). An even offset contributes zero modulo \(2^{j+1}\),
and an odd offset contributes one. The two power sums disagree
because there are \(2^j\) terms. When \(j=2\), the cube sums
make the sum of the odd offsets zero modulo four. By the ordinary
sums the even offsets also sum to zero modulo four, so an even
number are two modulo four. Their squares sum to zero modulo eight,
whereas the four odd squares sum to four.

Thus if \(z\) is even, all \(b_i,d_i,L,z\) are even. Halving all of
them preserves the hypotheses and \(E\). Repetition reaches odd \(z\).

## Odd \(z\) and even \(L\)

For odd \(z\), \(P(T)=T(T+1)^k\) modulo two. Adding one gives no
root modulo two, so \(Q\) must have precisely one even offset.
If \(L\) is odd, then \(v_2(D)=v_2(S)\) since \(zD=LS\).
Both valuations are zero since \(S+D=2M\). Hence \(\sigma(M)\)
is odd and \(M\) is a square.

If \(L\) is even, it is the sole even offset of \(Q\). Every
\(b_i\) is odd and every \(d_i\) is even. Consequently \(v_2(S)=1\),
\(v_2(D)=1+v_2(L)\), and \(v_2(L)\ge\sum_i v_2(d_i)-1\) by the
integrality of \(E\).

In \(P(z+U)\) and \(Q(z+U)\) the distinguished offsets \(z\) and
\(z+L\) are odd. The other offsets for \(Q\) are \(d_i p_i\),
with valuations \(v_i=v_2(d_i)\). For \(P\) the corresponding
valuations are at least \(v_i+1\). If the \(v_i\) vary, let \(a\)
count those attaining the minimum. The coefficient of \(U^{k-a}\)
in \(Q(z+U)\) has a unique term of least valuation, given by
\(z+L\) and those \(a\) offsets. All terms of the corresponding
coefficient of \(P(z+U)\) have greater valuation, contrary to
equality of nonconstant coefficients. Thus all \(v_i\) equal
some \(v\ge1\).

For odd \(k\), \(v_2(L)=v\) and \(1+v<kv\), contradicting
integrality. For even \(k\), substitute \(U=2^vY\), divide by
\(2^{kv}\), and reduce modulo two. The two polynomials become
\(Y^k\) and \((Y+1)^k\), so \(k=2^j\).

Put \(A_i=d_i(p_i+1)/2^v\) and \(B_i=d_i p_i/2^v\).
Matching the power sums up to degree \(k\) gives

\[
\sum_i A_i^r-\sum_i B_i^r
=\frac{(z+L)^r-z^r}{2^{rv}}.
\]

The right side has valuation \(v_2(L)+v_2(r)-rv\). For odd \(r\)
this follows from the difference of odd powers. For even \(r\)
it follows by factoring differences of squares, since
\(v_2(L)\ge kv-1\ge3\). If \(k\ge8\), take \(r=k/2\). Then the
right side has valuation at least \((k-r)v+j-2\ge j+1\).
The left side is \(-2^j\) modulo \(2^{j+1}\) because every \(A_i\)
is even and every \(B_i\) is odd. This is a contradiction.

If \(k=4\), using \(r=4\) makes the left side \(-4\) modulo sixteen.
It follows that \(v_2(L)=4v\). If \(v\ge2\), the right sides for
\(r=1,2,3\) are divisible by four, eight, and four, respectively.
The earlier cube and square argument again gives a contradiction.
Therefore \(v=1\), \(v_2(L)=4\), \(v_2(D)=5\), and \(v_2(E)=1\).

The four-prime exception admits affine prime forms. Take \(L=80\),
\(b=(-17,19,27,91)\), and \(d=(6,42,26,6)\). The offsets come from
\(\{40,-57,-21,-13,51\}\) and its negation after adding 40 to both.
The sums and cube sums are zero before translation, and negation
preserves the even power sums. For \(z\equiv779\pmod{1092}\)
the forms are odd. At \(z=4055\) they give the primes
\(673,97,157,691\). The corresponding core would need
\(\sigma(M)/M=1622/827\) and would give excess \(323D/16\).
