"""Exact finite certificates for the interval invariant of the 105 anchor."""

from math import gcd, isqrt


ANCHOR = 105
SEEDS = (11, 13, 17, 19, 23, 29)
LOW_HOLES = {2, 14, 17}


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def proper_divisors(n):
    divisors = {v for d in range(1, isqrt(n) + 1) if n % d == 0 for v in (d, n // d)}
    divisors.remove(n)
    return sorted(divisors)


def check_invariant(n):
    proper = proper_divisors(n)
    total = sum(proper)
    assert total >= 87 and total % 3 == 0
    exceptions = LOW_HOLES | {total - h for h in LOW_HOLES}
    allowed_missing = sum(1 << h for h in exceptions)
    reached = 1
    for d in proper:
        reached |= reached << d
    missing = ((1 << (total + 1)) - 1) ^ reached
    assert missing & ~allowed_missing == 0
    holes = tuple(h for h in sorted(exceptions) if missing >> h & 1)
    return total, holes


def verify_seeds():
    assert SEEDS == tuple(p for p in range(3, 31, 2) if prime(p) and gcd(p, ANCHOR) == 1)
    total0, holes0 = check_invariant(ANCHOR)
    assert total0 == 87 and holes0 == (2, 14, 17, 70, 73, 85)
    print(ANCHOR, total0, holes0)
    for p in SEEDS:
        m = ANCHOR * p
        total, holes = check_invariant(m)
        assert total == 87 * p + 192
        assert 2 * p * p <= total - 35
        assert m <= total - 35 + p * p * total0
        print(m, total, holes)


def cross_check_examples():
    for p in SEEDS:
        for exponent in (2, 3):
            check_invariant(ANCHOR * p**exponent)

    # Exercise both orders of shifted intervals when 2*p exceeds the width.
    m = 1155
    total = sum(proper_divisors(m))
    width = total - 35
    for p, q in ((397, 401), (563, 569), (601, 607)):
        assert prime(p) and prime(q) and gcd(m, p * q) == 1 and p < q
        assert total + 3 < 3 * p < 2 * m
        assert p <= width and m - p <= width
        assert (m + total) * (p + 1) < 2 * m * p
        check_invariant(m * p)
        n = m * p * q
        excess = (m + total) * (p + 1) * (q + 1) - 2 * n
        assert excess > 0
        reached = 1
        mask = (1 << (excess + 1)) - 1
        for divisor in proper_divisors(n):
            if divisor > excess:
                break
            reached |= (reached << divisor) & mask
        assert reached >> excess & 1
    print("12 higher seed powers and 3 abundant two-prime extensions cross-checked")


if __name__ == "__main__":
    verify_seeds()
    cross_check_examples()
