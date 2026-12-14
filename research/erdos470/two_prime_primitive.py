"""Enumerate primitive abundant completions by two fresh odd prime powers.

Usage: python two_prime_primitive.py INCLUSIVE_ROOT_BOUND SQUARE_FLAG
"""
from bisect import bisect_right
from collections import Counter
from functools import cache
from math import isqrt
import sys

from omega_eight import certificate
from two_prime_powers import odd_bases, prime

FANG_BOUND = 10 ** 21


def geometric_sum(p, power):
    return (p * power - 1) // (p - 1)


def bounded_divisors(factors, cap):
    result = [1]
    for p, power in factors:
        previous = result[:]
        term = p
        while term <= min(power, cap):
            result.extend(d * term for d in previous if d <= cap // term)
            term *= p
    return sorted(result)


def represented(weights, target):
    prefix = [0]
    for d in weights:
        prefix.append(prefix[-1] + d)
    width = min(8192, target)
    mask = (1 << (width + 1)) - 1
    bits = 1
    for d in weights:
        if d > width:
            break
        bits = (bits | (bits << d)) & mask

    @cache
    def find(i, x):
        if x > prefix[i]:
            return False
        x = min(x, prefix[i] - x)
        j = bisect_right(weights, x, 0, i)
        if x <= width and j == bisect_right(weights, x):
            return bool((bits >> x) & 1)
        if x == 0:
            return True
        if j == 0 or x > prefix[j]:
            return False
        return find(j - 1, x - weights[j - 1]) or find(j - 1, x)

    return find(len(weights), target)


def check(m, s, factors, p, P, q, Q, stats):
    n = m * P * Q
    if n <= FANG_BOUND:
        return
    full_sum = s * geometric_sum(p, P) * geometric_sum(q, Q)
    excess = full_sum - 2 * n
    if excess <= 0:
        return
    all_factors = factors + [(p, P), (q, Q)]
    for v, V in all_factors:
        smaller_sum = full_sum // geometric_sum(v, V) * geometric_sum(v, V // v)
        if smaller_sum >= 2 * (n // v):
            return
    stats['large primitive'] += 1
    weights = bounded_divisors(all_factors, min(n - 1, excess))
    remainder = excess
    for d in reversed(weights):
        if d <= remainder:
            remainder -= d
    if remainder:
        stats['subset checks'] += 1
        if not represented(weights, excess):
            raise AssertionError(('witness', n, all_factors, excess))


def uncovered_ranges(lo, hi, base, base_sum, deficiency, factors, stats):
    if hi - lo <= 240:
        return [(lo, hi)]
    cert = certificate(bounded_divisors(factors, base - 1), 20000)
    if cert is None:
        return [(lo, hi)]
    stats['ranges with interval'] += 1
    left = cert[0]
    right = base_sum - base - left
    width = right - left + 1
    spans = [(lo, hi)]
    # The selected divisors of base have sum in [left, right]+offset.
    # In the q layer select either 0, 1, a prime divisor, or a whole
    # central interval of coefficients. For the last option consecutive
    # translates overlap or touch when q <= width.
    coefficients = [(0, 0, hi), (1, 1, hi), (left, right, min(hi, width))]
    coefficients.extend((p, p, hi) for p, _ in factors if p < base)
    for offset in (0, base):
        for low_coef, high_coef, cap in coefficients:
            if cap < lo or not spans:
                continue
            lower_denom = deficiency + high_coef
            upper_denom = deficiency + low_coef
            first = (base_sum - right - offset + lower_denom - 1) // lower_denom
            last = min(cap, (base_sum - left - offset) // upper_denom)
            if first > last:
                continue
            remaining = []
            for a, b in spans:
                if a < first:
                    remaining.append((a, min(b, first - 1)))
                if last < b:
                    remaining.append((max(a, last + 1), b))
            spans = remaining
    return spans


def stabilized(m, s, factors, p, P, q, stats):
    if q % 2 == 0 or m % q == 0 or not prime(q):
        return
    K = s * p * q - 2 * m * (p - 1) * (q - 1)
    assert K > 0
    limiting_power = q
    while K * limiting_power <= s * p:
        limiting_power *= q
    while (K * limiting_power - s * p) * (P // p) < s * q * limiting_power - s:
        coefficient = K * P - s * q
        if coefficient > 0:
            Q = q
            while coefficient * Q < s * p * P - s:
                Q *= q
            check(m, s, factors, p, P, q, Q, stats)
        P *= p


def scan(m, s, factors, stats, minimum_prime=3):
    D = 2 * m - s
    if D <= 0:
        return
    bound = (2 * m + isqrt(2 * m * s)) // D
    lower = max(minimum_prime, s // D + 1)
    for p in range(lower | 1, bound + 1, 2):
        if m % p == 0 or not prime(p):
            continue
        H = D * p - 2 * m
        assert H != 0
        P, previous_sum, previous_deficiency = p, s, D
        while True:
            base = m * P
            base_sum = s * geometric_sum(p, P)
            deficiency = 2 * base - base_sum
            if deficiency <= 0:
                break
            if H > 0:
                limit = (s * p + H - 1) // H
                if limit <= p:
                    break
                if previous_sum > (limit - 1) * previous_deficiency:
                    stabilized(m, s, factors, p, P, limit, stats)
                    break

            lo = max(p + 1, previous_sum // previous_deficiency + 1, FANG_BOUND // base + 1)
            hi = (base_sum - 1) // deficiency
            for a, b in uncovered_ranges(lo, hi, base, base_sum, deficiency, factors + [(p, P)], stats):
                for q in range(a | 1, b + 1, 2):
                    if m % q and prime(q):
                        check(m, s, factors, p, P, q, q, stats)

            q = base_sum // deficiency + 1
            coefficient = 2 * base - deficiency * q
            if coefficient > 0 and q > p and q % 2 and m % q and prime(q):
                Q = q * q
                while coefficient * Q < base_sum:
                    Q *= q
                check(m, s, factors, p, P, q, Q, stats)
            P *= p
            previous_sum, previous_deficiency = base_sum, deficiency


if __name__ == '__main__':
    stats = Counter()
    for m, s, factors in odd_bases(int(sys.argv[1]), bool(int(sys.argv[2]))):
        scan(m, s, factors, stats)
    print(stats)
