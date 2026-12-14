"""Exclude odd weird numbers with 5 absent and at most three exceptional powers."""

from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import prod

from prime_power_smooth_excess_two import mersennes, prime, sigma_power, subsets


@cache
def mersenne_primes(cutoff):
    return tuple(p for _, p in mersennes(cutoff))


@cache
def prime_power(p, a):
    return p**a, sigma_power(p, a)


@cache
def mersenne_subsets(primes):
    return [(subset, prod(subset), prod(p + 1 for p in subset)) for subset in subsets(primes)]


def represented_excess(factors, n, target):
    """Produce an explicit distinct proper divisor subset for the excess."""
    powers = [[p**j for j in range(a + 1)] for p, a in factors]
    divisors = sorted(prod(parts) for parts in product(*powers))
    divisors = divisors[:bisect_right(divisors, min(n - 1, target))]
    small_limit = min(target, 8192 if divisors[-1] > 8192 else sum(divisors))
    small_end = bisect_right(divisors, small_limit)
    small = [None] * (small_limit + 1)
    small[0] = ()
    for d in divisors[:small_end]:
        for value in range(small_limit - d, -1, -1):
            if small[value] is not None and small[value + d] is None:
                small[value + d] = small[value] + (d,)

    stack = [(len(divisors), target, ())]
    for _ in range(300_000):
        if not stack:
            break
        end, remainder, chosen = stack.pop()
        if remainder <= small_limit:
            if small[remainder] is not None:
                return chosen + small[remainder]
            continue
        end = bisect_right(divisors, remainder, small_end, end)
        if end > small_end:
            d = divisors[end - 1]
            stack.append((end - 1, remainder, chosen))
            stack.append((end - 1, remainder - d, chosen + (d,)))
    raise AssertionError((n, target, factors))


def verify():
    mersenne_bound = Fraction(2**13, 2**13 - 1) * prod(
        Fraction(p + 1, p) for p in mersenne_primes(13)
    )
    assert mersenne_bound * Fraction(3, 4) * Fraction(5, 4) * Fraction(7, 6) * Fraction(11, 10) < 2
    two_exception_bound = mersenne_bound * Fraction(9, 8) * Fraction(11, 10)
    assert two_exception_bound < 2
    assert two_exception_bound * Fraction(59, 58) < 2

    results = Counter()
    primitive_minima = set()

    def visit(bases, exponents, cutoff, subsets_to_check):
        factors = [(p, *prime_power(p, a), fixed) for p, (a, fixed) in zip(bases, exponents)]
        lower_n = prod(power for _, power, _, _ in factors)
        lower_sigma = prod(s for _, _, s, _ in factors)
        upper_numerator = 2**cutoff * prod(s if fixed else p for p, _, s, fixed in factors)
        upper_denominator = (2**cutoff - 1) * prod(
            power if fixed else p - 1 for p, power, _, fixed in factors
        )
        for chosen, mersenne_product, mersenne_sigma in subsets_to_check:
            if upper_numerator * mersenne_sigma <= 2 * upper_denominator * mersenne_product:
                results["index at most two"] += 1
                continue

            n = lower_n * mersenne_product
            sigma = lower_sigma * mersenne_sigma
            if sigma >= 2 * n:
                if sigma == 2 * n:
                    results["perfect minimum"] += 1
                    continue
                exact_powers = [(p, power, s) for p, power, s, _ in factors]
                exact_powers.extend((p, p, p + 1) for p in chosen)
                if any(sigma // s * (s - power) >= 2 * (n // p) for p, power, s in exact_powers):
                    results["nonprimitive minimum"] += 1
                    continue
                prime_exponents = tuple((p, a) for p, (a, _) in zip(bases, exponents))
                prime_exponents += tuple((p, 1) for p in chosen)
                primitive_minima.add(tuple(sorted(prime_exponents)))
                results["primitive abundant minimum"] += 1
                continue

            open_powers = [(p * power, i) for i, (p, power, _, fixed) in enumerate(factors) if not fixed]
            if open_powers and min(open_powers)[0] < 2**cutoff:
                _, i = min(open_powers)
                a, _ = exponents[i]
                assert a < 9, (bases, exponents, chosen)
                old_subset = [(chosen, mersenne_product, mersenne_sigma)]
                for exponent_box in ((a, True), (a + 1, False)):
                    branch = exponents[:i] + (exponent_box,) + exponents[i + 1:]
                    visit(bases, branch, cutoff, old_subset)
                results["exponent splits"] += 1
                continue

            assert cutoff == 19, (bases, exponents, chosen)
            new_primes = tuple(p for p in mersenne_primes(31) if p >= 2**cutoff and p not in bases)
            refinements = [
                (chosen + extra, mersenne_product * new_product, mersenne_sigma * new_sigma)
                for extra, new_product, new_sigma in mersenne_subsets(new_primes)
            ]
            visit(bases, exponents, 31, refinements)
            results["Mersenne cutoff splits"] += 1

    possible_bases = [p for p in range(3, 54, 2) if p != 5 and prime(p)]
    small_mersennes = mersenne_primes(19)
    for bases in combinations(possible_bases, 3):
        chosen_sets = mersenne_subsets(tuple(p for p in small_mersennes if p not in bases))
        choices = [tuple((a, a < 7) for a in range(1, 8) if a != 1 or p not in small_mersennes) for p in bases]
        for exponents in product(*choices):
            visit(bases, exponents, 19, chosen_sets)

    for factors in sorted(primitive_minima):
        n = prod(prime_power(p, a)[0] for p, a in factors)
        sigma = prod(prime_power(p, a)[1] for p, a in factors)
        certificate = represented_excess(factors, n, sigma - 2 * n)
        assert len(certificate) == len(set(certificate))
        assert all(0 < d < n and n % d == 0 for d in certificate)
        assert sum(certificate) == sigma - 2 * n

    for result, count in results.items():
        print(f"{result}: {count:,}")
    print(f"Distinct certified primitive minima: {len(primitive_minima):,}")


if __name__ == "__main__":
    verify()
