"""Exclude excess two with 9|n, 5∤n and exactly four exceptional bases."""

from collections import Counter
from fractions import Fraction
from math import gcd, prod

from mersenne_three_once import SMALL, TAIL, ceil, coordinate, tail_upper, tighten, upper
from prime_power_smooth_excess_two import prime, subsets


def upgrade(p):
    return Fraction(p * p, p * p - 1) if p in SMALL else Fraction(p, p - 1)


def admissible_pairs():
    saturated_three = Fraction(3, 2) * tail_upper(0) * prod(
        Fraction(p + 1, p) for p in SMALL
    )
    assert saturated_three * Fraction(7, 8) * prod(upgrade(p) for p in (11, 13, 17)) < 2
    assert saturated_three * Fraction(29, 28) ** 3 < 2
    assert saturated_three * Fraction(11, 10) * Fraction(107, 106) ** 2 < 2
    return [
        (p, q)
        for p in range(7, 29, 2)
        for q in range(p + 2, 107, 2)
        if prime(p) and prime(q)
        and saturated_three * upgrade(p) * upgrade(q) * Fraction(q + 2, q + 1) > 2
    ]


def admissible_minimum(row, bases):
    while gcd(row[2], bases) != 1:
        if not row[3]:
            return None
        row = tighten(row, False)
    return row


def admissible_rows(rows):
    bases = prod(row[0] for row in rows)
    adjusted = tuple(admissible_minimum(row, bases) for row in rows)
    if None not in adjusted:
        return adjusted
    return None


def exceptional_coordinate(p):
    return coordinate(p, 2 if p in SMALL else 1, False)


def split(rows, i):
    free = [(p * power, j) for j, (p, power, _, opened) in enumerate(rows) if opened]
    pivot = min(free, default=None)
    if pivot is not None and pivot[0] <= tail_upper(i).numerator:
        _, j = pivot
        row = rows[j]
        yield rows[:j] + (tighten(row, True),) + rows[j + 1:], i
        bases = prod(r[0] for r in rows)
        raised = admissible_minimum(tighten(row, False), bases)
        assert raised is not None
        yield rows[:j] + (raised,) + rows[j + 1:], i
        return

    assert i < len(TAIL), ("unresolved Mersenne tail above successor exponent 127", rows)
    p = 2**TAIL[i] - 1
    yield rows, i + 1
    if all(row[0] != p for row in rows):
        extended = admissible_rows(rows + (coordinate(p, 1),))
        if extended is not None:
            yield extended, i + 1


class Replay:
    def __init__(self):
        self.counts = Counter()
        self.largest_upper_endpoint = 0

    def complete(self, rows, i):
        self.counts["completion nodes"] += 1
        minimum = prod(row[1] for row in rows)
        divisor_sum = prod(row[2] for row in rows)
        if divisor_sum >= 2 * minimum:
            assert divisor_sum != 2 * minimum + 2, (rows, minimum, divisor_sum)
            self.counts["nondeficient exact minima"] += 1
        elif upper(rows, i) <= 2:
            self.counts["deficient completions"] += 1
        else:
            for child, next_i in split(rows, i):
                self.complete(child, next_i)

    def prefix(self, rows, i):
        self.counts["prefix nodes"] += 1
        q = rows[2][0]
        minimum = prod(row[1] for row in rows)
        divisor_sum = prod(row[2] for row in rows)
        if divisor_sum >= 2 * minimum:
            self.counts["nondeficient prefixes"] += 1
            return
        bound = upper(rows, i)
        if bound * Fraction(q + 2, q + 1) <= 2:
            self.counts["deficient prefixes"] += 1
            return
        if bound < 2:
            least_r = max(q + 2, ceil(Fraction(divisor_sum - 2, 2 * minimum - divisor_sum)))
            greatest_r = ceil(2 / (2 - bound)) - 1
            if least_r > greatest_r:
                self.counts["empty prime intervals"] += 1
                return
            if greatest_r - least_r <= 4:
                self.counts["narrow prime intervals"] += 1
                self.largest_upper_endpoint = max(self.largest_upper_endpoint, greatest_r)
                for r in range(least_r | 1, greatest_r + 1, 2):
                    if all(row[0] != r for row in rows) and prime(r):
                        self.counts["prime completion choices"] += 1
                        extended = admissible_rows(rows + (exceptional_coordinate(r),))
                        if extended is not None:
                            self.complete(extended, i)
                return
        for child, next_i in split(rows, i):
            self.prefix(child, next_i)


def verify():
    pairs = admissible_pairs()
    replay = Replay()
    for p, q in pairs:
        for chosen in subsets([r for r in SMALL if r not in (7, p, q)]):
            if p != 7:
                chosen += (7,)
            rows = (coordinate(3, 2, False), exceptional_coordinate(p), exceptional_coordinate(q))
            rows += tuple(coordinate(r, 1) for r in chosen)
            adjusted = admissible_rows(rows)
            if adjusted is not None:
                replay.prefix(adjusted, 0)
    print(f"admissible pairs: {len(pairs):,}")
    print(f"largest prime upper endpoint: {replay.largest_upper_endpoint:,}")
    for label, count in sorted(replay.counts.items()):
        print(f"{label}: {count:,}")


if __name__ == "__main__":
    verify()
