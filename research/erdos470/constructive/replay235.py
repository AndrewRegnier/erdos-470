"""Independently certify the even small-prime bound I(m) < 605/100."""

from bisect import bisect_right
from math import isqrt
import resource
from time import process_time


CUTOFF = 440_000
UNIT = 1 << 64
BITSET_LIMIT = 200_000
NODE_LIMIT = 500_000
DIVISOR_LIMIT = 65_536


def odd_primes_below(cutoff):
    odd_count = cutoff // 2
    composite = bytearray(odd_count)
    for p in range(3, isqrt(cutoff - 1) + 1, 2):
        if not composite[p // 2]:
            first = p * p // 2
            composite[first::p] = b"\x01" * ((odd_count - 1 - first) // p + 1)
    return [2 * i + 1 for i in range(1, odd_count) if not composite[i]]


def represented(proper_divisors, target):
    if target < 0:
        return False
    if target == 0:
        return True
    # Search for the excess, complementary to the desired divisor sum.
    # Drop digits above the target and stop at the first exact witness.
    if target <= BITSET_LIMIT:
        mask = (1 << (target + 1)) - 1
        goal = 1 << target
        attainable = 1
        for digit in proper_divisors:
            if digit > target:
                break
            attainable = (attainable | (attainable << digit)) & mask
            if attainable & goal:
                return True
        return False

    # A bounded exact subset-sum prefix supplies a central interval.
    # Extend the interval one digit at a time, allowing unused digits.
    attainable = 1
    mass = 0
    for index, digit in enumerate(proper_divisors):
        if mass + digit > BITSET_LIMIT:
            break
        attainable |= attainable << digit
        mass += digit
    else:
        return False
    lower_half = (1 << (mass // 2 + 1)) - 1
    low = (lower_half & ~attainable).bit_length()
    high = mass - low
    if low > mass // 2:
        return False
    for digit in proper_divisors[index:]:
        if digit > target or digit > high - low + 1:
            break
        high += digit
        if low <= target <= high:
            return True
    return False


def certify():
    primes = odd_primes_below(CUTOFF)
    saturation = [UNIT] * (len(primes) + 1)
    for index in range(len(primes) - 1, -1, -1):
        p = primes[index]
        saturation[index] = (saturation[index + 1] * p - 1) // (p - 1) + 1

    def search(start, support, divisors, m, sigma, num, den):
        nonlocal visited, paid
        visited += 1
        if visited > NODE_LIMIT:
            raise RuntimeError(f"node cap at {support}")
        if represented(divisors[:-1], sigma - 2 * m):
            paid += 1
            return
        if 100 * num >= 605 * den:
            raise RuntimeError(f"unexcluded support {support} at a={a}")
        for index in range(start, len(primes)):
            if 100 * num * saturation[index] < 605 * den * UNIT:
                break
            p = primes[index]
            if len(divisors) * 2 > DIVISOR_LIMIT:
                raise RuntimeError(f"divisor cap at {support + (p,)}")
            child = sorted(divisors + [d * p for d in divisors])
            search(index + 1, support + (p,), child, m * p, sigma * (p + 1),
                   num * p, den * (p - 1))

    for a in range(1, 20):
        start = bisect_right(primes, (1 << (a + 1)) - 1)
        if 200 * saturation[start] < 605 * UNIT:
            print(f"all a >= {a}: saturation upper {saturation[start]}/{UNIT}")
            break
        m = 1 << a
        sigma = 2 * m - 1
        visited = paid = 0
        search(start, (), [1 << j for j in range(a + 1)], m, sigma, sigma, m)
        print(f"a={a} visited={visited} represented={paid}", flush=True)
    else:
        raise RuntimeError("unclosed powers of two")
    print(f"certified 605/100 cutoff={CUTOFF} odd_primes={len(primes)} "
          f"cpu_seconds={process_time():.3f}", flush=True)


if __name__ == "__main__":
    memory = 160 * 1024**2
    resource.setrlimit(resource.RLIMIT_AS, (memory, memory))
    resource.setrlimit(resource.RLIMIT_CPU, (14, 15))
    certify()
