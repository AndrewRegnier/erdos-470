"""Check the support of sigma for an odd squarefree solution to sigma(n)=2n+2."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import gcd, isqrt, prod

@lru_cache(None)
def prime(p):
    return p >= 2 and all((p % d for d in range(2, isqrt(p) + 1)))

def smooth_successors(support, cutoff):
    values = [2]
    for q in (2,) + support:
        new = []
        for v in values:
            while v <= cutoff:
                new.append(v)
                v *= q
        values = new
    return sorted(values)

def upper_bound(support, cutoff):
    values = smooth_successors(support, cutoff)
    ps = [v - 1 for v in values if prime(v - 1) and v - 1 not in support]
    total = prod((Fraction(q, q - 1) for q in support))
    tail = total - sum((Fraction(1, v) for v in values))
    bound = prod((Fraction(p + 1, p) for p in ps)) / (1 - tail)
    return (bound, ps)

def bezout(a, b):
    if not b:
        return (a, 1, 0)
    (d, x, y) = bezout(b, a % b)
    return (d, y, x - a // b * y)

def mix(rows, i, j, a, b):
    """Replace two basis rows by a unimodular Bezout transformation."""
    (d, x, y) = bezout(a, b)
    (left, right) = (rows[i], rows[j])
    rows[i] = [x * u + y * v for (u, v) in zip(left, right)]
    rows[j] = [-(b // d) * u + a // d * v for (u, v) in zip(left, right)]
    return d

def reduce_rows(rows):
    for i in range(len(rows)):
        for j in range(i + 1, len(rows)):
            if rows[j][i]:
                mix(rows, i, j, rows[i][i], rows[j][i])
        if rows[i][i] < 0:
            rows[i] = [-x for x in rows[i]]
        for j in range(i):
            q = rows[j][i] // rows[i][i]
            rows[j] = [a - q * b for (a, b) in zip(rows[j], rows[i])]
    return rows

@lru_cache(None)
def logarithms(p):
    for base in range(2, p):
        logs = {}
        x = 1
        for i in range(p - 1):
            if x in logs:
                break
            logs[x] = i
            x = x * base % p
        if len(logs) == p - 1:
            return logs
    raise ArithmeticError(p)

def residues(p, bases, rows):
    logs = logarithms(p)
    v = [logs[q % p] for q in bases]
    return [sum((a * b for (a, b) in zip(row, v))) % (p - 1) for row in rows]

def impose(rows, values, modulus):
    """Restrict the lattice to the kernel of one modular scalar product."""
    rows = [row[:] for row in rows]
    z = values[:]
    for j in range(1, len(z)):
        if z[j]:
            z[0] = mix(rows, 0, j, z[0], z[j])
    multiplier = modulus // gcd(modulus, z[0])
    rows[0] = [multiplier * v for v in rows[0]]
    return reduce_rows(rows)

def exclude(S):
    (bound, ps) = upper_bound(S, 10 ** 7)
    bases = (2,) + S
    forced = [p for p in ps if bound * p < 2 * (p + 1)]
    choices = [p for p in ps if p not in forced]
    rows = [[int(i == j) for j in range(len(bases))] for i in range(len(bases))]
    for p in forced:
        rows = impose(rows, residues(p, bases, rows), p - 1)
    bad = [p for p in range(3, 1000, 2) if prime(p) and p not in bases and (p not in ps)]

    def visit(i, U, mat):
        for p in bad:
            if not any(residues(p, bases, mat)):
                return 1
        p = choices[i]
        z = residues(p, bases, mat)
        sub = 0
        if U * p >= 2 * (p + 1) and any(z):
            sub = visit(i + 1, U * p / (p + 1), mat)
        return 1 + sub + visit(i + 1, U, impose(mat, z, p - 1))
    return visit(0, bound, rows)

def main():
    primes = [p for p in range(3, 127, 2) if prime(p)]
    maxima = (Fraction(159, 100), Fraction(187, 100), Fraction(197, 100), Fraction(2))
    left = []
    for (k, maximum) in enumerate(maxima):
        if k:
            extra = prod((Fraction(p, p - 1) for p in primes[:k - 1])) / 126
            assert maxima[k - 1] / (1 - extra) < maximum
        for S in combinations(primes, k):
            (bound, _) = upper_bound(S, 10 ** 5)
            if bound >= maximum:
                assert k == 3
                left.append(S)
    print('Remaining supports', left, flush=True)
    for S in left:
        print(S, exclude(S), flush=True)
if __name__ == '__main__':
    main()
