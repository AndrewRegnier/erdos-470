"""Replay the two-support-prime length bound at excess three."""

from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, lcm, prod

from cost_stratified import (
    check_forced_prime,
    factor_primes,
    local_log,
    multiplicative_order,
    survives_targeted,
)


def primes_through(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p :: p] = b"\x00" * ((limit - p * p) // p + 1)
    return [p for p in range(3, limit + 1, 2) if sieve[p]]


def certify_same_support(bases):
    pairs = opposite_logs = first_screen = 0
    for p, z in combinations(bases, 2):
        pairs += 1
        first, second = local_log(p, z), local_log(z, p)
        if not (check_forced_prime(p, z, first) and check_forced_prime(z, p, second)):
            continue
        opposite_logs += 1
        case = (p, z, first, second)
        if not survives_targeted(case, 120):
            continue
        first_screen += 1
        assert not survives_targeted(case, 2000), (p, z)
    assert (pairs, opposite_logs, first_screen) == (222_111, 220_131, 60)
    print(f"Same support: {pairs} pairs, {opposite_logs} after local logs, "
          f"{first_screen} after multiplier 120, none after multiplier 2000.")


def support_powers(base, opposite):
    """Possible powers modulo 48 whose simultaneous residue is 3 at opposite."""
    unit_difference = base % opposite != 1
    if unit_difference:
        cycle = multiplicative_order(base, opposite, opposite - 1)
        inverse = pow(base - 1, -1, opposite)
    else:
        cycle = opposite
    period = lcm(48, cycle)
    lengths = set(factor_primes(period)) - {2}
    lengths.update(i for i in range(1, period, 2) if gcd(i, period) == 1)
    powers = set()
    for length in lengths:
        repunit = (pow(base, length, 48 * (base - 1)) - 1) // (base - 1)
        if repunit % 24 not in (1, 5, 7, 11):
            continue
        if unit_difference:
            residue = (pow(base, length, opposite) - 1) * inverse % opposite
        else:
            residue = length % opposite
        if residue == 0:
            continue
        order = multiplicative_order(residue, opposite, opposite - 1)
        fourth_order = order // gcd(order, 4)
        for exponent in range(4):
            target = 3 * pow(residue, -exponent, opposite) % opposite
            if pow(target, fourth_order, opposite) == 1:
                powers.add(pow(repunit, exponent, 48))
    return powers


def certify_distinct_support(bases):
    ruled_out = []
    for p, z in combinations(bases, 2):
        if 144 * p * z <= 185 * (p - 1) * (z - 1):
            continue
        left, right = support_powers(p, z), support_powers(z, p)
        assert all(a * b % 48 != 5 for a in left for b in right), (p, z)
        ruled_out.append((p, z))
    assert ruled_out == [(5, z) for z in (7, 11, 13, 17, 19, 23, 29, 31)]
    print("Distinct support: excluded all eight pairs with index above 185/144.")


def verify():
    odd_primes = primes_through(560_000)
    small = [p for p in odd_primes if 5 <= p <= 5000]
    certify_same_support(small)
    certify_distinct_support(small)

    assert next(p for p in odd_primes if p > 1000) == 1009
    assert 4 * 1008 < 3 * 2 * prod(odd_primes[:4])
    assert 8 * 10**6 < 7 * 2 * prod(odd_primes[:8])
    assert (Fraction(6, 1008) + Fraction(1, 2019)
            + Fraction(1, 1009 * 1008)) < Fraction(13, 2000)
    assert (Fraction(3, 1008) + Fraction(7, 10**6) + Fraction(1, 2019)
            + Fraction(1, 1009 * 10**6)) < Fraction(7, 2000)
    assert 3**13 > 10**6
    assert 2000 * 185 * 5001**22 < 2 * 1987 * 144 * 5000**22

    first_tail = [p for p in odd_primes if p > 5000][:45_280]
    assert first_tail[-1] == 558_413
    numerator = 2000 * 185 * prod(first_tail[:-1])
    denominator = 1993 * 144 * prod(p - 1 for p in first_tail[:-1])
    assert numerator <= 2 * denominator
    assert numerator * first_tail[-1] > 2 * denominator * (first_tail[-1] - 1)
    assert odd_primes[45_281] == 549_509
    assert 4 * prod(odd_primes[:45_282]) > 10**238_270
    print("At least 45,282 distinct support-prime and length pairs; r > 10^119135.")


if __name__ == "__main__":
    verify()
