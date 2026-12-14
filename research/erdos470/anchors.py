"""Finite checks for the 315 and 1155 families with at most six distinct primes."""

from fractions import Fraction
from math import isqrt, prod

from seven_without_three import boundary, certify


def primes_below(limit):
    return [p for p in range(3, limit, 2)
            if all(p % k for k in range(2, isqrt(p) + 1))]


def proper_sums(n):
    sums = {0}
    for d in range(1, n):
        if n % d == 0:
            sums |= {x + d for x in sums}
    return sums


def certify_powers(u, p, proper):
    # D*(up^(a+1)) has subset sums B + p X, where B is the subset-sum
    # set for all divisors of u and X belongs to D*(up^a).
    full = proper | {u + x for x in proper}
    total = max(proper)
    assert proper == set(range(total + 1)) - {2, total - 2}
    assert {b % p for b in full} == set(range(p))
    cutoff = max(full) + 3 * p
    # In the low tail, these k lie in X for all subsequent powers as well.
    assert cutoff // p <= total - 3
    attainable = {b + p*k for b in full for k in range(cutoff // p + 1) if k != 2}
    assert set(range(cutoff + 1)) - attainable == {2}
    # Between the cutoff and middle take b in the right residue class.
    # Then k=(x-b)/p >= 3 and k <= total-3. The other half is symmetric.
    assert p * (total - 6) >= max(full)


def verify_increments():
    # These multiples already are pseudoperfect, so no new exponent on an
    # anchor prime needs to be considered.
    for primes, exponents in [
        ((3, 5, 7), (3, 1, 1)), ((3, 5, 7), (2, 2, 1)),
        ((3, 5, 7), (2, 1, 2)), ((3, 5, 7, 11), (2, 1, 1, 1)),
        ((3, 5, 7, 11), (1, 2, 1, 1)), ((3, 5, 7, 11), (1, 1, 2, 1)),
        ((3, 5, 7, 11), (1, 1, 1, 2)),
    ]:
        certify(primes, exponents)


def verify():
    verify_increments()
    for u, cap in ((315, 311), (1155, 770)):
        proper = proper_sums(u)
        s = u + max(proper)
        for p in primes_below(cap):
            if u % p:
                certify_powers(u, p, proper)
                deficiency = (2*u - s)*p - s
                if deficiency > 0:
                    assert deficiency >= 18 and p*deficiency-s >= deficiency

    def upper(primes):
        return Fraction(624, 315) * prod(Fraction(p, p-1) for p in primes)
    assert upper((313, 317, 331)) < 2
    assert upper((311, 313, 331)) < 2
    assert upper((311, 317, 331)) < 2
    support = (3, 5, 7, 311, 313, 317)
    found = []
    for exponents in boundary(support, [2, 1, 1, 1, 1, 1], (3, 4, 5)):
        certify(support, exponents)
        found.append(tuple(exponents[3:]))
    assert sorted(found) == [(1, 2, 2), (2, 1, 2), (2, 2, 1)]
    print("Both anchors and all three exceptional corners verified.")


if __name__ == "__main__":
    verify()
