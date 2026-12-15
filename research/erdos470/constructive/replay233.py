"""Certify a saturated-support threshold with a serial squarefree search."""

from bisect import bisect_right
from math import isqrt
import resource
import sys
from time import process_time


UNIT = 1 << 80
WINDOW_MASS = 250_000


def odd_primes_below(cutoff):
    odd_count = cutoff // 2
    composite = bytearray(odd_count)
    for p in range(3, isqrt(cutoff - 1) + 1, 2):
        if not composite[p // 2]:
            first = p * p // 2
            composite[first::p] = bytes([1]) * ((odd_count - 1 - first) // p + 1)
    return [2 * i + 1 for i in range(1, odd_count) if not composite[i]]


def suffix_bounds(primes):
    saturated = [UNIT] * (len(primes) + 1)
    correction = [UNIT] * (len(primes) + 1)
    for index in range(len(primes) - 1, -1, -1):
        p = primes[index]
        saturated[index] = -(-saturated[index + 1] * p // (p - 1))
        correction[index] = -(-correction[index + 1] * p * p // (p * p - 1))
    return saturated, correction


def proper_divisors(support):
    if len(support) > 17:
        raise RuntimeError(f"divisor generation cap at {support}")
    digits = [1]
    for prime in support:
        digits.extend([value * prime for value in digits])
    digits.sort()
    return digits[:-1]


def window_loss(digits):
    # For a loss of at least one, a digit larger than the available
    # mass already prevents any earlier window from reaching the end.
    mass = 0
    earliest = 0
    for index, digit in enumerate(digits):
        if digit >= mass:
            earliest = index
        mass += digit
    if mass - sum(digits[earliest + 1:]) > WINDOW_MASS:
        return None

    attainable = 1
    mass = 0
    for index, digit in enumerate(digits):
        mass += digit
        if mass > WINDOW_MASS:
            break
        attainable |= attainable << digit
        if index < earliest:
            continue
        lower_half = (1 << (mass // 2 + 1)) - 1
        loss = max(1, (lower_half & ~attainable).bit_length())
        if 4 * loss > mass:
            continue
        running_mass = mass
        for next_digit in digits[index + 1:]:
            if next_digit > running_mass - 2 * loss + 1:
                break
            running_mass += next_digit
        else:
            return loss
    return None


def certify(threshold, cutoff):
    primes = odd_primes_below(cutoff)
    saturated, correction = suffix_bounds(primes)
    visited = represented = bounded = 0

    def search(start, support, m, sigma, denominator, loss, divisors):
        nonlocal visited, represented, bounded
        visited += 1
        if visited % 25_000 == 0:
            print(f"progress visited={visited} cpu_seconds={process_time():.3f}", flush=True)
        if visited > 2_000_000:
            raise RuntimeError("node cap")
        proper_mass = sigma - m

        if loss is not None and m >= loss:
            if m <= proper_mass - loss:
                represented += 1
                return
            if support[-1] * proper_mass >= m:
                last_fitting = (proper_mass + 1) // loss - 2
                suffix = bisect_right(primes, last_fitting, lo=start)
                # Replace the universal correction constant by a prefix-specific bound.
                bound = (2 * m + loss) * m * correction[start] * saturated[suffix]
                if 100 * bound < threshold * denominator * sigma * UNIT**2:
                    bounded += 1
                    return

        if 100 * m >= threshold * denominator:
            raise RuntimeError(f"unexcluded threshold support: {support}")
        for index in range(start, len(primes)):
            if 100 * m * saturated[index] < threshold * denominator * UNIT:
                break
            p = primes[index]
            child = (*support, p)
            if (loss is not None and p * loss <= proper_mass - 2 * loss + 1
                    and p * proper_mass >= m):
                next_loss = loss
                child_divisors = None
            else:
                if divisors is None:
                    divisors = proper_divisors(support) + [m]
                if len(child) > 17:
                    raise RuntimeError(f"divisor generation cap at {child}")
                child_divisors = sorted(divisors + [d * p for d in divisors])
                next_loss = window_loss(child_divisors[:-1]) if len(child) >= 4 else None
            search(index + 1, child, m * p, sigma * (p + 1),
                   denominator * (p - 1), next_loss, child_divisors)

    search(0, (), 1, 1, 1, None, [1])
    print(f"threshold={threshold}/100 cutoff={cutoff} odd_primes={len(primes)}")
    print(f"certified visited={visited} represented={represented} bounded={bounded} "
          f"cpu_seconds={process_time():.3f}")


def check_seed_limits():
    odd_digits = proper_divisors((3, 5))
    even_digits = proper_divisors((2, 5, 7))
    if sum(odd_digits) != 9 or 2 * (15 + sum(odd_digits)) <= 3 * 15:
        raise RuntimeError("odd seed example failed")
    excess = sum(even_digits) - 70
    attainable = 1
    for digit in even_digits:
        attainable |= attainable << digit
    if excess != 4 or (attainable >> excess) & 1:
        raise RuntimeError("even seed example failed")
    print("seed checks: I(15)=8/5 > 3/2, support saturation=15/8 < 2; "
          "70 is weird with I(70)=72/35 > 2", flush=True)


if __name__ == "__main__":
    memory = 160 * 1024**2
    resource.setrlimit(resource.RLIMIT_AS, (memory, memory))
    resource.setrlimit(resource.RLIMIT_CPU, (12, 13))
    check_seed_limits()
    certify(*(map(int, sys.argv[1:]) if len(sys.argv) > 1 else (545, 440_000)))
