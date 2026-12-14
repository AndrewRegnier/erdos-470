"""Test all excesses up to 60,006 when sigma(n) is supported on 2 and 3."""
from functools import lru_cache
from math import gcd

from excess_two_smooth import bezout, impose, logarithms, prime, upper_bound
from two_prime_primitive import represented

UPPER, PRIMES = upper_bound((3,), 100_000)
FORBIDDEN = [p for p in range(5, 1300, 2) if prime(p) and p not in PRIMES]


def restrict(offset, rows, p, h):
    """Solve 2^a 3^b = h mod p on a coset, returning it and whether forced."""
    if h % p == 0:
        return None, False
    logs = logarithms(p)
    u, v = logs[2], logs[3]
    modulus = p - 1
    coeffs = [(u*x + v*y) % modulus for x, y in rows]
    target = (logs[h % p] - u*offset[0] - v*offset[1]) % modulus
    g, x, y = bezout(*coeffs)
    if not g:
        return ((offset, rows), True) if not target else (None, False)
    divisor = gcd(g, modulus)
    if target % divisor:
        return None, False
    period = modulus // divisor
    step = (target // divisor) * pow(g // divisor, -1, period) % period
    new_offset = [offset[i] + step*(x*rows[0][i] + y*rows[1][i]) for i in range(2)]
    basis = impose(rows, coeffs, modulus)
    # The returned basis is upper triangular. Reduce to its fundamental domain.
    for i in range(2):
        multiple = new_offset[i] // basis[i][i]
        new_offset = [a - multiple*b for a, b in zip(new_offset, basis[i])]
    return (new_offset, basis), False


def forced(offset, rows, modulus, h):
    def value(row):
        return pow(2, row[0], modulus) * pow(3, row[1], modulus) % modulus
    return value(offset) == h % modulus and all(value(row) == 1 for row in rows)


@lru_cache(10000)
def pseudoperfect_core(divisors):
    excess = sum(divisors) - 2 * divisors[-1]
    return excess >= 0 and represented(divisors[:-1], excess)


def check(h):
    mask = (1 << (6*h + 1)) - 1

    def visit(i, offset, rows, upper, absent, divisors):
        if 2 * upper <= 3:
            return 1
        if any(forced(offset, rows, p, h) for p in FORBIDDEN + absent):
            return 1
        if any(forced(offset, rows, p*p, h) for p in (5, 7, 11, 17, 23, 31)):
            return 1
        if pseudoperfect_core(divisors):
            return 1
        sums = 1
        for d in divisors[:-1]:
            if d > 6*h:
                break
            sums = (sums | (sums << d)) & mask
        if sums >> (6*h):
            return 1
        if i == len(PRIMES) or PRIMES[i] > 12000:
            raise ArithmeticError('unresolved branch', h, offset, rows, divisors[-1])
        p = PRIMES[i]
        restricted, required = restrict(offset, rows, p, h)
        nodes = 1
        if restricted:
            enlarged = tuple(sorted((*divisors, *(p*d for d in divisors))))
            nodes += visit(i+1, *restricted, upper, absent, enlarged)
        if not required:
            nodes += visit(i+1, offset, rows, upper*p/(p+1), absent + [p], divisors)
        return nodes

    return visit(0, [0, 0], [[1, 0], [0, 1]], UPPER, [], (1, 3))


if __name__ == '__main__':
    print('Nodes:', sum(check(h) for h in range(1, 10_002, 2) if h % 3))
