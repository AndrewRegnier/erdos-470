"""Lower bounds for the square cofactor at fixed dominant exponents and excess three."""
from fractions import Fraction
from math import isqrt, prod, log, log1p
from sys import argv
from itertools import product


def primes_through(n):
    return [r for r in range(2, n + 1)
            if all(r % d for d in range(2, isqrt(r) + 1))]


def geom(r, length, modulus):
    if r % modulus == 1:
        return length % modulus
    return ((pow(r, length, modulus) - 1) * pow(r - 1, -1, modulus)) % modulus


def local_bounds(a, primes, *, absent=(), cannot_divide_sigma=()):
    # If ell divides sigma(x²), T(p)=p^(2a)-3p+3 must vanish there.
    forbidden = list(cannot_divide_sigma)
    for ell in primes:
        units = [1] if ell in (2, 3) else range(1, ell)
        twice_squares = {2*z*z % ell for z in range(ell)}
        if not any((pow(z, 2*a, ell) - 3*z + 3) % ell == 0 and
                   (geom(z, 2*a+1, ell) - 3*z) % ell in twice_squares
                   for z in units):
            forbidden.append(ell)
    costs = {}
    for r in primes:
        if r < 5 or r in absent:
            continue
        # A prime dividing x requires a root of the cofactor polynomial mod r.
        if not any((geom(z, 2*a+1, r) - 3*z) % r == 0 for z in range(1, r)):
            continue
        exponent = 1
        while exponent <= 20 and any(
                geom(r, 2*exponent+1, ell) == 0 for ell in forbidden):
            exponent += 1
        costs[r] = exponent
    return costs


def lower_bound(a, primes, costs, K):
    last = primes[-1]
    assert (last + 1)**K <= (last + 1) * last**K
    chosen = [(r, b) for r, b in costs.items() if r**K > r**b * (r-1)**K]
    # For each exact r^b || x, bound its index to the Kth power divided by r^b.
    base = Fraction(2 * (10**8-1), 10**8)
    for r, _ in chosen:
        base *= Fraction(r-1, r)
    z = prod(r**b for r,b in chosen) * base**K
    return z.numerator // z.denominator, len(chosen)


def certify(a, excluded=(), forbidden=()):
    table = primes_through(1000)
    costs = local_bounds(a, table, absent=excluded, cannot_divide_sigma=forbidden)
    weights = [(log1p(1/(r-1)),b*log(r)) for r,b in costs.items()]
    def score(k):
        return k*log(2*(10**8-1)/10**8)-sum(max(0.0,k*a-b) for a,b in weights)
    # The choice of K may be heuristic; the bound computed with K is exact.
    k = max(range(100,6801,50),key=score)
    return lower_bound(a,table,costs,k)[0]


if __name__ == '__main__':
    for a in map(int,argv[1:] or [2]):
        split = (5,7,31,79) if a == 2 else ()
        bounds=[]
        for flags in product((False,True),repeat=len(split)):
            absent = [r for r,f in zip(split,flags) if not f]
            forbidden = [r for r,f in zip(split,flags) if f]
            bounds.append(certify(a,absent,forbidden))
        print('a',a,'x greater than',min(bounds),flush=True)
