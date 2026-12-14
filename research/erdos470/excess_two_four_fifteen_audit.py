"""Independently exclude four exceptions at excess two when 15 divides n."""

import argparse
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, prod


def mersenne_exponents():
    yield 2
    for e in range(3, 128, 2):
        if any(e % d == 0 for d in range(3, isqrt(e) + 1, 2)):
            continue
        modulus = (1 << e) - 1
        value = 4
        for _ in range(e - 2):
            value = (value * value - 2) % modulus
        if value == 0:
            yield e


EXPONENTS = tuple(mersenne_exponents())
SMALL = tuple((1 << e) - 1 for e in EXPONENTS if 2 < e <= 31)
LARGE = tuple(e for e in EXPONENTS if e > 31)

SIEVE_LIMIT = 2_000_000
SIEVE = bytearray(b"\1") * (SIEVE_LIMIT + 1)
SIEVE[:2] = b"\0\0"
for p in range(2, isqrt(SIEVE_LIMIT) + 1):
    if SIEVE[p]:
        SIEVE[p*p::p] = b"\0" * ((SIEVE_LIMIT - p*p) // p + 1)


@lru_cache(maxsize=100_000)
def possible_prime(n):
    """Every prime passes. Additional candidates can only widen the search."""
    if n <= SIEVE_LIMIT:
        return bool(SIEVE[n])
    odd_part = n - 1
    twos = (odd_part & -odd_part).bit_length() - 1
    odd_part >>= twos
    for witness in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if witness % n == 0:
            continue
        value = pow(witness, odd_part, n)
        if value in (1, n - 1):
            continue
        for _ in range(twos - 1):
            value = value * value % n
            if value == n - 1:
                break
        else:
            return False
    return True


def coordinate(p, exponent, opened=True):
    power = p**exponent
    return p, power, (p*power - 1) // (p - 1), opened


def compatible_minima(rows, radical):
    """The fixed-support gcd condition excludes some initial powers."""
    for p, power, sigma, opened in rows:
        while opened and gcd(radical, sigma) != 1:
            power *= p
            sigma = p*sigma + 1
        yield p, power, sigma, opened


def ordered_ceiling(low, slots, upper_n, upper_d):
    """Bound the next exceptional base using distinct odd bases."""
    def can_reach(q):
        lower_bases = range(q, q + 2*slots, 2)
        return upper_n * prod(lower_bases) > 2*upper_d * prod(p - 1 for p in lower_bases)

    if not can_reach(low):
        return low - 1
    if upper_n >= 2*upper_d:
        return None
    if slots <= 1:
        return (2*upper_d - 1) // (2*upper_d - upper_n)

    high = 2*low
    while can_reach(high):
        low, high = high, 2*high
    while high - low > 1:
        mid = (low + high) // 2
        if can_reach(mid):
            low = mid
        else:
            high = mid
    return low


class Audit:
    def __init__(self):
        self.stats = Counter()
        self.largest_ceiling = 0

    def visit(self, rows, next_base, slots, tail):
        self.stats["boxes"] += 1
        radical = prod(row[0] for row in rows)
        fixed_sigma = prod(row[2] for row in rows if not row[3])
        if gcd(radical, fixed_sigma) != 1:
            self.stats["fixed gcd"] += 1
            return

        rows = tuple(compatible_minima(rows, radical))
        m = prod(row[1] for row in rows)
        s = prod(row[2] for row in rows)
        deficit = 2*m - s
        if deficit <= 0:
            if slots == 0 and deficit == -2:
                raise ArithmeticError(("candidate at the minimum", rows))
            # For m = p^a*u and p prime, the excess of m*p is
            # p*(s-2*m) + sigma(u). At least one of 3 and 5 divides u.
            self.stats["nondeficient minimum"] += 1
            return

        upper_n = prod(p if opened else sigma for p, _, sigma, opened in rows)
        upper_d = prod(p - 1 if opened else power for p, power, _, opened in rows)
        exponent = LARGE[tail] if tail < len(LARGE) else 128
        scale = 1 << (exponent - 1)
        # The reciprocal Mersenne product is at least 1 - sum(2**(-j)).
        upper_n *= scale
        upper_d *= scale - 1

        # A completion containing the next prime q is a multiple of m*q.
        low = max(next_base, -((2 - s) // deficit)) | 1
        top = ordered_ceiling(low, slots, upper_n, upper_d)
        if top is not None and top < low:
            self.stats["deficient upper bound"] += 1
            return

        open_rows = [(row[0]*row[1], i) for i, row in enumerate(rows) if row[3]]
        # With one exception left, refine wide ranges before scanning primes.
        window_ready = slots > 1 or top is not None and top - low <= 1024
        if slots and top is not None and (window_ready or not open_rows):
            self.largest_ceiling = max(self.largest_ceiling, top)
            for q in range(low, top + 1, 2):
                if radical % q == 0 or fixed_sigma % q == 0 or not possible_prime(q):
                    continue
                first = 2 if q & (q + 1) == 0 else 1
                self.visit(rows + (coordinate(q, first),), q + 2, slots - 1, tail)
            return

        if open_rows:
            next_power, i = min(open_rows)
            if next_power <= scale:
                p, power, sigma, _ = rows[i]
                before, after = rows[:i], rows[i+1:]
                self.stats["power splits"] += 1
                self.visit(before + ((p, power, sigma, False),) + after, next_base, slots, tail)
                self.visit(before + ((p, p*power, p*sigma + 1, True),) + after, next_base, slots, tail)
                return

        if tail == len(LARGE):
            raise ArithmeticError(("unresolved tail", rows, next_base, slots))
        self.stats["tail splits"] += 1
        self.visit(rows, next_base, slots, tail + 1)
        q = (1 << exponent) - 1
        if all(row[0] != q for row in rows):
            self.visit(rows + (coordinate(q, 1, False),), next_base, slots, tail + 1)

    def run(self, nine):
        initial = (coordinate(3, 2) if nine else coordinate(3, 1, False), coordinate(5, 2))
        for mask in range(1 << len(SMALL)):
            factors = tuple(
                coordinate(q, 1, False) for j, q in enumerate(SMALL) if mask & (1 << j)
            )
            self.visit(initial + factors, 7, 2 if nine else 3, 0)
            if mask % 16 == 15:
                print(mask + 1, "subsets closed", self.largest_ceiling, dict(self.stats), flush=True)
        print("Complete", "9 divides n" if nine else "3 exactly divides n",
              "largest prime ceiling", self.largest_ceiling, dict(self.stats), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--nine", action="store_true")
    Audit().run(parser.parse_args().nine)
