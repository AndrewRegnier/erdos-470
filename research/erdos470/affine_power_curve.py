"""Ramification certificates for the large-far-prime curves at near degree 3 or 4."""
from collections import Counter
from itertools import combinations, product
from math import prod
from flint import fmpq_poly

X = fmpq_poly([0, 1])
OFFSETS = (-14, -2, 2, 4, 8, 20)


def curve(offsets, exponents):
    h = s = X**0
    for c, a in zip(offsets, exponents):
        p = X+c
        h *= p**a
        s *= sum(p**i for i in range(a+1))
    n = h.degree()
    r0, r1, r2 = (s*X**i % h for i in range(3))
    a, b = r0[n-1], r1[n-1]
    c, d = r0[n-2], r1[n-2]
    v = (-d*r2[n-1] + b*r2[n-2]) / (a*d-b*c)
    u = (c*r2[n-1] - a*r2[n-2]) / (a*d-b*c)
    poly = X**2+u*X+v
    t, remainder = divmod(poly*s, h)
    assert remainder.degree() == n-3
    return 6*remainder, 3*t + X*(t-poly), 6*poly*s + X*poly


def simple_branch_count(a, b, c, power):
    # For a*y^power - b*y - c, a repeated root is -power*c/((power-1)*b).
    crit = power*a*(-power*c)**(power-1) - (power-1)**(power-1)*b**power
    repeated = crit.gcd(crit.derivative())
    radical = crit // repeated
    simple = radical // radical.gcd(repeated * a * b * c)
    return simple.degree()


def verify():
    counts = Counter()
    bounds = {}
    for offsets in combinations(OFFSETS, 3):
        for exponents in product((1, 2), repeat=3):
            n = sum(exponents)
            if n > 4:
                continue
            a, b, c = curve(offsets, exponents)
            assert c.degree() == a.degree()+5 and b.degree() <= 2
            # The original arithmetic solution must also obey m((T-C)q+C)=3Tq.
            # Both 5 and 7 divide m. At b=3 this excludes every curve profile.
            sigma = prod(sum((X+k)**i for i in range(e+1)) for k, e in zip(offsets, exponents))
            near = prod((X+k)**e for k, e in zip(offsets, exponents))
            quadratic = c // (6*sigma+X)
            t = (quadratic * quadratic.denom() * sigma) // near
            def locally_possible(prime):
                for center in range(prime):
                    if int(t(center)) % prime or any((center+k) % prime == 0 for k in offsets):
                        continue
                    for q in range(1, prime):
                        if (6*int(sigma(center))*(1+q+q*q+q**3)+center) % prime == 0:
                            return True
                return False
            assert not all(locally_possible(p) for p in (5, 7))
            for power in (3, 4):
                branches = simple_branch_count(a, b, c, power)
                assert branches >= power+1
                key = n, power
                bounds[key] = min(branches, bounds.get(key, branches))
                counts[key] += 1
    print('profiles', dict(counts), 'minimum simple finite branch points', bounds)


if __name__ == '__main__':
    verify()
