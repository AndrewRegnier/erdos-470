"""Bound the index outside the first even-exponent base of each prime length."""

from fractions import Fraction
from math import prod

from power_cost_pairs import background_bound, saturated_pairs
from prime_power_smooth_excess_two import mersennes, prime


def verify():
    # All Mersenne exponents above the listed ones are at least 17.
    assert mersennes(16) == [(2, 3), (3, 7), (5, 31), (7, 127), (13, 8191)]
    mersenne = Fraction(65536, 65535) * prod(
        Fraction(p + 1, p) for _, p in mersennes(16)
    )
    cubic = Fraction(3 * 4**11, 3 * 4**11 - 1)
    # For at least six used lengths, t/(q-1) is largest at the
    # six smallest odd primes in the primorial lower bound.
    first_six = [3, 5, 7, 11, 13, 17]
    denominator = 2 * prod(first_six)
    budget = mersenne * cubic * Fraction(denominator, denominator - 1)
    budget *= Fraction(denominator, denominator - 6)
    assert budget < background_bound()
    # q > 10000; allow up to five first bases, but require two to reach 2.
    small = mersenne * cubic * Fraction(9999, 9998) * Fraction(9999, 9994)
    assert small * Fraction(5, 4) < 2
    pairs = set(saturated_pairs(5, small))
    assert len(pairs) == 100 and max(r for _, r in pairs) < 600
    assert pairs <= set(saturated_pairs(6))
    print("At most five lengths: 100 pairs, all in the six-slot certificate.")
    print("At least six lengths: adjusted index baseline below the usual baseline.")
    odd_primes = [p for p in range(3, 1100) if prime(p)]
    assert odd_primes[175] == 1051 and 2 * prod(odd_primes[:176]) > 10**442
    print("At 176 distinct lengths, q exceeds 10^442.")


if __name__ == "__main__":
    verify()
