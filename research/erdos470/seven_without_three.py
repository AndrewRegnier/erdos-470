"""Verify that an odd weird number coprime to 3 has at least eight distinct primes."""

from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from math import isqrt, prod


def next_prime(n):
    candidate = n + 1
    while any(candidate % k == 0 for k in range(2, isqrt(candidate) + 1)):
        candidate += 1
    return candidate


def eligible_supports(support=(), smallest=5, upper=Fraction(1)):
    if len(support) == 7:
        yield support
        return
    p = smallest
    while True:
        q = p
        bound = upper
        for _ in range(7 - len(support)):
            bound *= Fraction(q, q - 1)
            q = next_prime(q)
        if bound <= 2:
            return
        yield from eligible_supports(support + (p,), next_prime(p),
                                     upper * Fraction(p, p - 1))
        p = next_prime(p)


def value(primes, exponents):
    return prod(p**e for p, e in zip(primes, exponents))


def sigma(primes, exponents):
    return prod((p**(e + 1) - 1) // (p - 1) for p, e in zip(primes, exponents))


def nondeficient(primes, exponents):
    return sigma(primes, exponents) >= 2 * value(primes, exponents)


def boundary(primes, lower, free):
    """Cover nondeficient exponent vectors by the upward sets of the outputs."""
    upper = prod(Fraction(p, p - 1) if i in free
                 else Fraction((p**(e + 1) - 1) // (p - 1), p**e)
                 for i, (p, e) in enumerate(zip(primes, lower)))
    if upper < 2 or (upper == 2 and free):
        return

    corner = lower[:]
    while not nondeficient(primes, corner):
        for i in free:
            corner[i] += 1
    for i in free:
        while corner[i] > lower[i]:
            corner[i] -= 1
            if not nondeficient(primes, corner):
                corner[i] += 1
                break
    yield corner
    # All remaining candidates have a first coordinate below this corner.
    # Fix that coordinate. Earlier coordinates must reach the corner.
    floor = lower[:]
    for i in free:
        remaining = tuple(j for j in free if i != j)
        for e in range(floor[i], corner[i]):
            child = floor[:]
            child[i] = e
            yield from boundary(primes, child, remaining)
        floor[i] = corner[i]


def certify(primes, exponents):
    divisors = [1]
    for p, e in zip(primes, exponents):
        divisors = [d * p**a for d in divisors for a in range(e + 1)]
    n = value(primes, exponents)
    proper = sorted(set(divisors) - {n})
    excess = sum(proper) - n

    def witness(i, target):
        if target == 0:
            return ()
        while i:
            i = bisect_right(proper, target, 0, i) - 1
            if i < 0:
                break
            tail = witness(i, target - proper[i])
            if tail is not None:
                return (proper[i],) + tail
        return None

    chosen = witness(len(proper), excess)
    assert chosen is not None
    assert len(chosen) == len(set(chosen)) and set(chosen) <= set(proper)
    assert sum(set(proper) - set(chosen)) == n


def verify():
    # Six or fewer odd primes distinct from 3 cannot reach abundance.
    assert prod(Fraction(p, p - 1) for p in (5, 7, 11, 13, 17, 19)) < 2
    counts = Counter()
    seen = set()
    for primes in eligible_supports():
        for exponents in boundary(primes, [1] * 7, tuple(range(7))):
            if any(nondeficient(primes, exponents[:i] + [e - 1] + exponents[i+1:])
                   for i, e in enumerate(exponents)):
                continue
            n = value(primes, exponents)
            assert n not in seen
            seen.add(n)
            certify(primes, exponents)
            counts[primes] += 1
    assert len(seen) == 229
    for primes, count in sorted(counts.items()):
        print(primes, count)
    print(f"Verified {len(seen)} minimal candidates. Largest: {max(seen)}")


if __name__ == "__main__":
    verify()
