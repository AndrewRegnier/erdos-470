"""Audit and strengthen the product gates for three comparable squarefree primes."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from math import gcd, isqrt, prod

from affine_two_far_sums import center_groups

WHEEL = prod((3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37))
LOCAL_MODULI = (9, 5, 7, 11, 13)


def local_tables():
    odd = {}
    for modulus in LOCAL_MODULI:
        units = [residue for residue in range(modulus) if gcd(residue, modulus) == 1]
        odd[modulus] = {
            (prod(triple) % modulus, prod(r + 1 for r in triple) % modulus)
            for triple in combinations_with_replacement(units, 3)
        }
    two = {
        (prod(2*u - 1 for u in triple) % 32, prod(triple) % 16)
        for triple in combinations_with_replacement(range(16), 3)
    }
    return odd, two


def congruence_gate(product_, successor_product, tables):
    odd, two = tables
    return (
        (product_ % 32, (successor_product//8) % 16) in two
        and all(
            (product_ % modulus, successor_product % modulus) in allowed
            for modulus, allowed in odd.items()
        )
    )


def extremal_gate(product_, successor_product, lo, hi):
    diff = successor_product - product_ - 1
    if diff < 0 or diff**3 < 27*product_*(product_ + 1 + diff):
        return False
    if product_ <= lo*lo*hi:
        left, right = lo, lo
    elif product_ <= lo*hi*hi:
        left, right = lo, hi
    else:
        left, right = hi, hi
    return (
        left*right*successor_product <= (left + 1)*(right + 1)*(product_ + left*right)
    )


def product_progression(A, B, target, lo, hi):
    """Return pairs allowed by the input search's endpoint and residue gates."""
    if (A*(hi + 1)**3 - B*hi**3)*lo**3 > target*hi**3:
        return
    if A*(lo + 1)**3 <= B*lo**3:
        return
    common = gcd(A, B)
    if target % common:
        return
    a, b, t = A//common, B//common, target//common
    assert b % 2 == 1
    modulus = 8*a
    start = lo**3
    start += (-t*pow(b, -1, modulus) - start) % modulus
    for candidate in range(start, hi**3 + 1, modulus):
        if candidate % 2 == 0 or gcd(candidate, WHEEL) != 1:
            continue
        numerator = b*candidate + t
        assert numerator % modulus == 0
        successor_product = numerator//a
        diff = successor_product - candidate - 1
        if (diff - 3*lo)**3 >= 27*candidate**2 and diff <= 3*hi + 3*candidate//lo:
            yield candidate, successor_product


def small_prime(number):
    return number > 1 and all(number % d for d in range(2, isqrt(number) + 1))


def audit_planted_cases():
    tables = local_tables()
    counts = Counter()
    for excess in range(90, 343, 12):
        lo, hi = excess + 1, 5*excess//4
        primes = [p for p in range(lo, hi + 1) if small_prime(p)]
        triples = {
            prod(triple): prod(r + 1 for r in triple)
            for triple in combinations(primes, 3)
        }
        for product_, successor_product in triples.items():
            assert extremal_gate(product_, successor_product, lo, hi)
            assert congruence_gate(product_, successor_product, tables)
        counts['triples'] += len(triples)

        positions = (0, len(triples)//2, len(triples) - 1)
        for position in positions:
            product_, successor_product = list(triples.items())[position]
            target = excess//2
            # Make the planted triple exact with positive coefficients and small target.
            A = target*pow(successor_product, -1, product_) % product_ + product_
            B = (A*successor_product - target)//product_
            # A smaller coefficient also gives a denser progression for gate testing.
            dense_A = excess//2 + 7
            dense_B = (dense_A*successor_product)//product_
            if dense_B % 2 == 0:
                dense_B -= 1
            dense_target = dense_A*successor_product - dense_B*product_
            equations = (
                (A, B, target, True),
                (A, B + 2, target, False),
                (A, B, target + 2, False),
                (dense_A, dense_B, dense_target, True),
            )
            for used_A, used_B, used_target, planted in equations:
                expected = {
                    (k, following) for k, following in triples.items()
                    if used_A*following - used_B*k == used_target
                }
                base = set(product_progression(used_A, used_B, used_target, lo, hi))
                interval = {pair for pair in base if extremal_gate(*pair, lo, hi)}
                filtered = {pair for pair in interval if congruence_gate(*pair, tables)}
                assert expected == {pair for pair in base if triples.get(pair[0]) == pair[1]}
                assert expected <= filtered
                if planted:
                    assert (product_, successor_product) in expected
                    counts['planted equations'] += 1
                counts['equations'] += 1
                counts['original gate passes'] += len(base)
                counts['extremal gate passes'] += len(interval)
                counts['local gate passes'] += len(filtered)
                counts['exact hits'] += len(expected)
    return counts


def audit_core_bound():
    counts = Counter()
    assert Fraction(61, 64)*Fraction(35, 34)*Fraction(117, 116)**2 < 1
    for core in (315, 1155):
        direct = set()
        for x in range(core + 12, 2*core + 1, 12):
            if Fraction(2, x - 2) + Fraction(3, core + x) <= Fraction(3, core):
                break
            primes = [x + c for c in (-2, 2, 4, 8) if small_prime(x + c)]
            direct.update((x, pair) for pair in combinations(primes, 2))
        supports = set(center_groups(core, 2, 3))
        assert supports == direct
        counts['small core supports'] += len(supports)
        for x, near in sorted(supports):
            A = (core - 3)*prod(p + 1 for p in near)
            B = core*prod(near)
            common = gcd(A, B)
            target = (core + x)//2
            assert core % common == 0
            if target % common:
                continue
            assert x % common == 0
            assert 3*prod(p + 1 - x for p in near) % common == 0
            assert common <= 135
            if gcd(core//105, 105) == 1:
                assert common <= 15
            lower, upper = (core + x + 1)**3, (5*(core + x)//4)**3
            step = 8*(A//common)
            assert upper - lower < common*step
            counts['surviving core supports'] += 1
    return counts


if __name__ == '__main__':
    print(dict(audit_planted_cases()))
    print(dict(audit_core_bound()))
