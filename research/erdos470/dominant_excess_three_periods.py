"""Exclude all exponents in the dominant-prime-power family at excess three."""

from argparse import ArgumentParser
from functools import lru_cache
from math import gcd, isqrt, lcm

PERIOD = lcm(*range(1, 17))
ALL_EXPONENTS = (1 << PERIOD) - 1
PERIOD_PRIMES = (2, 3, 5, 7, 11, 13)


def prime_sieve(limit):
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p :: p] = b"\x00" * ((limit - p * p) // p + 1)
    return flags


@lru_cache(maxsize=None)
def repeated_mask(period):
    assert PERIOD % period == 0
    return ALL_EXPONENTS // ((1 << period) - 1)


@lru_cache(maxsize=None)
def squares(r):
    return frozenset(a * a % r for a in range(r // 2 + 1))


@lru_cache(maxsize=32000)
def restriction(z, r):
    square_residues = squares(r)
    inv2 = (r + 1) // 2
    if z == 0:
        return None if inv2 in square_residues else (1, 0)
    if z == r - 1:
        return None if 2 % r in square_residues else (1, 0)
    if z == 1:
        if PERIOD % r:
            return None
        period = r
        values = ((a - 1) % r for a in range(period))
    else:
        step = z * z % r
        period = gcd(PERIOD, r - 1)
        if pow(step, period, r) != 1:
            return None
        for divisor in PERIOD_PRIMES:
            while period % divisor == 0 and pow(step, period // divisor, r) == 1:
                period //= divisor
        if period > 1000:
            return None
        inverse = pow(2 * (z - 1), -1, r)
        shift = 3 * z * inv2 % r
        power = z
        values = []
        for _ in range(period):
            values.append(((power - 1) * inverse - shift) % r)
            power = power * step % r
    mask = sum(1 << i for i, value in enumerate(values) if value in square_residues)
    return None if mask == (1 << period) - 1 else (period, mask)


def search(p_max, r_max):
    primes = prime_sieve(max(p_max, r_max, 3))
    cutoffs = (3, 101, 401, 2001, max(2001, r_max + 1))
    stages = [
        [r for r in range(start, min(stop, r_max + 1), 2) if primes[r]]
        for start, stop in zip(cutoffs, cutoffs[1:])
    ]
    closed = [0] * len(stages)
    open_primes = []
    for p in range(25, p_max + 1, 24):
        if not primes[p]:
            continue
        a = 2 if p % 48 == 1 else 14
        active = None
        for i, stage in enumerate(stages):
            restrictions = set()
            for r in stage:
                rule = restriction(p % r, r)
                if rule is not None:
                    period, mask = rule
                    common = gcd(period, 24)
                    class_mask = ((1 << period) - 1) // ((1 << common) - 1)
                    if mask & (class_mask << (a % common)) == 0:
                        active = 0
                        closed[i] += 1
                        break
                    restrictions.add(rule)
            if active == 0:
                break
            if active is None:
                active = (1 << a) * repeated_mask(24)
            for period, mask in sorted(
                restrictions, key=lambda rule: bin(rule[1]).count("1") / rule[0]
            ):
                active &= mask * repeated_mask(period)
                if not active:
                    closed[i] += 1
                    break
            if not active:
                break
        if active:
            open_primes.append(p)
            if len(open_primes) <= 20:
                print("OPEN", p, bin(active).count("1"), flush=True)
    print("complete", p_max, r_max, closed, "open", len(open_primes), open_primes[:100])


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("p_max", type=int)
    parser.add_argument("r_max", type=int)
    args = parser.parse_args()
    search(args.p_max, args.r_max)
