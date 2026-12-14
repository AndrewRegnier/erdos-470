"""Bound the two smallest exceptional bases for odd part q**5 at excess two."""

from fractions import Fraction
from itertools import product
from math import prod

from prime_power_smooth_excess_two import mersennes, odd_part, prime, sigma_power


def power_of_two(n):
    return n > 0 and n & (n - 1) == 0


def upgrade(p):
    if power_of_two(p + 1):
        return Fraction(p * p, p * p - 1)
    return Fraction(p, p - 1)


def background_bound():
    return Fraction(8192, 8191) * prod(Fraction(p + 1, p) for _, p in mersennes(13))


def saturated_pairs():
    """Give all pairs allowed by the five exceptional saturated factors."""
    baseline = background_bound()
    assert baseline * Fraction(23, 22)**5 <= 2
    assert baseline * Fraction(5, 4) * Fraction(449, 448)**4 <= 2

    cutoff = 1000
    primes = [p for p in range(3, cutoff, 2) if prime(p)]
    tail = [Fraction(cutoff, cutoff - 1)] * 3
    best_later = {}
    for r in primes:
        if r >= 449:
            break
        bound = tail + [upgrade(s) for s in primes if s > r]
        best_later[r] = prod(sorted(bound, reverse=True)[:3])

    return [
        (p, r) for p in primes if p < 23
        for r, remaining in best_later.items() if p < r
        if baseline * upgrade(p) * upgrade(r) * remaining > 2
    ]


def odd_exponent_choices(p):
    for a in (1, 3):
        q = odd_part(sigma_power(p, a))
        if prime(q):
            yield q, a


def local_choices_through(p, cutoff):
    yield from ((q, a) for q, a in odd_exponent_choices(p) if q <= cutoff)
    a = 2
    while (q := sigma_power(p, a)) <= cutoff:
        if prime(q):
            yield q, a
        a += 2


def mod_square_obstruction(p, r):
    return r % p != 1 and pow(r, p - 1, p * p) == 1


def large_repunit_pairs():
    return [(p, r) for p, r in saturated_pairs()
            if not (mod_square_obstruction(p, r) or mod_square_obstruction(r, p))]


def verify():
    pairs = saturated_pairs()
    cutoff = max(q for pair in pairs for p in pair for q, _ in odd_exponent_choices(p))
    assert cutoff == 211
    small_cases = []
    for p, r in pairs:
        for (q, a), (other_q, b) in product(local_choices_through(p, cutoff), local_choices_through(r, cutoff)):
            if q == other_q and q not in (p, r) and not power_of_two(q - 1):
                small_cases.append((p, a, r, b, q))
    assert small_cases == [(5, 2, 61, 1, 31)]
    assert background_bound() * Fraction(31, 32) * Fraction(31, 25) * Fraction(31, 30) < 2

    survivors = large_repunit_pairs()
    assert len(pairs) == 96 and len(survivors) == 82
    print(f"All shared odd primes through {cutoff} are excluded.")
    print(f"The prime-square test leaves {len(survivors)} of {len(pairs)} saturated pairs.")
    for p in sorted({p for p, _ in survivors}):
        print(p, [r for first, r in survivors if first == p])


if __name__ == "__main__":
    verify()
