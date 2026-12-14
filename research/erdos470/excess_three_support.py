"""Exclude square solutions of sigma(n) = 2*n + 3 with 3 not dividing n."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import count
from math import isqrt, prod

from flint import fmpz

counts = Counter()
PRIMES = [p for p in range(5, 10000, 2) if fmpz(p).is_prime()]
EXCESS = 3
PRIME_INTERVAL_LIMIT = 5000000
SPLIT_RESIDUES = (1, 5, 7, 11)


@lru_cache(300000)
def prime(p):
    return p >= 5 and bool(fmpz(p).is_prime())


def primes(lo, hi):
    if hi - lo >= PRIME_INTERVAL_LIMIT:
        raise RuntimeError('large prime interval', lo, hi)
    return (p for p in range(lo | 1, hi + 1, 2) if prime(p))


@lru_cache(100000)
def acceptable_sum(t):
    if t % 24 not in SPLIT_RESIDUES:
        return False
    factors = fmpz(t).factor()
    assert prod(r ** a for r, a in factors) == t
    assert all(r.is_prime() for r, _ in factors)
    return all(pow(-6, (int(r) - 1) // 2, int(r)) == 1 for r, _ in factors)


@lru_cache(300000)
def minimum_power(p, previous_power):
    q = p * p
    for a in count(1):
        if q > previous_power and (1 + a * (1 + p)) % 24 in SPLIT_RESIDUES:
            return q, (p * q - 1) // (p - 1)
        q *= p * p


def minimum_core(s, m, rest, previous_power):
    for p in rest:
        q, t = minimum_power(p, previous_power)
        s *= t
        m *= q
    return s, m


def power_options(p, support, min_power, bound):
    power = p * p
    for a in count(2, 2):
        if power > bound:
            return
        if power > min_power:
            sp = (p * power - 1) // (p - 1)
            if all(sp % r for r in support) and acceptable_sum(sp):
                yield power, sp, a
        power *= p * p


def single(size, s, m, fs, support, rest, lo, hi, previous_power, S, M):
    # The completed powers have index s/m. Saturating the known but
    # unassigned primes gives S/M. One unknown prime remains in [lo, hi].
    counts['interval nodes'] += 1
    assert S < 2 * M
    D = 2 * M - S
    hi = min(hi, (2 * M - 1) // D)
    if rest:
        min_s, min_m = minimum_core(s, m, rest, previous_power)
        assert min_s < 2 * min_m
        min_d = 2 * min_m - min_s
        lo = max(lo, (min_s - EXCESS + min_d - 1) // min_d)
    if lo > hi:
        return
    if not rest:
        assert S == s and M == m and s > EXCESS
        d = 2 * m - s
        p = s // d + 1
        if not (lo <= p <= hi) or p in support or not prime(p) or s % p != EXCESS % p:
            return
        power, rem = divmod(s + EXCESS * (p - 1), 2 * m - d * p)
        if rem or power <= previous_power:
            return
        a = 0
        while power % p == 0:
            power //= p
            a += 1
        if power == 1 and a > 0 and a % 2 == 0:
            n = m * p ** a
            assert s * ((p ** (a + 1) - 1) // (p - 1)) == 2 * n + EXCESS
            print('WITNESS', n, (*fs, (p, a)), flush=True)
            raise SystemExit
        return
    minimum = min(*rest, lo)
    remaining = len(rest) + 1
    lower_s, lower_m = S * hi, M * (hi - 1)
    if lower_s <= 2 * lower_m:
        raise AssertionError((lo, hi, S, M))
    cap = (lower_s * remaining * m + EXCESS * lower_m * minimum) // (
        (lower_s - 2 * lower_m) * minimum * m)
    if cap <= previous_power:
        return

    # If the unknown prime p supplies the smallest prime power, the
    # error bound with Q >= p² gives p(2M-Dp) <= S*k/minimum + E*M/m.
    # On either side of M/D this forces p into an endpoint interval.
    error = S * remaining * m + EXCESS * M * minimum
    if cap >= lo * lo:
        max_small = error // (M * m * minimum)
        min_large = (2 * M * M * m * minimum - error * D + D * M * m * minimum - 1) // (
            D * M * m * minimum)
        for start, stop in ((lo, min(hi, max_small)), (max(lo, max_small + 1, min_large), hi)):
            for p in primes(start, min(stop, isqrt(cap))):
                if p in support or not s % p:
                    continue
                local_s, local_m = S * p, M * (p - 1)
                local_cap = (local_s * remaining * m + EXCESS * local_m * minimum) // (
                    (local_s - 2 * local_m) * minimum * m)
                lower = max(previous_power, local_s // (p * (local_s - 2 * local_m)))
                for q, t, a in power_options(p, support, lower, local_cap):
                    visit(size, s * t, m * q, (*fs, (p, a)), (*support, p), rest, 0,
                          lo, q, S * t, M * q)

    # The least remaining power belongs to a known prime. The same
    # error inequality also gives a lower bound on the unknown prime.
    upper_s, upper_m = S * lo, M * (lo - 1)
    for p in rest:
        lower = max(previous_power, upper_s // (p * (upper_s - 2 * upper_m)))
        for q, t, a in power_options(p, support, lower, cap):
            numerator = (2 * M * q * m + EXCESS * M) * minimum
            denominator = q * D * m * minimum + error
            new_lo = max(lo, (numerator + denominator - 1) // denominator)
            single(size, s * t, m * q, (*fs, (p, a)), support,
                   tuple(i for i in rest if i != p), new_lo, hi, q,
                   S // p * t, M // (p - 1) * q)


def visit(size, s, m, fs, support, rest, unknown, lo, previous_power, S, M):
    # Assign complete prime powers in increasing order. Choose an extra
    # prime without assigning its power when its size must be bounded first.
    counts['nodes'] += 1
    if counts['nodes'] % 100000 == 0:
        print(size, counts, fs, support, rest, unknown, lo, previous_power, flush=True)
    if not rest and not unknown:
        if s == 2 * m + EXCESS:
            print('WITNESS', m, fs, flush=True)
            raise SystemExit
        return
    assert S != 2 * M
    if S < 2 * M:
        if not unknown:
            return
        # For q the least unknown prime, 1-I(unknown)^(-1) <= unknown/q.
        hi = 2 * unknown * M // (2 * M - S)
        counts['max endpoint'] = max(counts['max endpoint'], hi)
        if unknown == 1:
            single(size, s, m, fs, support, rest, lo, hi, previous_power, S, M)
            return
        for p in primes(lo, hi):
            if p not in support and s % p:
                visit(size, s, m, fs, (*support, p), (*rest, p), unknown - 1,
                      p + 2, previous_power, S * p, M * (p - 1))
        return
    if not rest:
        # The assigned core is already abundant. Appending a fresh prime
        # power would give excess at least sigma(core), which is above 3.
        assert s > EXCESS
        return
    min_s, min_m = minimum_core(s, m, rest, previous_power)
    if min_s > 2 * min_m + EXCESS or (unknown and min_s >= 2 * min_m):
        counts['minimum-core prunes'] += 1
        return
    smallest = min(*rest, lo) if unknown else min(rest)
    count = len(rest) + unknown
    cap = (S * count * m + EXCESS * M * smallest) // ((S - 2 * M) * smallest * m)
    if cap <= previous_power:
        return
    if unknown:
        hi = isqrt(cap)
        counts['max smallest power prime'] = max(counts['max smallest power prime'], hi)
        for p in primes(lo, hi):
            if p not in support and s % p:
                for q, t, a in power_options(p, support, previous_power, cap):
                    visit(size, s * t, m * q, (*fs, (p, a)), (*support, p), rest,
                          unknown - 1, lo, q, S * t, M * q)
    for p in rest:
        lower = previous_power if unknown else max(previous_power, S // (p * (S - 2 * M)))
        for q, t, a in power_options(p, support, lower, cap):
            visit(size, s * t, m * q, (*fs, (p, a)), support,
                  tuple(i for i in rest if i != p), unknown, lo, q,
                  S // p * t, M // (p - 1) * q)


def initial(ix, prefix, upper, remaining, known):
    if len(prefix) == known:
        yield prefix
        return
    for j in range(ix, len(PRIMES) - remaining + 1):
        if upper * prod(Fraction(p, p - 1) for p in PRIMES[j:j + remaining]) <= 2:
            return
        p = PRIMES[j]
        yield from initial(j + 1, (*prefix, p), upper * Fraction(p, p - 1), remaining - 1, known)
    raise RuntimeError('Prime table insufficient', prefix)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--min-support', type=int, default=1)
    parser.add_argument('--max-support', type=int, default=9)
    parser.add_argument('--prime-interval-limit', type=int, default=PRIME_INTERVAL_LIMIT)
    parser.add_argument('--offset', type=int, default=0)
    parser.add_argument('--stop', type=int, help='exclusive initial support index')
    args = parser.parse_args()
    if not 1 <= args.min_support <= args.max_support or args.offset < 0:
        parser.error('invalid support or offset')
    PRIME_INTERVAL_LIMIT = args.prime_interval_limit
    sliced = args.offset != 0 or args.stop is not None
    for size in range(args.min_support, args.max_support + 1):
        counts.clear()
        for index, support in enumerate(initial(0, (), Fraction(1), size, min(7, size))):
            if index < args.offset:
                continue
            if args.stop is not None and index >= args.stop:
                break
            counts['initial supports'] += 1
            visit(size, 1, 1, (), support, support, size - len(support), support[-1] + 2, 1,
                  prod(support), prod(p - 1 for p in support))
            if sliced:
                print('support complete', size, index, support, counts, flush=True)
        print('slice complete' if sliced else 'complete', size, counts, flush=True)
