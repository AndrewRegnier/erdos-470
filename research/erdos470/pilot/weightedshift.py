"""Rational certificate for the weighted shifted-prime moment bound.

Standard library only. No floating-point arithmetic. See weightedshift.md.
"""
from fractions import Fraction as Q


def log_bounds(x, terms=8):
    """Enclose log(x) via 2 atanh((x-1)/(x+1)) and a geometric tail."""
    assert x >= 1
    y = (x - 1) / (x + 1)
    assert isinstance(y, Q) and 0 <= y < 1
    lo = sum(2 * y**j / j for j in range(1, 2*terms, 2))
    return lo, lo + 2 * y**(2*terms+1) / ((2*terms+1) * (1-y*y))


def decimal(x, places=15, upper=False):
    """Round nonnegative rationals outwards for display."""
    assert isinstance(x, Q) and x >= 0
    z = x * 10**places
    k = (z.numerator + (z.denominator-1 if upper else 0)) // z.denominator
    return f'{k // 10**places}.{k % 10**places:0{places}d}'


def weights():
    # At .19, .20, ..., .30 the interpolation values in thousandths.
    knots = [190, 190, 187, 181, 171, 158, 141, 121, 98, 71, 42, 10]
    for i in range(190, 300):
        j, r = divmod(i-190, 10)
        # Midpoint is (2r+1)/20 of the way through its knot interval.
        w = Q((19-2*r)*knots[j] + (2*r+1)*knots[j+1], 20000)
        a, b = Q(i, 1000), Q(i+1, 1000)
        assert 0 < w <= a < b
        yield a, b, w


def wedge_area(a, b, c, d):
    """Area of the part of the rectangle above x+y=1/2."""
    def cap(z):
        return max(Q(0), z-Q(1, 2))**2 / 2
    area = cap(b+d) - cap(a+d) - cap(b+c) + cap(a+c)
    assert 0 <= area <= (b-a)*(d-c)
    return area


def main():
    assert __debug__
    t = Q(19, 100)
    bins = list(weights())
    assert bins[0][0] == t and bins[-1][1] == Q(3, 10)
    assert all(i[1] == j[0] for i, j in zip(bins, bins[1:]))
    assert t + bins[-1][1] < Q(1, 2)
    mu_lo = mu_hi = t
    diag_hi = t*t/2
    for a, b, w in bins:
        lo, hi = log_bounds(b/a)
        mu_lo += w*lo
        mu_hi += w*hi
        diag_hi += w*w*hi

    area_total = extra = Q(0)
    for a, b, w in bins:
        for c, d, z in bins:  # ordered, including pairs in the same bin
            if b+d <= Q(1, 2):
                continue
            area = wedge_area(a, b, c, d)
            area_total += area
            xmin = max(a, Q(1, 2)-d)
            ymin = max(c, Q(1, 2)-b)
            extra += w*z*area*(2/(1-b-d)-1)/(xmin*ymin)
    assert area_total == Q(1, 200)
    v_hi = diag_hi + extra
    print('constant bins =', len(bins))
    print('ordered wedge area =', area_total)
    print('mu in', decimal(mu_lo), decimal(mu_hi, upper=True))
    print('diagonal <=', decimal(diag_hi, upper=True))
    print('wedge correction <=', decimal(extra, upper=True))
    print('variance <=', decimal(v_hi, upper=True))

    # Simple rounded bounds are also sufficient for the final inequality.
    mu, v = Q('0.253659191935'), Q('0.030108920009')
    assert mu <= mu_lo <= mu_hi < 1 and 0 < v_hi <= v
    k = Q('0.554378')
    A = 1-mu
    margin = Q(1, 2)-A*k
    residual = margin**2 - v*k*(1-k)
    derivative = -2*A*margin - v*(1-2*k)
    # Convex quadratic (1/2-A*x)^2 - v*x*(1-x) is positive and
    # decreasing on [0,k]. The unsquared margin is positive there.
    assert margin > 0 and residual > 0 and derivative < 0
    print('margin at k =', margin)
    print('squared residual at k =', residual)
    print('derivative at k =', derivative)
    print('certified k =', decimal(k, 6))

    # 2^k = exp(k log 2) is bounded below by a positive Taylor partial sum.
    y = k * log_bounds(Q(2), 20)[0]
    term = lower = Q(1)
    for j in range(1, 19):
        term *= y / j
        lower += term
    assert lower > Q('1.468535')
    print('2^k >', decimal(lower))


if __name__ == '__main__':
    main()
