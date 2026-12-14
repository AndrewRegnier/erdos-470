"""Check the squarefree eight-prime case above Fang's 10**21 bound."""
from functools import lru_cache
from math import gcd, isqrt

FANG_BOUND = 10**21


@lru_cache(None)
def odd_prime(n):
    # All callers pass odd integers >= 3.
    return all(n % divisor for divisor in range(3, isqrt(n) + 1, 2))


def interval_certificate(primes):
    """Return L,B for the proper-divisor interval and insertion bounds."""
    divisors = [1]
    for p in primes:
        divisors += [p * d for d in divisors]
    proper = sorted(divisors)[:-1]
    total = bound = 0
    for d in proper:
        bound = max(bound, d - total)
        total += d

    bits = 1
    subtotal = 0
    for i, d in enumerate(proper):
        if subtotal + d > 100000:
            break
        bits |= bits << d
        subtotal += d
        for lower in (3, 6, 12, 24, 48, 100):
            length = subtotal - 2 * lower + 1
            if length <= 0:
                continue
            mask = (1 << length) - 1
            if ((bits >> lower) & mask) != mask:
                continue
            if any(((bits >> v) & 1) == 0 for v in range(6, lower, 6)):
                continue
            covered_total = subtotal
            for y in proper[i + 1:]:
                if y > covered_total - 2 * lower + 1:
                    break
                covered_total += y
            if covered_total == total:
                return lower, bound
    return None


def relevant_ranges(m, sigma, last):
    deficiency = 2 * m - sigma
    a = max(last + 2, sigma // deficiency + 1)
    b = 2 * sigma // deficiency + 2

    def upper(p):
        return m * p * sigma * (p + 1) // (deficiency * p - sigma)

    pending = [(a, b)]
    while pending:
        a, b = pending.pop()
        if a > b or max(upper(a), upper(b)) <= FANG_BOUND:
            continue
        if min(upper(a), upper(b)) <= FANG_BOUND and a < b:
            mid = (a + b) // 2
            pending.extend([(a, mid), (mid + 1, b)])
        else:
            yield a, b


def check_tail(m, sigma, primes):
    ranges = list(relevant_ranges(m, sigma, primes[-1] if primes else 1))
    if not ranges:
        return 0
    certificate = interval_certificate(primes)
    assert certificate is not None, primes
    lower, bound = certificate
    proper_sum = sigma - m
    deficiency = m - proper_sum
    assert gcd(2 * m, sigma) % 6 == 0
    for a, b in ranges:
        width = proper_sum - 2 * lower + 1
        ordinary = (bound * b <= width and m <= (1 + a) * proper_sum - 2 * lower + 1)
        # Insert p, then m, then p times all remaining proper divisors.
        improved = (b <= width and m <= width + a and
                    bound * b <= width + m)
        assert ordinary or improved, (primes, a, b)
        min_new_deficiency = deficiency * a - sigma
        min_new_sum = proper_sum * a + sigma
        # The upper bound for q decreases with p. The interval grows with p.
        assert bound * sigma * (a + 1) <= min_new_deficiency * (min_new_sum - 2 * lower + 1)
        assert min_new_sum >= lower
    return 1


def check_prefix(m, sigma, primes, remaining):
    if remaining == 2:
        return 1, check_tail(m, sigma, primes)
    leaves = certified = 0
    p = primes[-1] + 2 if primes else 3
    while sigma * (p + 1)**remaining > 2 * m * p**remaining:
        if (2 * m - sigma) * p > sigma and odd_prime(p):
            n, k = check_prefix(m * p, sigma * (p + 1), primes + (p,), remaining - 1)
            leaves += n
            certified += k
        p += 2
    return leaves, certified


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for k in range(2, 9):
        leaves, certified = check_prefix(1, 1, (), k)
        print(f"{k} prime factors: {leaves} prefixes, {certified} required interval certificates")
