"""Exclude squarefree odd weird n with at most one odd reduced-numerator factor."""
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt

from omega_eight import certificate, covers_low, direct, divisors


@lru_cache(maxsize=32000)
def prime(n):
    return n >= 2 and (n == 2 or n % 2 and
                       all(n % d for d in range(3, isqrt(n) + 1, 2)))


def odd_part(n):
    return n // (n & -n)


def no_new_odd_factor(roots, previous, limit):
    products = [1]
    for root in roots:
        products += [root * d for d in products]
    for d in products:
        even = 2 * d
        while even - 1 <= limit:
            p = even - 1
            if p > previous and prime(p):
                yield p
            even *= 2


def search(numerator_bits=None):
    stats = Counter()

    def visit(fs, m, s):
        stats["prefixes"] += 1
        D = 2 * m - s
        if D <= 0:
            if numerator_bits is not None:
                direct(m, s, fs)
            stats["nondeficient"] += 1
            return

        g = gcd(m, s)
        k = m // g
        h = odd_part(s // g)
        roots = [p for p in fs if k % p == 0]
        previous = fs[-1] if fs else 2
        remaining = int(h == 1)
        cap = m * (12 * len(roots) + 16 + 12 * remaining) // (3 * D) - 1
        stats["largest cap"] = max(stats["largest cap"], cap)
        if previous >= cap:
            return

        if numerator_bits is not None and len(fs) >= 4 and g >= 7:
            cert = certificate(divisors(fs)[:-1], 10000)
            if cert:
                low, gap, _ = cert
                S = s - m
                width = S - 2 * low + 1
                factor = 2 * g.bit_length() + 2 * numerator_bits + 13
                if (width * g >= gap * factor * m and m <= width + 3 * S
                        and covers_low(m, s, cert)):
                    stats["permanent"] += 1
                    return

        if numerator_bits is None or h != 1:
            candidates = no_new_odd_factor(roots, previous, cap)
        else:
            candidates = (
                p for p in range(max(3, previous + 1) | 1, cap + 1, 2)
                if prime(p) and admissible(p, k)
            )

        for p in candidates:
            visit(fs + (p,), m * p, s * (p + 1))

    visit((), 1, 1)
    return stats


def admissible(p, k):
    odd = odd_part(p + 1)
    new = odd // gcd(odd, k)
    return new == 1 or prime(new)


if __name__ == "__main__":
    initial = search()
    print("Before the first odd factor", dict(initial))
    bound = (initial["largest cap"] + 1).bit_length()
    print("All prefixes", dict(search(bound)))
