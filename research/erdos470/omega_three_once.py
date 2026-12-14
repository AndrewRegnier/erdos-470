"""Close the 3||n, three-exception branch of sigma(n)=2n+2 at odd-part count three."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import count
from math import isqrt, prod

from prime_power_smooth_excess_two import mersennes, odd_part, prime, sigma_power, subsets

CUTOFF = 31


def passes_trial_division(n):
    """May accept a composite, thereby retaining additional exponent boxes."""
    return n > 1 and all(n % i for i in range(2, min(200, isqrt(n)) + 1))


@lru_cache(None)
def exponent_boxes(p):
    boxes = []
    for a in (1, 2, 3, 4, 6, 10, 12):
        power = p**a
        sigma = sigma_power(p, a)
        odd = odd_part(sigma)
        if odd % 3 and odd % 5 and passes_trial_division(odd):
            boxes.append((power, sigma, odd, True))
    minimum = 16
    boxes.append((p**minimum, sigma_power(p, minimum), 1, False))
    return boxes


def ceil(value):
    return -(-value.numerator // value.denominator)


def verify():
    small = [p for _, p in mersennes(CUTOFF) if p != 3]
    omitted = Fraction(2**CUTOFF, 2**CUTOFF - 1)
    background = prod(Fraction(p + 1, p) for p in [3] + small) * omitted
    counts = Counter()
    largest_bound = 0
    for p in count(7, 2):
        if background * Fraction(5, 4) * Fraction(p, p - 1)**2 <= 2:
            break
        if not prime(p):
            continue
        for a, sa, oa, fixed_a in exponent_boxes(5):
            for b, sb, ob, fixed_b in exponent_boxes(p):
                if oa % p == 0:
                    continue
                lower = Fraction(4 * sa * sb, 3 * a * b)
                upper = Fraction(4, 3) * omitted
                upper *= Fraction(sa, a) if fixed_a else Fraction(5, 4)
                upper *= Fraction(sb, b) if fixed_b else Fraction(p, p - 1)
                allowed = [t for t in small if t != p and oa % t and ob % t]
                for selected in subsets(allowed):
                    counts['prefixes'] += 1
                    minimum = 3 * a * b * prod(selected)
                    index = prod(Fraction(t + 1, t) for t in selected)
                    low_index, high_index = lower * index, upper * index
                    if low_index >= 2 or high_index * Fraction(p + 2, p + 1) <= 2:
                        continue
                    assert high_index < 2
                    low = max(p + 2, ceil((low_index - Fraction(2, minimum)) / (2 - low_index)))
                    high = ceil(2 / (2 - high_index)) - 1
                    largest_bound = max(largest_bound, high)
                    for q in range(low | 1, high + 1, 2):
                        if q in selected or oa % q == 0 or ob % q == 0 or not prime(q):
                            continue
                        counts['prime completions'] += 1
                        for power, sigma, odd, fixed in exponent_boxes(q):
                            if odd % p == 0 or any(odd % t == 0 for t in selected):
                                continue
                            counts['last exponent boxes'] += 1
                            q_upper = Fraction(sigma, power) if fixed else Fraction(q, q - 1)
                            assert (high_index * q_upper <= 2 or
                                    low_index * Fraction(sigma, power) > 2 + Fraction(2, minimum * power)), (
                                        p, q, a, b, power, selected)
    print('First excluded smaller base:', p, 'largest bound on last base:', largest_bound)
    print(dict(counts), 'unresolved: 0')


if __name__ == '__main__':
    verify()
