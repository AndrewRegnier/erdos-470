"""Exclude odd excess two when oddpart(n+1) is a prime power with smooth predecessor."""

from collections import defaultdict
from fractions import Fraction
from math import isqrt, prod

from mersenne_three_once import SMALL, TAIL, prime

BASE_CUTOFF = 8192
LENGTH_PRIMES = tuple(ell for ell in range(3, 44, 2) if prime(ell))
MERSENNE_SCALE = 2**(TAIL[0]-2)
MERSENNE_TAIL = Fraction(MERSENNE_SCALE, MERSENNE_SCALE-1)


def geom(p, length):
    return (p**length-1)//(p-1)


def integer_root(n, exponent):
    low = 1
    high = 1 << ((n.bit_length()+exponent-1)//exponent)
    while high-low > 1:
        midpoint = (low+high)//2
        if midpoint**exponent <= n:
            low = midpoint
        else:
            high = midpoint
    return low


def primitive_power_base(n):
    """Recover q from n=q^j if q is prime, allowing composite outputs."""
    for exponent in range(2, n.bit_length()):
        if prime(exponent):
            root = integer_root(n, exponent)
            if root**exponent == n:
                return primitive_power_base(root)
    return n


def smooth_predecessor(q):
    remaining = q-1
    for p in (2, *LENGTH_PRIMES):
        while remaining % p == 0:
            remaining //= p
    return remaining == 1


def small_even_exponents():
    candidates = defaultdict(dict)
    for p in range(3, BASE_CUTOFF+1, 2):
        if not prime(p):
            continue
        for ell in LENGTH_PRIMES:
            sigma = geom(p, ell)
            q = primitive_power_base(sigma)
            if (q-1) % ell or not smooth_predecessor(q):
                continue
            if any(q % d == 0 for d in range(3, min(BASE_CUTOFF, isqrt(q))+1, 2)):
                continue
            local_index = Fraction(sigma, p**(ell-1))
            candidates[q][p] = max(candidates[q].get(p, 1), local_index)
    return candidates


def mersenne_indices(q=None):
    factors = {p: Fraction(p+1, p) if p < 31 else Fraction(p, p-1)
               for p in (3, *SMALL) if p != q}
    if q == 5:
        factors.update({p: Fraction(geom(p, 4), p**3) for p in (3, 7)})
    return factors


def successor_index(q):
    if q >= 7:
        return Fraction(q-1, q-2)
    powers_of_two, powers_of_q = 8, 6
    successors = (2**i*q**j for i in range(1, powers_of_two+1)
                  for j in range(1, powers_of_q+1))
    inside = prod(Fraction(v, v-1) for v in successors if prime(v-1))
    omitted_two = Fraction(1, 2**powers_of_two)
    omitted_q = Fraction(1, q**powers_of_q)
    outside = (omitted_two + omitted_q - omitted_two*omitted_q)/(q-1)
    return inside/(1-outside)


def run():
    candidates = small_even_exponents()
    length_sum = sum(ell-1 for ell in LENGTH_PRIMES)
    generic_tail = Fraction(7*length_sum, 6*(BASE_CUTOFF-1))
    generic = MERSENNE_TAIL * prod(mersenne_indices().values()) * Fraction(6, 5)/(1-generic_tail)
    bounds = {'generic q >= 7': generic}
    for q in sorted({3, 5, *candidates}):
        factors = mersenne_indices(q)
        for p, index in candidates.get(q, {}).items():
            if p != q:
                factors[p] = max(factors.get(p, 1), index)
        length_sum = sum(ell-1 for ell in LENGTH_PRIMES if (q-1) % ell == 0)
        even_tail = Fraction(length_sum*q, (BASE_CUTOFF-1)*(q-1))
        bounds[q] = MERSENNE_TAIL * prod(factors.values()) * successor_index(q)/(1-even_tail)
    for q, bound in bounds.items():
        print(q, 'small even bases', sorted(candidates.get(q, {})), 'index upper', float(bound))
    unresolved = [q for q, bound in bounds.items() if bound >= 2]
    print('Unresolved', unresolved)
    if unresolved:
        raise SystemExit(1)


if __name__ == '__main__':
    run()
