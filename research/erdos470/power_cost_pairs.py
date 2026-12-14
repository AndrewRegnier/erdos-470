"""Bound the first two exceptional bases from a budget of odd factors."""

from argparse import ArgumentParser
from fractions import Fraction
from math import prod

from fifth_power_pairs import background_bound, power_of_two, upgrade
from prime_power_smooth_excess_two import prime
from repunit_pair_wheel import survives


PERIODS = (360, 1800, 12600, 27720, 65520, 646, 1012)


def saturation_ceiling(baseline, slots):
    """Find the first integer x >= 3 whose saturated index is at most two."""
    assert baseline < 2 and slots >= 1
    low, high = 2, 3
    while baseline * Fraction(high, high - 1)**slots > 2:
        low, high = high, 2 * high
    while high - low > 1:
        mid = (low + high) // 2
        if baseline * Fraction(mid, mid - 1)**slots <= 2:
            high = mid
        else:
            low = mid
    return high


def saturation_limits(slots, baseline=None):
    assert slots >= 2
    if baseline is None:
        baseline = background_bound()
    return (saturation_ceiling(baseline, slots),
            saturation_ceiling(baseline * Fraction(5, 4), slots - 1))


def saturated_pairs(slots=7, baseline=None):
    """Necessary pairs for the two smallest of at most `slots` exceptions."""
    if baseline is None:
        baseline = background_bound()
    first_ceiling, second_ceiling = saturation_limits(slots, baseline)
    cutoff = max(1000, second_ceiling + 1)
    primes = [p for p in range(3, cutoff, 2) if prime(p)]
    later_slots = slots - 2
    tail = [Fraction(cutoff, cutoff - 1)] * later_slots
    best_later = {}
    for r in primes:
        if r >= second_ceiling:
            break
        available = tail + [upgrade(s) for s in primes if s > r]
        best_later[r] = prod(sorted(available, reverse=True)[:later_slots])

    return [
        (p, r) for p in primes if p < first_ceiling
        for r, remaining in best_later.items() if p < r
        if baseline * upgrade(p) * upgrade(r) * remaining > 2
    ]


def odd_exponent_bounds(pairs):
    """Bound q for local sums of odd part q^j at exponents one and three."""
    bases = {p for pair in pairs for p in pair}
    linear = max(((p + 1) // 2 for p in bases), default=0)
    cubic = max(((p * p + 1) // 2 for p in bases if power_of_two(p + 1)), default=0)
    return linear, cubic


def screen_common_repunit_pairs(pairs):
    for period in PERIODS:
        pairs = [(p, r) for p, r in pairs if survives(p, r, period)]
        yield period, pairs
        if not pairs:
            break


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("slots", nargs="?", default=7, type=int)
    parser.add_argument("--screen", action="store_true", help="also run the common-repunit wheel")
    args = parser.parse_args()
    if args.slots < 2:
        parser.error("at least two slots are required")

    limits = saturation_limits(args.slots)
    pairs = saturated_pairs(args.slots)
    linear, cubic = odd_exponent_bounds(pairs)
    print(f"Ceilings for the first two bases are {limits}.")
    print(f"Retained {len(pairs)} pairs with odd-exponent bounds {linear} and {cubic}.")
    for p in sorted({p for p, _ in pairs}):
        print(p, [r for first, r in pairs if first == p])

    if args.slots == 7:
        from sixth_power_pairs import saturated_pairs as six_slot_pairs

        older = set(six_slot_pairs())
        bases = {p for pair in pairs for p in pair}
        assert len(pairs) == 140 and older.issubset(pairs) and len(set(pairs) - older) == 23
        assert bases == {p for p in range(3, 654, 2) if prime(p)}
        assert limits == (31, 671) and (linear, cubic) == (327, 8065)
    if args.slots == 8:
        older = set(saturated_pairs(7))
        assert len(pairs) == 162 and older.issubset(pairs)
        assert max(r for _, r in pairs) == 757
        assert limits == (35, 783) and (linear, cubic) == (379, 8065)

    if args.slots in (7, 8) or args.screen:
        counts = []
        for period, survivors in screen_common_repunit_pairs(pairs):
            counts.append(len(survivors))
            print(period, len(survivors), flush=True)
        if args.slots == 7:
            assert counts == [39, 11, 8, 4, 3, 2, 0]
        if args.slots == 8:
            assert counts == [47, 15, 12, 6, 4, 3, 0]


if __name__ == "__main__":
    main()
