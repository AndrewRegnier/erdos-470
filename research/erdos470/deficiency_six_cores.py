"""Classify odd solutions of 2m - sigma(m) = 6 by distinct prime count.

Prime bounds use I(m) + 6/m = 2 and the product of the local limits
p/(p - 1). Splitting exponent boxes supplies strict upper index bounds U
below 2; a full support in such a box must have m <= 6/(2 - U).
"""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from functools import cache
from math import gcd, prod

from anchor105_equation import index, prime, saturated


TARGET = 2
DEFICIENCY = 6
index = cache(index)
saturated = cache(saturated)


def next_prime_cap(prefix_index, prefix_minimum, remaining):
    """Bound the least of the remaining primes by a decreasing index estimate."""
    assert prefix_index < TARGET and remaining > 0

    def permits(r):
        return (prefix_index * saturated(r)**remaining
                + Fraction(DEFICIENCY, prefix_minimum * r**remaining) >= TARGET)

    low, high = 1, 2
    while permits(high):
        low, high = high, 2 * high
    while low + 1 < high:
        mid = (low + high) // 2
        if permits(mid):
            low = mid
        else:
            high = mid
    return low


def exponent_boxes(free, fixed_index, fixed_product, stats):
    """Cover the eligible deficient exponent vectors by boxes below index 2."""
    stats['exponent nodes'] += 1
    minimum = fixed_index * prod(index(p, power) for p, power in free)
    if minimum >= TARGET:
        return
    if not compatible(free, fixed_index, fixed_product):
        stats['gcd exclusions'] += 1
        return

    upper = fixed_index * prod(saturated(p) for p, _ in free)
    # The largest free prime survives in the reduced numerator of `upper`.
    # It cannot divide the odd fixed product or any free prime minus one.
    # With no free primes, `upper` is the minimum already checked above.
    assert upper != TARGET
    if upper < TARGET:
        yield free, fixed_index, fixed_product, upper
        return

    for others, local_index, power in split_exponents(free, fixed_index, TARGET, stats):
        yield from exponent_boxes(others, fixed_index * local_index, fixed_product * power, stats)


def split_exponents(free, fixed_index, target, stats):
    """Partition the vectors with index below `target` by fixing one power."""
    steps = 1
    split = tuple((p, power * p) for p, power in free)
    while fixed_index * prod(index(p, power) for p, power in split) < target:
        split = tuple((p, power * p) for p, power in split)
        steps += 1
    stats['max split steps'] = max(stats['max split steps'], steps)

    # Partition by the first free coordinate below its split threshold.
    for position, (p, power) in enumerate(free):
        others = split[:position] + free[position + 1:]
        cutoff = split[position][1]
        while power < cutoff:
            yield others, index(p, power), power
            power *= p


def support_boxes(support, stats):
    return exponent_boxes(tuple((p, p) for p in support), Fraction(1), 1, stats)


def compatible(free, fixed_index, fixed_product):
    # The fixed divisor sum divides sigma(m), while the minimum product
    # divides m. Their gcd must therefore divide 2m - sigma(m).
    fixed_sum = fixed_index.numerator * (fixed_product // fixed_index.denominator)
    minimum_product = fixed_product * prod(power for _, power in free)
    return DEFICIENCY % gcd(fixed_sum, minimum_product) == 0


def bounded_powers(free, fixed_index, fixed_product, bound):
    """Enumerate a finite exponent box up to its proven product bound."""
    if not free:
        if fixed_product <= bound:
            yield fixed_product, fixed_index
        return

    (p, power), *others = free
    tail_minimum = prod(minimum for _, minimum in others)
    while fixed_product * power * tail_minimum <= bound:
        yield from bounded_powers(others, fixed_index * index(p, power), fixed_product * power, bound)
        power *= p


def candidate_prefixes(prefix, prefix_minimum, remaining, stats):
    if remaining == 1:
        yield prefix
        return

    upper = max((upper for _, _, _, upper in support_boxes(prefix, stats)),
                default=None)
    if upper is None:
        return
    cap = next_prime_cap(upper, prefix_minimum, remaining)
    stats['max prime cap'] = max(stats['max prime cap'], cap)
    start = prefix[-1] + 2 if prefix else 3
    for p in range(start, cap + 1, 2):
        if prime(p):
            yield from candidate_prefixes(prefix + (p,), prefix_minimum * p,
                                           remaining - 1, stats)


def check_prime_interval(free, fixed_index, fixed_product, low, high, stats):
    for p in range(low | 1, high + 1, 2):
        if not prime(p):
            continue
        stats['last prime choices'] += 1
        for powers, fixed, product, upper in exponent_boxes(
                free + ((p, p),), fixed_index, fixed_product, stats):
            bound = DEFICIENCY / (TARGET - upper)
            for m, exact_index in bounded_powers(powers, fixed, product, bound):
                stats['finite exponent points'] += 1
                sigma = exact_index * m
                assert sigma.denominator == 1
                if TARGET * m - sigma == DEFICIENCY:
                    yield m


def finish_last_prime(free, fixed_index, fixed_product, low, high, stats):
    """Refine the deficient prefix and final prime until the interval is short."""
    stats['last prime nodes'] += 1
    if not compatible(free, fixed_index, fixed_product):
        stats['gcd exclusions'] += 1
        return
    minimum = fixed_index * prod(index(p, power) for p, power in free)
    assert minimum < TARGET
    # The least index of the last prime is (p + 1)/p.
    low = max(low, minimum // (TARGET - minimum) + 1)
    upper = fixed_index * prod(saturated(p) for p, _ in free)
    minimum_product = fixed_product * prod(power for _, power in free)
    cap = next_prime_cap(upper, minimum_product, 1)
    high = cap if high is None else min(high, cap)
    if high < low:
        return
    if high - low < 64 or not free:
        yield from check_prime_interval(free, fixed_index, fixed_product, low, high, stats)
        return

    # For p below U/(2-U), increasing every free exponent eventually
    # makes even the weakest possible completion in the interval nondeficient.
    border = upper / (TARGET - upper)
    cutoff = min(high, (border.numerator - 1) // border.denominator)
    yield from check_prime_interval(free, fixed_index, fixed_product,
                                    max(low, cutoff + 1), high, stats)
    if cutoff < low:
        return
    target = TARGET / index(cutoff, cutoff)
    assert minimum < target < upper
    for others, local_index, power in split_exponents(free, fixed_index, target, stats):
        yield from finish_last_prime(others, fixed_index * local_index, fixed_product * power,
                                     low, cutoff, stats)


def classify(count):
    """Return solutions with exactly `count` distinct primes and search counts."""
    assert count >= 0
    stats = Counter()
    solutions = set()
    if count == 0:
        return solutions, stats  # The deficiency of 1 is 1.

    for prefix in candidate_prefixes((), 1, count, stats):
        stats['prime prefixes'] += 1
        low = prefix[-1] + 2 if prefix else 3
        for free, fixed_index, fixed_product, _ in support_boxes(prefix, stats):
            solutions.update(finish_last_prime(free, fixed_index, fixed_product,
                                               low, None, stats))
    return solutions, stats


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--min-support', type=int, default=0)
    parser.add_argument('--max-support', type=int, default=5)
    args = parser.parse_args()
    if not 0 <= args.min_support <= args.max_support:
        parser.error('expected 0 <= min-support <= max-support')

    for count in range(args.min_support, args.max_support + 1):
        solutions, stats = classify(count)
        print(count, sorted(solutions), dict(stats), flush=True)
