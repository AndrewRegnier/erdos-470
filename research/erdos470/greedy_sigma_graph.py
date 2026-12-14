"""Replay the first abundant greedy squarefree prefixes starting at 3, 5, and 11.

The certificate lists distinct proper divisors summing to the excess. Taking
the complement of that list in the proper divisors represents the number.
"""

from argparse import ArgumentParser
from bisect import bisect_right
from itertools import count
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path

from coprime_squarefree import prime


STARTS = (3, 5, 11)
CERTIFICATE_PATH = Path(__file__).with_suffix(".json")


def first_abundant(start):
    factors = []
    n = sigma = 1
    for p in count(start, 2):
        if not prime(p) or gcd(n, p + 1) != 1:
            continue
        factors.append(p)
        n *= p
        sigma *= p + 1
        if sigma > 2 * n:
            return factors, n, sigma


def products_through(factors, limit):
    products = [1]
    for p in factors:
        products.extend([p * d for d in products if p * d <= limit])
    return sorted(products)


def excess_subset(factors, excess):
    small_cutoff = 2048
    small_divisors = products_through(factors, small_cutoff)
    total_small = sum(small_divisors)
    sums = [1]
    for d in small_divisors:
        sums.append(sums[-1] | (sums[-1] << d))
    missing = ~sums[-1] & ((1 << (total_small // 2 + 1)) - 1)
    radius = missing.bit_length()

    # Vary at most 22 primes. The other primes provide a fixed scaling
    # factor chosen to put the target near the middle of the product range.
    varying, fixed = factors[:22], factors[22:]
    product = prod(varying)
    middle = isqrt(product)
    left = products_through(varying[:11], product)
    right = products_through(varying[11:], product)

    remaining = excess
    chosen = set()
    for _ in range(1000):
        if remaining <= total_small and (sums[-1] >> remaining) & 1:
            break

        limit = remaining - radius
        scale = 1
        for p in reversed(fixed):
            if scale * middle >= limit:
                break
            scale *= p

        best = 0
        for a in left:
            weight = a * scale
            if weight > limit:
                break
            j = bisect_right(right, limit // weight) - 1
            while j >= 0 and weight * right[j] in chosen:
                j -= 1
            if j >= 0:
                best = max(best, weight * right[j])
        assert best > small_cutoff, (factors, remaining, best)
        chosen.add(best)
        remaining -= best
    else:
        raise AssertionError((factors, remaining))

    for i in range(len(small_divisors) - 1, -1, -1):
        if not ((sums[i] >> remaining) & 1):
            d = small_divisors[i]
            chosen.add(d)
            remaining -= d
    assert remaining == 0
    return sorted(chosen)


def record(start):
    factors, n, sigma = first_abundant(start)
    excess = sigma - 2 * n
    assert n == prod(factors) and sigma == prod(p + 1 for p in factors)
    assert gcd(n, sigma) == 1 and 0 < excess < n
    assert all(sigma // (p + 1) < 2 * (n // p) for p in factors)

    divisors = excess_subset(factors, excess)
    assert len(divisors) == len(set(divisors))
    assert all(0 < d < n and n % d == 0 for d in divisors)
    assert sum(divisors) == excess
    return {
        "start": start,
        "prime_factors": factors,
        "n": str(n),
        "sigma": str(sigma),
        "excess": str(excess),
        "excess_subset": [str(d) for d in divisors],
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="write the generated certificate JSON")
    args = parser.parse_args()
    records = [record(start) for start in STARTS]
    if args.write:
        CERTIFICATE_PATH.write_text(dumps(records, indent=2) + "\n", encoding="utf-8")
    else:
        assert records == loads(CERTIFICATE_PATH.read_text(encoding="utf-8"))

    for row in records:
        factors = row["prime_factors"]
        print(f"Start {row['start']} ends at {factors[-1]} with {len(factors)} primes "
              f"and {len(row['excess_subset'])} divisors representing the excess.")


if __name__ == "__main__":
    main()
