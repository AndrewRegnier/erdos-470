"""Exact local sieve for the affine branch with last prime q = excess - 17."""

from itertools import combinations, product
from math import gcd, isqrt, prod


OFFSETS = (-14, -2, 2, 4, 8, 20)
SURVIVOR = (-2, 8, 20)


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def tail(u, j, offsets):
    m = 105 * u
    return tuple(m + 12 * j + c for c in offsets) + (2 * m + 12 * j - 17,)


def equation(u, j, offsets):
    ps = tail(u, j, offsets)
    return (35 * u - 1) * prod(p + 1 for p in ps) - 35 * u * (prod(ps) + 1) - 2 * j


def derivative(u, j, offsets):
    ps = tail(u, j, offsets)
    inc = tuple(p + 1 for p in ps)
    return 12 * ((35 * u - 1) * sum(prod(inc[:i] + inc[i + 1:]) for i in range(4))
                 - 35 * u * sum(prod(ps[:i] + ps[i + 1:]) for i in range(4))) - 2


def small_shift_residues(offsets, ell, parities=None):
    for j in range(ell):
        ps = tuple(p % ell for p in tail(0, j, offsets))
        if not all(ps):
            continue
        if parities is None:
            if (prod(p + 1 for p in ps) + 2 * j) % ell == 0:
                yield j
            continue
        attained = {1}
        for p, parity in zip(ps, parities):
            power = sigma = 1
            values = set()
            for a in range(1, ell * (ell - 1) + 1):
                power = power * p % ell
                sigma = (sigma + power) % ell
                if a % 2 == parity:
                    values.add(sigma)
            attained = {a * b % ell for a in attained for b in values}
        if (-2 * j) % ell in attained:
            yield j


def lift(f, ell, j, depth):
    assert f(j) % ell == 0
    modulus = ell
    for _ in range(1, depth):
        choices = [j + k * modulus for k in range(ell) if f(j + k * modulus) % (ell * modulus) == 0]
        assert len(choices) == 1
        j = choices[0]
        modulus *= ell
    return j


def crt(residues):
    value = 0
    modulus = 1
    for m, residue in residues:
        value += modulus * ((residue - value) * pow(modulus, -1, m) % m)
        modulus *= m
    return value, modulus


def verify():
    squarefree = []
    parity_count = 0
    for offsets in combinations(OFFSETS, 3):
        rows = tuple(tuple(small_shift_residues(offsets, ell)) for ell in (5, 7))
        if all(rows):
            squarefree.append((offsets, *rows))
        count = sum(all(tuple(small_shift_residues(offsets, ell, parity)) for ell in (5, 7))
                    for parity in product((0, 1), repeat=4))
        assert count > 0
        parity_count += count
    assert parity_count == 270
    assert squarefree == [((-14, -2, 4), (0,), (5,)), ((-14, 2, 4), (0,), (3,)),
                          ((-2, 2, 4), (0,), (4,)), (SURVIVOR, (4,), (0, 5))]
    print("5 and 7 squarefree rows", squarefree, "general parity profiles", parity_count)

    # Model the allowed seed 23 to exact exponent one. Its divisor sum 24
    # must divide the formal core sigma (35*u - 1)/32.
    u2 = pow(35, -1, 256)
    half = lambda j: equation(u2, j, SURVIVOR) // 2
    assert all(equation(u2, j, SURVIVOR) % 2 == 0 for j in (0, 1))
    j2 = lift(half, 2, half(0) % 2, 11)
    rows = [(2**12, u2, j2)]
    for ell in range(3, 200, 2):
        if not prime(ell):
            continue
        u_values = (2,) if ell == 3 else (23,) if ell == 23 else range(1, ell)
        u, j = next((u, j) for u in u_values for j in range(ell)
                    if equation(u, j, SURVIVOR) % ell == 0
                    and derivative(u, j, SURVIVOR) % ell != 0
                    and all(p % ell for p in tail(u, j, SURVIVOR)))
        rows.append((ell**3, u, lift(lambda j: equation(u, j, SURVIVOR), ell, j, 3)))
    assert len(rows) == 46

    def check_class(rows):
        u, modulus = crt((ell, u) for ell, u, _ in rows)
        j, n = crt((ell, j) for ell, _, j in rows)
        assert modulus == n and equation(u, j, SURVIVOR) % modulus == 0
        assert u % 23**2 == 23 and (35 * u - 1) % (32 * 24) == 0
        assert gcd(u, modulus) == 23 and all(gcd(p, modulus) == 1 for p in tail(u, j, SURVIVOR))
        return modulus, u, j

    short = check_class(rows[:9])
    check_class(rows)
    print("short certificate modulus, u residue, j residue", *short)
    print("simultaneous local rows", len(rows), "through prime 199")


if __name__ == "__main__":
    verify()
