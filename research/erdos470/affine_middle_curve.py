"""Newton slopes of the curve from the quadratic relation at intermediate q."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import prod
from flint import fmpq_poly, fmpq_mpoly_ctx

CTX = fmpq_mpoly_ctx.get(['x', 'q'])
X, Q = CTX.gens()
U = fmpq_poly([0, 1])


def lift(p):
    return sum((X**i)*p[i] for i in range(p.degree()+1))


def invariant_equation(offsets):
    h = prod(U+c for c in offsets)
    s = prod(U+c+1 for c in offsets)
    g, r, _ = s.xgcd(h)
    assert g == 1 and r.degree() == 2
    t = (r*s-1)//h
    # Expand S/h through the third reciprocal power.
    bb = (s-h)[1]-3*h[2]
    cc = (s-h)[0]-3*h[1]-bb*h[2]
    delta = 3*cc-bb*bb
    linear = 3*X-bb
    geom = Q**2+Q+1
    mn = 6*lift(s)*geom + X
    md = 2*lift(s)*geom - 2*lift(h)*Q**2 - 1
    i = mn*(linear+9*Q) - 3*Q*(linear+9)*md
    j = 2*mn*Q**2*lift(r) - 2*(mn-3*md)*geom*lift(t)
    # I=i/md, J=j/md, w=-I/delta; J=2*(w^2+w/3-1/9)-2*r[2].
    return (9*delta**2*j*md - 18*i**2 + 6*delta*i*md
            + (2+18*r[2])*delta**2*md**2)


def infinity_slopes(poly):
    # Upper Newton polygon at x=infinity; record exponents log(q)/log(x).
    by_q = {}
    for (i, j), _ in poly.terms():
        i, j = int(i), int(j)
        by_q[j] = max(i, by_q.get(j, -1))
    def slope(a, b):
        return Fraction(b[1]-a[1], b[0]-a[0])
    hull = []
    for pt in sorted(by_q.items()):
        while len(hull)>=2 and slope(hull[-2], hull[-1])<=slope(hull[-1], pt):
            hull.pop()
        hull.append(pt)
    return tuple(-slope(a,b) for a,b in zip(hull,hull[1:]))


def verify():
    rows = Counter()
    for offsets in combinations((-14,-2,2,4,8,20),3):
        polynomial = invariant_equation(offsets)
        assert polynomial
        _, factors = polynomial.factor()
        assert len(factors) == 1 and factors[0][1] == 1
        for f, _ in factors:
            slopes = infinity_slopes(f)
            rows[slopes] += 1
            assert slopes == (Fraction(1), Fraction(4, 3)), (offsets, slopes)
    for slopes, num in rows.items():
        print(num, [str(s) for s in slopes])


if __name__ == '__main__':
    verify()
