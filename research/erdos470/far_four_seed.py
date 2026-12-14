"""Exact bounded seed check for three near primes and a distant fourth."""
from collections import Counter
from fractions import Fraction
from math import prod


def verify():
    assert Fraction(192, 105) * prod(
        Fraction(p, p - 1) for p in (41, 43, 47, 53)
    ) < 2
    assert Fraction(192, 105) * prod(
        Fraction(p, p - 1) for p in (43, 47, 53, 59)
    ) < 2
    near = (37, 41, 43)
    index = Fraction(96, 105) * prod(Fraction(p, p - 1) for p in near)
    assert 1 / (1 - index) == Fraction(66150, 919) < 72

    counts = Counter()
    minimum = None
    for q in (47, 53, 59, 61, 67, 71):
        primes = (*near, q)
        stack = [((1, 1, 1, 1), frozenset(range(4)))]
        while stack:
            exponents, free = stack.pop()
            powers = [p**a for p, a in zip(primes, exponents)]
            sums = [(p * w - 1) // (p - 1) for p, w in zip(primes, powers)]
            excess = 192 * prod(sums) - 210 * prod(powers)
            if excess >= 0:
                counts["covered"] += 1
                if excess and (minimum is None or excess < minimum):
                    minimum = excess
                continue

            upper_num = 192 * prod(
                p if i in free else sums[i] for i, p in enumerate(primes)
            )
            upper_den = 210 * prod(
                p - 1 if i in free else powers[i] for i, p in enumerate(primes)
            )
            if upper_num <= upper_den:
                counts["deficient"] += 1
                continue

            i = min(free, key=lambda i: (powers[i], i))
            raised = list(exponents)
            raised[i] += 1
            stack.extend(((exponents, free - {i}), (tuple(raised), free)))
            counts["split"] += 1

    assert counts == Counter(covered=8, deficient=7, split=9)
    assert minimum == 337386 > 1458
    print(f"Seed boxes {dict(counts)}, minimum positive excess {minimum}")


if __name__ == "__main__":
    verify()
