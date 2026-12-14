"""Exclude excess two when the odd part is the sixth power of an odd prime."""

from fractions import Fraction
from math import prod

from fifth_power_pairs import background_bound, power_of_two, upgrade
from fifth_power_pairs import saturated_pairs as fifth_power_pairs
from prime_power_smooth_excess_two import prime
from repunit_pair_wheel import survives


def saturated_pairs():
    baseline = background_bound()
    first_ceiling, second_ceiling = 27, 559
    assert baseline * Fraction(first_ceiling, first_ceiling - 1)**6 <= 2
    assert baseline * Fraction(5, 4) * Fraction(second_ceiling, second_ceiling - 1)**5 <= 2

    cutoff = 1000
    primes = [p for p in range(3, cutoff, 2) if prime(p)]
    tail = [Fraction(cutoff, cutoff - 1)] * 4
    best_later = {}
    for r in primes:
        if r >= second_ceiling:
            break
        available = tail + [upgrade(s) for s in primes if s > r]
        best_later[r] = prod(sorted(available, reverse=True)[:4])

    return [
        (p, r) for p in primes if p < first_ceiling
        for r, remaining in best_later.items() if p < r
        if baseline * upgrade(p) * upgrade(r) * remaining > 2
    ]


def verify():
    pairs = saturated_pairs()
    previous = set(fifth_power_pairs())
    assert len(pairs) == 117 and len(previous) == 96
    assert previous.issubset(pairs)

    bases = {p for pair in pairs for p in pair}
    linear_cutoff = max((p + 1)//2 for p in bases)
    cubic_cutoff = max((p*p + 1)//2 for p in bases if power_of_two(p + 1))
    assert (linear_cutoff, cubic_cutoff) == (271, 8065)
    assert max(linear_cutoff, cubic_cutoff) < 10_000
    print(f"Retained {len(pairs)} saturated pairs, with {len(pairs) - len(previous)} new pairs.")
    print(f"Odd-exponent bounds on q are {linear_cutoff} and {cubic_cutoff}.")

    remaining = pairs
    # The final two periods handle the additional pairs (17,19) and (11,23).
    for period in (360, 1800, 12600, 27720, 65520, 646, 1012):
        remaining = [(p, r) for p, r in remaining if survives(p, r, period)]
        print(period, len(remaining), remaining, flush=True)
        if not remaining:
            break
    assert not remaining


if __name__ == "__main__":
    verify()
