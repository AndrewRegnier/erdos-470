"""Local exclusion of the exact intermediate-scale quadratic relation."""
from itertools import combinations, product
from math import gcd, prod

from flint import fmpq_mpoly_ctx, fmpq_poly

OFFSETS = (-14, -2, 2, 4, 8, 20)
CORE_MODULUS = 3360
CORE_RESIDUE = 1155
DEPTHS = ((2, 8), (3, 3), (5, 2), (7, 2))
CTX = fmpq_mpoly_ctx.get(['x', 'q', 'm'])
X, Q, M = CTX.gens()
U = fmpq_poly([0, 1])


def lift(poly):
    return sum(poly[i]*X**i for i in range(poly.degree() + 1))


def primitive_integer_terms(poly):
    terms = list(poly.terms())
    assert all(coefficient.denominator == 1 for _, coefficient in terms)
    content = gcd(*(int(coefficient) for _, coefficient in terms))
    assert content > 0
    return tuple((tuple(map(int, exponents)), int(coefficient)//content)
                 for exponents, coefficient in terms)


def quadratic(offsets):
    h = prod(U+c for c in offsets)
    s = prod(U+c+1 for c in offsets)
    g, inverse, _ = s.xgcd(h)
    assert g == 1 and inverse.degree() == 2
    k = inverse.denom()
    r = k*inverse
    t = (s*r-k)//h
    assert s*r == k+h*t
    assert k % 2 == 1 and tuple(int(r[j]) % 2 for j in range(3)) == (1, 1, 0)

    b = (s-h)[1]-3*h[2]
    c = (s-h)[0]-3*h[1]-b*h[2]
    delta = 3*c-b*b
    assert delta > 0 and int(delta) % 4 == 2
    linear = 3*X-b
    geom = Q**2+Q+1
    i = M*(linear+9*Q)-3*Q*(linear+9)
    j = 2*M*Q**2*lift(r)-2*(M-3)*geom*lift(t)
    polynomial = (9*delta**2*j-18*k*i**2+6*k*delta*i
                  +(2*k+18*r[2])*delta**2)
    return primitive_integer_terms(polynomial)


def evaluate(terms, values, modulus):
    return sum(coefficient*prod(v**e for v, e in zip(values, exponents))
               for exponents, coefficient in terms) % modulus


def exact_excess(offsets, x, q, m, modulus):
    h = prod(x+c for c in offsets)
    s = prod(x+c+1 for c in offsets)
    return (2*(m-3)*s*(q*q+q+1)-2*m*h*q*q-m-x) % modulus


def unit_rows(offsets, p, depth, terms):
    rows = [(0, 0, 0)]
    base = 1
    digits = tuple(product(range(p), repeat=3))
    for _ in range(depth):
        modulus = base*p
        core_step = gcd(CORE_MODULUS, modulus)
        shift_step = gcd(12, modulus)
        lifted = []
        for a, b, c in rows:
            for dx, dq, dm in digits:
                x, q, m = a+base*dx, b+base*dq, c+base*dm
                if (m-CORE_RESIDUE) % core_step or (x-m) % shift_step:
                    continue
                if q % p == 0 or any((x+offset) % p == 0 for offset in offsets):
                    continue
                if exact_excess(offsets, x, q, m, modulus) or evaluate(terms, (x,q,m), modulus):
                    continue
                lifted.append((x,q,m))
        rows = lifted
        base = modulus
        yield rows


def verify():
    alive = {p: [] for p, _ in DEPTHS}
    print('offsets, then counts at 2^1–2^8, 3^1–3^3, 5^1–5^2, 7^1–7^2')
    for offsets in combinations(OFFSETS,3):
        terms = quadratic(offsets)
        assert all(evaluate(terms,(x,q,3),8) == 4 for x,q in product(range(1,8,2), repeat=2))
        counts = []
        for p, depth in DEPTHS:
            levels = list(unit_rows(offsets,p,depth,terms))
            counts.append(tuple(map(len,levels)))
            if levels[0]:
                alive[p].append(offsets)
        assert counts[0] == (1, 2, 0, 0, 0, 0, 0, 0)
        print(offsets,*counts)
    assert alive[5] == [(-2,2,4), (-2,2,8), (2,4,8)]
    assert (-2,2,4) not in alive[7] and (2,4,8) not in alive[7]
    assert (-2,2,8) not in alive[3]
    assert not set(alive[3]).intersection(alive[5],alive[7])
    print('All twenty profiles excluded modulo 8 and independently by the unit tests at 3, 5 and 7.')


if __name__ == '__main__':
    verify()
