"""Check the excess-two branches with at most three odd factors and 3 or 5 absent."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import prod

from prime_power_smooth_excess_two import mersennes, odd_part, prime, sigma_power, subsets


def exponent_boxes(p):
    """Return the minimum exponent and whether it is fixed."""
    for a in (1, 2, 3, 4, 6):
        if prime(odd_part(sigma_power(p, a))):
            yield a, True
    yield 10, False


def verify():
    mersenne_bound = Fraction(2**13, 2**13 - 1) * prod(
        Fraction(p + 1, p) for _, p in mersennes(13)
    )
    assert mersenne_bound * Fraction(3, 4) * Fraction(5, 4) * Fraction(7, 6) * Fraction(11, 10) < 2
    two_exception_bound = mersenne_bound * Fraction(9, 8) * Fraction(11, 10)
    assert two_exception_bound < 2
    assert two_exception_bound * Fraction(59, 58) < 2

    possible_bases = [p for p in range(3, 54, 2) if p != 5 and prime(p)]
    choices = {p: list(exponent_boxes(p)) for p in possible_bases}
    small_mersennes = [p for _, p in mersennes(19)]
    tail_factor = Fraction(2**19, 2**19 - 1)
    results = Counter()

    for bases in combinations(possible_bases, 3):
        for exponents in product(*(choices[p] for p in bases)):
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
            eligible = [p for p in small_mersennes if p not in bases and known_odd % p]
            for chosen in subsets(eligible):
                index = prod(Fraction(p + 1, p) for p in chosen)
                if upper * index <= 2:
                    results["index at most two"] += 1
                    continue
                minimum_n = minimum_core * prod(chosen)
                assert lower * index > 2 + Fraction(2, minimum_n), (bases, exponents, chosen)
                results["index above target"] += 1

    print(f"Verified {sum(results.values()):,} boxes.")
    for result, count in results.items():
        print(f"{result}: {count:,}")


if __name__ == "__main__":
    verify()
