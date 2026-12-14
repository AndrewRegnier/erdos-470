"""Verify the local gap and layer examples in FirstGapLayers.md."""

from fractions import Fraction
from itertools import combinations, product
from math import isqrt, prod


def divisors(factors):
    return sorted(prod(terms) for terms in product(*(
        [p**j for j in range(a + 1)] for p, a in factors
    )))


def subset_sums(weights):
    sums = {0}
    for weight in weights:
        sums |= {total + weight for total in sums}
    return sums


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def verify_rough_tail_bounds():
    for m, sigma in ((315, 624), (1155, 2304)):
        primes = [p for p in range(sigma + 1, sigma + 65) if is_prime(p)][:6]
        assert len(primes) == 6
        assert sum(Fraction(1, p) for p in primes) < Fraction(2 * m - sigma, 2 * m)


def verify():
    anchor = [(3, 2), (5, 1), (7, 1)]
    tail = [631, 641, 643, 647, 653, 659, 661]
    factors = anchor + [(p, 1) for p in tail]
    assert all(is_prime(p) for p, _ in factors)
    assert len({p for p, _ in factors}) == len(factors)

    base = divisors(anchor)
    base_sum = sum(base)
    p, q = tail[:2]
    n = prod(r**a for r, a in factors)
    proper = divisors(factors)[:-1]
    assert base_sum == 624 and p == 631
    assert all(d in base for d in proper if d < p)

    # Each maximal proper divisor is deficient, hence so is every proper divisor.
    for i in range(len(factors)):
        maximal = [(r, a - (i == j)) for j, (r, a) in enumerate(factors)]
        ds = divisors(maximal)
        assert ds[-1] == n // factors[i][0]
        assert sum(ds) < 2 * ds[-1]

    excess = sum(proper) - n
    assert excess == 37099109177642367450 > 0
    remaining = excess
    certificate = []
    for d in reversed(proper):
        if d <= remaining:
            certificate.append(d)
            remaining -= d
    assert remaining == 0 and sum(certificate) == excess
    assert len(certificate) == len(set(certificate)) == 18
    assert all(n % d == 0 and 0 < d < n for d in certificate)

    # The three-layer witness uses only proper divisors of 315*p*q.
    target, k, t = 19868, 31, 307
    available = subset_sums(base)
    holes = set(range(base_sum + 1)) - available
    assert holes == {2, 307, 310, 311, 312, 313, 314, 317, 622}
    layers = [{scale * d for d in base} for scale in (1, p, q)]
    assert all(not a & b for a, b in combinations(layers, 2))
    assert target == p * k + t
    assert all(0 <= k - y <= base_sum and 0 <= t - (q - p) * y <= base_sum
               for y in range(31))
    assert 31 > 3 * len(holes)
    assert target == 297 + p * 30 + q and {297, 30, 1} <= available
    for i, j in combinations((1, p, q), 2):
        scaled = {j * b for b in available}
        assert all(target - i * a not in scaled for a in available)
    assert max(b - a - 1 for a, b in zip(sorted(holes), sorted(holes)[1:])) == 304
    for t in range(270, 625):
        assert any(y in available and k - y in available and t - (q - p) * y in available
                   for y in range(28))

    print(f"Primitive abundant n = {n}, excess = {excess}, gap before the first tail layer = 625–630")
    print(f"Excess certificate: {certificate}")
    print(f"Three-layer target: {target} = 297 + {p}*30 + {q}")


if __name__ == "__main__":
    verify_rough_tail_bounds()
    verify()
