"""Search coprime twin-prime square cores by their generalized Pell equation."""

import argparse
from collections import Counter
from math import gcd, prod

from flint import fmpz
from sympy.solvers.diophantine.diophantine import diop_DN


def pell_orbit_seeds(discriminant, norm, unit):
    """Return the least nonnegative second coordinate in each forward orbit."""
    u, v = unit
    seeds = set()
    for left, right in diop_DN(discriminant, norm):
        for sign in (-1, 1):
            y, x = abs(int(left)), sign * abs(int(right))
            while x < 0:
                y, x = u * y + discriminant * v * x, v * y + u * x
            while u * x >= v * y:
                y, x = u * y - discriminant * v * x, u * x - v * y
            if not (y > 0 and y * y - discriminant * x * x == norm):
                raise ArithmeticError("Invalid generalized Pell orbit")
            seeds.add((y, x))
    return sorted(seeds)


def sigma_matches(x, target):
    factors = [(int(r), int(e)) for r, e in fmpz(x).factor()]
    if prod(r**e for r, e in factors) != x:
        raise ArithmeticError("Incomplete factorization")
    for r, exponent in factors:
        if not fmpz(r).is_prime():
            raise ArithmeticError("Composite factor")
        sigma = (r ** (2 * exponent + 1) - 1) // (r - 1)
        target, remainder = divmod(target, sigma)
        if remainder:
            return None
    return factors if target == 1 else None


def search(k_max, q_max):
    counts = Counter()
    for k in range(1, k_max + 1, 6):
        discriminant = 6 * k
        norm = k * k - 2 * k + 4
        (unit,) = diop_DN(discriminant, 1)
        u, v = map(int, unit)
        counts["parameters"] += 1
        for y, x in pell_orbit_seeds(discriminant, norm, (u, v)):
            counts["orbits"] += 1
            while y <= k * q_max + 2:
                q, remainder = divmod(y - 2, k)
                if remainder == 0 and q > 5 and q % 24 == 1 and x % 2 == 1:
                    counts["integral pairs"] += 1
                    p = q - 2
                    successor_product = (q * q - 1) // 2
                    deficiency = (8 + k * (2 * q - 1)) // 3
                    target = 2 * x * x - deficiency
                    if gcd(x, p * q * successor_product * target) == 1:
                        counts["coprime pairs"] += 1
                        if fmpz(q).is_prime() and fmpz(p).is_prime():
                            counts["twin pairs"] += 1
                            factors = sigma_matches(x, target)
                            if factors is not None:
                                n = p * q * x * x
                                if successor_product * target != n + 1:
                                    raise ArithmeticError("The divisor-sum identity failed")
                                print("witness", n, "p", p, "q", q, "factors of x", factors)
                                return counts
                y, x = u * y + discriminant * v * x, v * y + u * x
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("k_max", type=int)
    parser.add_argument("q_max", type=int)
    args = parser.parse_args()
    print(dict(search(args.k_max, args.q_max)))
