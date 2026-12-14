"""Search two-prime-power completions with positive divisor-sum excess at most 32.

Run with an inclusive root bound and a square flag (0 for m=y, 1 for m=y²).
Requires python-flint.
"""
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt
import sys

from flint import fmpz


@lru_cache(maxsize=100000)
def prime(n):
    return n >= 2 and fmpz(n).is_prime()


def is_positive_power(value, base):
    if value < base:
        return False
    while value % base == 0:
        value //= base
    return value == 1


def verify(m, s, p, P, q, Q, e, stats):
    assert p < q and m % p and m % q and prime(p) and prime(q)
    assert is_positive_power(P, p) and is_positive_power(Q, q)
    n = m * P * Q
    assert s * ((P * p - 1) // (p - 1)) * ((Q * q - 1) // (q - 1)) == 2 * n + e
    stats['exact completions'] += 1
    reachable = 1
    for d in range(1, e + 1):
        if n % d == 0 and d < n:
            reachable |= reachable << d
    if not (reachable >> e) & 1:
        raise AssertionError(('witness', n, m, p, P, q, Q, e))


def stabilized_tail(m, s, p, first_power, q, targets, stats):
    if q % 2 == 0 or m % q == 0 or not prime(q):
        return
    K = s * p * q - 2 * m * (p - 1) * (q - 1)
    if K <= 0:
        return
    for e in targets:
        c = e * (p - 1) * (q - 1) - s
        P = first_power
        while K * P <= 2 * s * q:
            denominator = K * P - s * q
            if denominator > 0:
                Q, r = divmod(s * p * P + c, denominator)
                if r == 0 and Q >= q * q and is_positive_power(Q, q):
                    verify(m, s, p, P, q, Q, e, stats)
            P *= p
        # For all larger P the bilinear equation bounds Q independently of P.
        Q = q * q
        while K * Q <= 2 * (s * p + max(c, 0)):
            denominator = K * Q - s * p
            if denominator > 0:
                candidate, r = divmod(s * q * Q + c, denominator)
                if r == 0 and candidate >= P and is_positive_power(candidate, p):
                    verify(m, s, p, candidate, q, Q, e, stats)
            Q *= q


def scan(m, s, targets, stats):
    D = 2 * m - s
    assert D > 0 and targets and all(0 < e < s for e in targets)
    bound = (2 * m + isqrt(2 * m * s)) // D
    for p in range(3, bound + 1, 2):
        if m % p == 0 or not prime(p):
            continue
        H = D * p - 2 * m
        assert H != 0  # Otherwise p divides 2m.
        P = p
        while True:
            base_sum = s * ((P * p - 1) // (p - 1))
            deficiency = 2 * m * P - base_sum
            if deficiency <= 0:
                break
            if H > 0:
                limit = (s * p + H - 1) // H
                if limit <= p:
                    break
                if base_sum - max(targets) > (limit - 1) * deficiency:
                    stabilized_tail(m, s, p, P, limit, targets, stats)
                    break

            for e in targets:
                q, r = divmod(base_sum - e, deficiency)
                if r == 0 and q > p and q % 2 and m % q and prime(q):
                    verify(m, s, p, P, q, q, e, stats)
            q = base_sum // deficiency + 1
            denominator = 2 * m * P - deficiency * q
            if denominator > 0 and q > p and q % 2 and m % q and prime(q):
                for e in targets:
                    Q, r = divmod(base_sum + e * (q - 1), denominator)
                    if r == 0 and Q >= q * q and is_positive_power(Q, q):
                        verify(m, s, p, P, q, Q, e, stats)
            P *= p


def odd_bases(limit, square):
    least = [0] * (limit + 1)
    for p in range(3, limit + 1, 2):
        if least[p] == 0:
            for multiple in range(p, limit + 1, 2 * p):
                if least[multiple] == 0:
                    least[multiple] = p
    for y in range(3, limit + 1, 2):
        m = y * y if square else y
        v, s = y, 1
        factors = []
        while v > 1:
            p = least[v]
            exponent = 0
            while v % p == 0:
                v //= p
                exponent += 1
            if square:
                exponent *= 2
            power = p ** exponent
            factors.append((p, power))
            s *= (power * p - 1) // (p - 1)
        yield m, s, factors


def run(limit, square):
    stats = Counter()
    for m, s, _ in odd_bases(limit, square):
        if s >= 2 * m:
            continue
        reachable = 1
        for d in range(1, 33):
            if m % d == 0:
                reachable |= reachable << d
        g = gcd(s, 2 * m)
        targets = [e for e in range(1, min(33, s)) if e % g == 0 and not (reachable >> e) & 1]
        if targets:
            stats['eligible bases'] += 1
            scan(m, s, targets, stats)
    print(limit, square, stats, flush=True)


if __name__ == '__main__':
    run(int(sys.argv[1]), bool(int(sys.argv[2])))
