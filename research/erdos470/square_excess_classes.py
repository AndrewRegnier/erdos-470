"""Reduced binary quadratic forms for the small-excess prime-power sector."""

from math import gcd, isqrt


def class_numbers(limit):
    # Discriminant -8d, with 1 <= d <= limit and d odd squarefree.
    squarefree = bytearray([1]) * (limit + 1)
    for k in range(2, isqrt(limit) + 1):
        square = k * k
        squarefree[square::square] = bytes(limit // square)
    counts = [0] * (limit + 1)
    for a in range(1, isqrt(8 * limit // 3) + 1):
        for t in range(a // 2 + 1):
            b = 2 * t
            for c in range(a, (2 * limit + t * t) // a + 1):
                twice_d = a * c - t * t
                if twice_d % 4 != 2:
                    continue
                d = twice_d // 2
                if squarefree[d] and gcd(gcd(a, b), c) == 1:
                    counts[d] += 1 if b == 0 or b == a or a == c else 2
    return counts


def verify():
    limit = 100_000
    counts = class_numbers(limit)
    assert [counts[d] for d in (1, 3, 5, 17)] == [1, 2, 2, 4]
    # Seven distinct odd prime divisors already exceed the maximum e-1.
    assert 3 * 5 * 7 * 11 * 13 * 17 * 19 > limit
    largest = max(counts)
    print(f"Largest class number for odd squarefree d <= {limit}: {largest} at {counts.index(largest)}")
    minimum_cost = 3 * 176 - 2 * 6
    assert largest < 2 * minimum_cost
    print(f"Every class number is below the necessary {2 * minimum_cost}.")


if __name__ == "__main__":
    verify()
