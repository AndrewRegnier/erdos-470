#!/usr/bin/env python3
"""Audit the bounded-cost sector with smaller divisor-sum prime five."""

from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, prod


SMALL_LIMIT = 10**6
CLASSES = {1, 7, 11, 17, 43, 49, 53, 59}


def primes_below(limit):
    flags = bytearray(b"\1") * limit
    flags[:2] = b"\0\0"
    for p in range(2, isqrt(limit - 1) + 1):
        if flags[p]:
            flags[p*p::p] = b"\0" * ((limit - 1 - p*p) // p + 1)
    return [p for p, flag in enumerate(flags) if flag]


def small_rows(primes):
    rows = {a: [] for a in range(1, 638, 2)}
    for p in primes:
        if p % 60 not in CLASSES:
            continue
        residue = 5
        for a, bases in rows.items():
            if residue == 3:
                bases.append(p)
            residue = residue * 25 % p
    return rows


def geometric_period(base, modulus):
    values = []
    power, total = 1, 0
    while True:
        values.append(total)
        total = (total + power) % modulus
        power = (power * base) % modulus
        if (power, total) == (1, 0):
            return values


def residue_condition(base, modulus, target):
    values = geometric_period(base, modulus)
    return len(values), [i for i, value in enumerate(values) if value == target]


def opposite_length(base, other, length):
    target = (base**length - 1) // (base - 1) * (other - 1) + 1
    while target % other == 0:
        target //= other
    # Allow any opposite length when the required exact power exists.
    return target == 1


def possible_values(base, other, conditions, modulus, primes):
    values = geometric_period(base, modulus)
    period = len(values)
    allowed = set()
    for index, value in enumerate(values):
        if gcd(index, period) != 1:
            continue
        if all(any((index - residue) % gcd(period, step) == 0
                   for residue in residues if gcd(residue, step) == 1)
               for step, residues in conditions):
            allowed.add(value)
    # Exceptional prime lengths can fail the unit filters. If such a
    # length could give equality, decline to use this modulus.
    steps = [period] + [step for step, _ in conditions]
    for ell in primes:
        if ell > max(steps):
            break
        if ell > 2 and any(step % ell == 0 for step in steps):
            if opposite_length(base, other, ell):
                return None
    return allowed


def pair_obstruction(p, q, primes, moduli):
    first = [residue_condition(p, 120, 1), residue_condition(p, q*q, 1+q)]
    second = [residue_condition(q, 120, 1), residue_condition(q, p*p, 1+p)]
    for modulus in moduli:
        if modulus <= q:
            continue
        left = possible_values(p, q, first, modulus, primes)
        right = possible_values(q, p, second, modulus, primes)
        if left is not None and right is not None and left.isdisjoint(right):
            return modulus
    return None


def index(bases):
    return prod(Fraction(p, p-1) for p in bases)


def small_index_bound(rows, blocked):
    highest = (Fraction(0), 0, ())
    for a, bases in rows.items():
        low = [p for p in bases if p < 100]
        high = [p for p in bases if p >= 100]
        for size in range(len(low)+1):
            for choice in combinations(low, size):
                if not any(pair in blocked for pair in combinations(choice, 2)):
                    support = choice + tuple(high)
                    highest = max(highest, (index(support), a, support))
    return highest


def middle_and_tail(endpoint_power, cost_limit, threshold, root_bound):
    endpoint = 10**endpoint_power
    log_lower = 2 * endpoint_power
    mertens_error = (Fraction(17, 1000 * 12)
                     + Fraction(34, 1000) * (Fraction(1, 12) + Fraction(1, 144))
                     + Fraction(1, 100 * log_lower**2)
                     + Fraction(1, 100) * (Fraction(1, 18) + Fraction(1, 2 * 18**2))
                     + Fraction(1, SMALL_LIMIT))
    assert root_bound**2 > Fraction(endpoint_power, 6)
    assert mertens_error < Fraction(508, 100000)
    middle_factor = root_bound / (1 - mertens_error)

    # Costs up to the threshold use the integer product. Higher costs
    # use the global multiplicity budget.
    assert threshold % 2 == 0
    costly_tail = (Fraction(2 * 637 * (threshold // 2)**2, endpoint * log_lower)
                   + Fraction(cost_limit, threshold * endpoint))
    cost_one_tail = Fraction(2 * 637, 12 * SMALL_LIMIT)
    mixed = Fraction(1, 100000)
    return middle_factor, costly_tail + cost_one_tail + mixed


def main():
    primes = primes_below(SMALL_LIMIT)
    rows = small_rows(primes)
    raw = small_index_bound(rows, set())
    print("Raw maximum:", raw, float(raw[0]), flush=True)
    pairs = sorted({pair for bases in rows.values()
                    for pair in combinations((p for p in bases if p < 100), 2)})
    blocked = {}
    for p, q in pairs:
        # Try small moduli and those with periods divisible by a base prime.
        moduli = [s for s in primes if q < s < 500 and s % p != 0]
        moduli += [s for s in primes if 500 <= s < 120*q+1
                   and ((s-1) % p == 0 or (s-1) % q == 0)]
        prime = pair_obstruction(p, q, primes, moduli)
        if prime is not None:
            blocked[p, q] = prime
    print("Pair certificates:", blocked, flush=True)
    filtered = small_index_bound(rows, blocked)
    print("Filtered maximum:", filtered, float(filtered[0]), flush=True)
    first_pair = small_index_bound(rows, {(7, 11)})
    print("Maximum after (7,11) alone:", first_pair, float(first_pair[0]), flush=True)
    assert blocked[(7, 11)] == 23
    assert filtered == (Fraction(1198988647, 1014983424), 587, (7, 113, 283, 37493))
    assert first_pair[0] == Fraction(224383, 177408)

    for index_cap, endpoint_power, cost_limit, threshold, root_bound in (
        (filtered[0], 16, 10**20, 2_000_000, Fraction(1633, 1000)),
        (first_pair[0], 14, 4 * 10**16, 200_000, Fraction(1528, 1000)),
    ):
        middle, remainder = middle_and_tail(endpoint_power, cost_limit, threshold, root_bound)
        top = index_cap * middle / (1 - remainder)
        assert top < 2
        print(f"B < {cost_limit}: certified index < {float(top):.10f}")


if __name__ == "__main__":
    main()
