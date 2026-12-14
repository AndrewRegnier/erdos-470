"""Replay the numerical bounds for the pure-prime odd-square excess cutoff."""

from fractions import Fraction
from math import factorial, isqrt, prod

from cost_stratified import verify as verify_repunit_pairs
from fifth_power_pairs import background_bound
from prime_power_smooth_excess_two import prime
from repunit_pair_wheel import survives


def main():
    excess_limit = 10**12
    high_cost_base_minimum = 10**6
    length_minimum = 176
    odd_primes = [p for p in range(3, 1052, 2) if prime(p)]
    assert len(odd_primes) == length_minimum
    assert 2 * prod(odd_primes) > 10**442
    assert excess_limit**3 + excess_limit < 10**442

    # Reduced forms have a <= sqrt(8e/3). Their total number is at
    # most a(1 + ln a) at this upper endpoint.
    leading_limit = isqrt(8 * excess_limit // 3)
    assert leading_limit < 1_634_000
    assert sum(Fraction(15**k, factorial(k)) for k in range(16)) > leading_limit
    class_number_ceiling = 1_634_000 * 16
    h_ceiling = class_number_ceiling // 2

    # Compare products of distinct bases to e-1 or e^j-1.
    cost_one_slots = 40
    assert 2**cost_one_slots > excess_limit
    assert high_cost_base_minimum**2 == excess_limit
    small_cost_ceiling = 200
    high_cost_count = sum(2*j for j in range(2, small_cost_ceiling + 1))
    high_cost_count += (h_ceiling - 1) // (small_cost_ceiling + 1)
    high_cost_index = Fraction(high_cost_base_minimum, high_cost_base_minimum - high_cost_count)
    assert high_cost_index * Fraction(7, 8) < 1

    baseline = background_bound()
    assert baseline * Fraction(5, 4) < 2
    assert not survives(3, 7, 36)
    verify_repunit_pairs(
        slots=cost_one_slots,
        baseline=baseline,
        gp=None,
        jobs=1,
        targeted_multiple=120,
        even_lengths=True,
    )
    print(f"Class number < {class_number_ceiling:,} and h < {h_ceiling:,}")
    print(f"At most {high_cost_count:,} bases above cost one and their index is at most {high_cost_index}")


if __name__ == "__main__":
    main()
