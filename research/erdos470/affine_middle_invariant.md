# The intermediate scale at near degree three and far exponent two

Fix three offsets from $\{-14,-2,2,4,8,20\}$ with squarefree near product $h=\prod_i(x+c_i)$ and $S=\prod_i(x+c_i+1)$. There is no unbounded sequence of solutions of the deficiency-six excess equation with far exponent two, $q/x\to\infty$, and $q^2/x^3\to0$. The proof below derives the quadratic relation between the two integral quotients and excludes its possible $q\asymp x^{4/3}$ branches by exact rational series. [Independent curve proof](affine_middle_curve.md)

## The quadratic relation and the forced scale

Use $e=m+x$, $Y=2(m-3)(q^2+q+1)$, and $Z=(m-3)Sq-mh(q-1)$. Choose $K>0$ and an integral polynomial $R$ of degree at most two with $SR\equiv K\pmod h$. Write $r=[x^2]R$, $\beta=[x^2]h$, and $A_j=[x^{-j}](S/h)$, so $A_1=3$ and $a=A_2=3-\beta$. Put $C=3x-a$, $D=CS\bmod h=\delta x+d$, where $\delta=3A_3-a^2$, and $\eta=d-\beta\delta=3A_4-aA_3$. The exact equations give the integral quotients
\[
J=(KY-eR)/h,\qquad I=(CZ-(m-3)qD)/h.
\]
The first follows from $SY\equiv e\pmod h$ and the second from $Z\equiv(m-3)qS\pmod h$.

Put $u=1/x$, $v=q/x$, $z=m/x$, and $z_0=3v/(3v+1)$. The exact excess equation gives $z=z_0+u z_1+O(u^2)$ uniformly for $v\ge1$, with
\[
z_1=3-\frac{3(a+3/v+1/v^2)}{(3+1/v)^2}.
\]
Indeed, with $F=(S/h)(1+u/v+u^2/v^2)$ and $b_0=1/(2h q^2)$, the equation is $z=(3uF+b_0)/(F-1-b_0)$. Now let $r_1=[x]R-\beta r$. Substituting and using $Zq^2=(m-3)S+e(q-1)/2$ gives
\[
\begin{aligned}
J&=J_0+u J_1+O(u^2v^2),& J_0&=2Kz_0v^2-r(1+z_0),\\
J_1&=2K[(z_1-3-\beta z_0)v^2+z_0v]-r z_1-r_1(z_0+1),\\
I&=I_0+u I_1+O(u^2v),& I_0&=z_0(3/v^2-\delta v),\\
I_1&=(z_1-3)(3/v^2-\delta v)+z_0[(9-a)/v^2-\eta v].
\end{aligned}
\]
Define
\[
P(I)=2K\left[(I/\delta)^2-I/(3\delta)-1/9\right]-2r.
\]
Matching the $v^2$, $v$, and constant terms in $J_0$ and $P(I_0)$ gives this quadratic. The first remaining terms are
\[
J-P(I)=L/v+M v^2/x+O(v^{-2}+v/x+v^2/x^2),
\quad L=\frac{4K}{27}+\frac r3+\frac{12K}{\delta},\qquad M=2K\left(\frac a3-\beta-\frac{2\eta}{\delta}\right).
\]
As $v\to\infty$ and $v^2/x\to0$, the difference tends to zero in a fixed rational lattice. Therefore $J=P(I)$ eventually. Multiplying the residual by $v$ gives $v^3/x\to-L/M$. Here $L>0$ and $M\ne0$ for all 20 triples. Ten have $M>0$ and close immediately. In each of the other ten, $t_0=-L/M>0$, $q\sim t_0^{1/3}x^{4/3}$, and $s=x-m\sim x/(3v)$. The last conclusion follows from $m/x=z_0+O(1/x)$.

## An integral obstruction on each remaining branch

Set $w=1/v$ and $u=w^3t$. The preceding residual shows that $(J-P(I))/w$ extends analytically at $(w,t)=(0,t_0)$ with value $L+Mt$ at $w=0$. Its expression has rational coefficients. Since $M\ne0$, the implicit power series $t(w)$ is unique near that point and has rational coefficients. Then $x=w^{-3}/t(w)$, while $I$ has leading term $-\delta/w$.

There is a unique rational cubic $X_0(I)$ whose Laurent coefficients through the constant term match those of $x$. Its coefficients can be found by matching the leading, quadratic, linear, and constant terms successively. The exact calculation below gives $x-X_0(I)=c w+O(w^2)$ with $c\ne0$ on every surviving branch. Since $x$ and $I$ are integers, this difference belongs to a fixed rational lattice, forcing it to equal zero eventually. The nonzero residual rules that out.

| Offsets | $t_0$ | Sign of $c$ |
| --- | ---: | ---: |
| $(-14,-2,2)$ | $199217/16336320$ | $+$ |
| $(-14,-2,4)$ | $156096349/10475665200$ | $+$ |
| $(-14,-2,8)$ | $305108399/7439560128$ | $+$ |
| $(-14,2,4)$ | $31447/4069800$ | $-$ |
| $(-14,2,8)$ | $55477/6240360$ | $+$ |
| $(-14,4,8)$ | $116960383/17036182800$ | $-$ |
| $(-14,4,20)$ | $382866703/9893683800$ | $+$ |
| $(-14,8,20)$ | $56049989/6989782800$ | $+$ |
| $(-2,2,4)$ | $157/1680$ | $+$ |
| $(-2,4,8)$ | $658127/11642400$ | $+$ |

For the calculation, $H=u^3h$, $S_0=u^3S$, $R_0=u^2R$, $g=1+uw+u^2w^2$, and $V=(S_0g-H)/u$. The exact analytic expressions are
\[
z=\frac{3S_0 g+u^4w^2/2}{V-u^4w^2/2},\quad
w^2J=\frac{2K(z-3u)g-(z+1)w^2R_0}{H},
\]
\[
wI=\frac{(z-3u)(3-au)w^3 S_0+(z+1)(3-au)u^2w^2(1-uw)/2-(z-3u)(\delta+du)}{H}.
\]
With $u=w^3t$, the coefficient of $w^{3+i}$ in $w^2(J-P(I))$ depends on the unknown coefficient $[w^i]t$ with slope $M$. Computing through $i=4$ therefore suffices to check the coefficient of $w$ in $x-X_0(I)$. The following runs in the existing python-flint environment and uses no floating-point arithmetic.

```python
from itertools import combinations
from math import prod
from flint import ctx, fmpq, fmpq_poly as Poly, fmpq_series as Series

ctx.cap = 10
x, w = Poly([0, 1]), Series([0, 1])
survivors = 0
for offsets in combinations((-14, -2, 2, 4, 8, 20), 3):
    h = prod(x + c for c in offsets)
    S = prod(x + c + 1 for c in offsets)
    gcd, inverse, _ = S.xgcd(h)
    assert gcd == Poly([1])
    inverse %= h
    K = inverse.denom()
    R = K * inverse
    r = R[2]
    beta = h[2]
    a = 3 - beta
    D = ((3*x - a) * S) % h
    delta, d = D[1], D[0]
    eta = d - beta*delta
    L = fmpq(4*K, 27) + r/3 + 12*K/delta
    M = 2*K*(a/3 - beta - 2*eta/delta)
    assert L > 0 and M
    if M > 0:
        continue
    survivors += 1
    t0 = -L/M
    hc, sc, rc = (f.coeffs()[::-1] for f in (h, S, R))

    def scaled(t):
        u = w**3 * t
        H, S0, R0 = (sum(c*u**i for i, c in enumerate(cs))
                     for cs in (hc, sc, rc))
        g = 1 + u*w + u**2*w**2
        V = sum((sc[i] - hc[i])*u**(i-1) for i in range(1, 4)) + w*S0 + u*w**2*S0
        z = (3*S0*g + u**4*w**2/2) / (V - u**4*w**2/2)
        Iw = ((z-3*u)*(3-a*u)*w**3*S0
              + (z+1)*(3-a*u)*u**2*w**2*(1-u*w)/2
              - (z-3*u)*(delta+d*u)) / H
        Jw2 = (2*K*(z-3*u)*g - (z+1)*w**2*R0) / H
        F = Jw2 - 2*K*((Iw/delta)**2 - w*Iw/(3*delta) - w**2/9) + 2*r*w**2
        return F, Iw

    coeffs = [t0]
    for i in range(1, 5):
        F, _ = scaled(Series(coeffs))
        coeffs.append(-F[i+3]/M)
    F, Iw = scaled(Series(coeffs))
    assert all(F[i] == 0 for i in range(8))
    residual = 1 / Series(coeffs)
    for degree in (3, 2, 1, 0):
        c = residual[3-degree] / Iw[0]**degree
        residual -= c*w**(3-degree)*Iw**degree
    assert all(residual[i] == 0 for i in range(4)) and residual[4]
    print(offsets, t0, '+' if residual[4] > 0 else '-')
assert survivors == 10
```
