"""Certify the reciprocal divisor-row bounds for the fresh primes 11 and 13."""

from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from math import lcm


@cache
def divisors(value):
    result = [1]
    prime = 3
    while prime * prime <= value:
        if value % prime == 0:
            layer = result[:]
            while value % prime == 0:
                value //= prime
                layer = [d * prime for d in layer]
                result.extend(layer)
        prime += 2
    if value > 1:
        result.extend(d * value for d in result[:])
    return tuple(sorted(result))


def reciprocal_sum(ds):
    return sum((Fraction(1, d) for d in ds), Fraction(0))


def breakpoints(ds, s, first, end):
    points = {first}
    for base in ds:
        while base < first:
            base *= s
        while base < end:
            points.add(base)
            base *= s
    return sorted(points)


def normalized_row(base, s, d):
    while base <= d:
        base *= s
    return Fraction(s * d, (s - 1) * base)


@dataclass
class Counts:
    prefixes: int = 0
    full_row_boxes: int = 0
    full_row_tests: int = 0
    largest_child_ceiling: int = 0


def verify(s):
    target = Fraction(2 * (s - 1), s)
    counts = Counts()

    def visit(prefix, multiple):
        counts.prefixes += 1
        ds = divisors(multiple)
        last = prefix[-1]
        count = len(prefix)
        mass = reciprocal_sum(prefix)

        if mass >= target:
            counts.full_row_boxes += 1
            end = ds[s - 2] if len(ds) >= s - 1 else s * multiple
            for d in breakpoints(ds, s, last, end):
                value = sum(normalized_row(t, s, d) for t in ds)
                assert value >= 1, (s, prefix, multiple, d, value)
                counts.full_row_tests += 1
            return

        # No further divisor at or below d gives enough tail already at last.
        outside_mass = max(target, reciprocal_sum(ds)) - mass
        assert s * last * outside_mass >= s - 1 - count, (s, prefix, multiple)
        if count == s - 2:
            return

        strict_bound = (s - 2 - count + Fraction(1, s)) / (target - mass)
        end = (strict_bound.numerator - 1) // strict_bound.denominator
        forced_next = next((t for t in ds if t > last), None)
        if forced_next is not None:
            end = min(end, forced_next)
        counts.largest_child_ceiling = max(counts.largest_child_ceiling, end)
        for t in range(last + 2, end + 1, 2):
            if t % s == 0:
                continue
            child = (*prefix, t)
            new_multiple = lcm(multiple, t)
            if tuple(d for d in divisors(new_multiple) if d <= t) == child:
                visit(child, new_multiple)

    visit((1,), 1)
    return counts


if __name__ == "__main__":
    for s, expected in [(11, (686, 389, 85)), (13, (12_183, 8_884, 415))]:
        counts = verify(s)
        assert (counts.prefixes, counts.full_row_boxes, counts.largest_child_ceiling) == expected
        print(f"s={s}  {counts.prefixes} prefixes  {counts.full_row_boxes} full-row boxes  "
              f"{counts.full_row_tests} exact tail evaluations.")
