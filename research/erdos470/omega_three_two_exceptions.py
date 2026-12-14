"""Exact exclusion for 3||n, 5|n, and two exceptional prime powers."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod

from prime_power_smooth_excess_two import (
    mersennes,
    odd_part,
    prime,
    sigma_power,
    subsets,
)


def mersenne_tail(cutoff):
    return Fraction(2**cutoff, 2**cutoff - 1)


def local_index(p, exponent, fixed):
    if fixed:
        return Fraction(sigma_power(p, exponent), p**exponent)
    return Fraction(p, p - 1)


def verify():
    pool_bound = mersenne_tail(13) * prod(
        Fraction(q + 1, q) for _, q in mersennes(13)
    )
    assert pool_bound * Fraction(5, 4) * Fraction(127, 126) < 2

    bases = [p for p in range(7, 127, 2) if prime(p)]
    five_exponents = ((2, True), (4, True), (6, False))
    other_exponents = ((1, True), (2, True), (3, True), (4, True), (5, False))
    small_mersennes = [q for _, q in mersennes(19) if q != 3]
    counts = Counter()

    for p, (a, a_fixed), (b, b_fixed) in product(
        bases, five_exponents, other_exponents
    ):
        sigma_five = sigma_power(5, a)
        sigma_other = sigma_power(p, b)
        known_odd = prod(
            odd_part(sigma)
            for sigma, fixed in ((sigma_five, a_fixed), (sigma_other, b_fixed))
            if fixed
        )
        if any(known_odd % q == 0 for q in (3, 5, p)):
            counts["incompatible core"] += 1
            continue
        if b_fixed and odd_part(sigma_other) == 1:
            counts["nonexceptional core"] += 1
            continue

        minimum_core = 3 * 5**a * p**b
        lower = Fraction(4 * sigma_five * sigma_other, minimum_core)
        upper = (
            Fraction(4, 3)
            * local_index(5, a, a_fixed)
            * local_index(p, b, b_fixed)
            * mersenne_tail(19)
        )
        available = [q for q in small_mersennes if q != p and known_odd % q]
        for chosen in subsets(available):
            index = prod(Fraction(q + 1, q) for q in chosen)
            minimum_n = minimum_core * prod(chosen)
            if upper * index <= 2:
                counts["index at most two"] += 1
            else:
                assert lower * index > 2 + Fraction(2, minimum_n), (
                    p, a, a_fixed, b, b_fixed, chosen
                )
                counts["index above target"] += 1

    for label, count in sorted(counts.items()):
        print(f"{label}: {count:,}")


if __name__ == "__main__":
    verify()
