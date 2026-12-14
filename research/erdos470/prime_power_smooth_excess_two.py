"""Verify the finite steps for the case Omega(odd part of n+1) = 2."""

from fractions import Fraction
from itertools import combinations
from math import isqrt, prod


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def odd_part(n):
    return n // (n & -n)


def sigma_power(p, a):
    return (p ** (a + 1) - 1) // (p - 1)


def mersennes(k_max):
    return [(k, 2**k - 1) for k in range(2, k_max + 1)
            if prime(k) and prime(2**k - 1)]


def even_exponents(p):
    """Yield (minimum exponent, whether it is fixed)."""
    return [(a, True) for a in (2, 4) if prime(sigma_power(p, a))] + [(6, False)]


def subsets(values):
    for size in range(len(values) + 1):
        yield from combinations(values, size)


def verify():
    cutoff = 19
    small_mersennes = [p for _, p in mersennes(cutoff)]
    tail_factor = Fraction(2**cutoff, 2**cutoff - 1)
    bounded_mersennes = mersennes(33)
    boxes = bounded = subsets_tested = 0

    for r in range(3, 127, 2):
        if r == 5 or not prime(r):
            continue
        second_exponents = even_exponents(r)
        if prime(odd_part(r + 1)):
            second_exponents.append((1, True))

        for a, a_fixed in even_exponents(5):
            for b, b_fixed in second_exponents:
                m = 5**a * r**b
                s5 = sigma_power(5, a)
                sr = sigma_power(r, b)
                if (a_fixed and s5 == r) or (b_fixed and odd_part(sr) == 5):
                    continue

                if a_fixed and b_fixed:
                    odd = s5 * odd_part(sr)
                    assert odd < 2**33
                    pool = [p for k, p in bounded_mersennes
                            if p != r and p <= odd and pow(odd, k, p) == 1]
                    for chosen in subsets(pool):
                        n = m * prod(chosen)
                        s = s5 * sr * prod(p + 1 for p in chosen)
                        assert s != 2 * (n + 1), (a, r, b, chosen)
                        subsets_tested += 1
                    bounded += 1
                    continue

                # Minimize the kernel and its index at the given exponents.
                # For each open exponent, use its limiting index above.
                lower = Fraction(s5 * sr, m)
                upper5 = Fraction(s5, 5**a) if a_fixed else Fraction(5, 4)
                upper_r = Fraction(sr, r**b) if b_fixed else Fraction(r, r - 1)
                upper = upper5 * upper_r * tail_factor
                known_odd = (s5 if a_fixed else 1) * (odd_part(sr) if b_fixed else 1)
                pool = [p for p in small_mersennes if p != r and known_odd % p]
                for chosen in subsets(pool):
                    factor = prod(Fraction(p + 1, p) for p in chosen)
                    n_min = m * prod(chosen)
                    assert upper * factor <= 2 or lower * factor > 2 + Fraction(2, n_min), (
                        a, a_fixed, r, b, b_fixed, chosen
                    )
                    boxes += 1
    print(f"Verified {boxes} unbounded exponent boxes and {subsets_tested} subsets "
          f"across {bounded} bounded exponent pairs.")


if __name__ == "__main__":
    verify()
