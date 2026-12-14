"""Verify the excess-two branch with 45 dividing n and at most three odd factors."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod

from omega_three_branch import exponent_boxes
from prime_power_smooth_excess_two import mersennes, odd_part, prime, sigma_power, subsets


def verify():
    assert 13 * 31 * 8 > 2 * (3**2 * 5**2 * 7 + 1)
    background = Fraction(2**13, 2**13 - 1) * prod(
        Fraction(p + 1, p) for _, p in mersennes(13) if p not in (3, 7)
    )
    saturated_core = background * Fraction(3, 2) * Fraction(5, 4)
    assert saturated_core * Fraction(41, 40) < 2

    cutoff = 19
    small_mersennes = [p for _, p in mersennes(cutoff) if p not in (3, 7)]
    tail_factor = Fraction(2**cutoff, 2**cutoff - 1)
    even_at_three = [(a, fixed) for a, fixed in exponent_boxes(3) if a % 2 == 0]
    even_at_five = [(a, fixed) for a, fixed in exponent_boxes(5) if a % 2 == 0]
    results = Counter()

    for r in range(11, 41, 2):
        if not prime(r):
            continue
        bases = (3, 5, r)
        for exponents in product(even_at_three, even_at_five, exponent_boxes(r)):
            factors = [
                (p, p**a, sigma_power(p, a), fixed)
                for p, (a, fixed) in zip(bases, exponents)
            ]
            known_odd = prod(odd_part(s) for _, _, s, fixed in factors if fixed)
            if any(known_odd % p == 0 for p in bases):
                continue
            minimum_core = prod(power for _, power, _, _ in factors)
            lower = prod(Fraction(s, power) for _, power, s, _ in factors)
            upper = tail_factor * prod(
                Fraction(s, power) if fixed else Fraction(p, p - 1)
                for p, power, s, fixed in factors
            )
            eligible = [p for p in small_mersennes if p != r and known_odd % p]
            for chosen in subsets(eligible):
                index = prod(Fraction(p + 1, p) for p in chosen)
                if upper * index <= 2:
                    results["index at most two"] += 1
                    continue
                minimum_n = minimum_core * prod(chosen)
                assert lower * index > 2 + Fraction(2, minimum_n), (r, exponents, chosen)
                results["index above target"] += 1

    print(f"Verified {sum(results.values()):,} boxes.")
    for result, count in results.items():
        print(f"{result}: {count:,}")


if __name__ == "__main__":
    verify()
