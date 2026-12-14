"""Certify a reciprocal bound for Pell indices supported on at most three primes."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import factorial, isqrt, prod

RANK_CUTOFF = 10_000
PRIME_CUTOFF = 1_000_000
SCALE = 10**9
BASE_PRIMES = (3, 5, 7)
LOG_BOUNDS = (Fraction(6, 5), Fraction(5, 3), Fraction(2))


def primes_through(limit):
    flags = bytearray(b'\x01') * (limit + 1)
    flags[:2] = b'\x00\x00'
    for prime in range(2, isqrt(limit) + 1):
        if flags[prime]:
            flags[prime*prime::prime] = bytes(1 + (limit - prime*prime)//prime)
    return [prime for prime in range(2, limit + 1) if flags[prime]]


def prime_support(number, primes):
    support = []
    for prime in primes:
        if prime*prime > number:
            break
        if number % prime == 0:
            support.append(prime)
            while number % prime == 0:
                number //= prime
    if number > 1:
        support.append(number)
    return tuple(support)


def beta_power(exponent, prime):
    """Compute (5 + 2*t)**exponent with t**2=6 in characteristic prime."""
    left, right = 1, 0
    base_left, base_right = 5, 2
    while exponent:
        if exponent % 2:
            left, right = (
                (left*base_left + 6*right*base_right) % prime,
                (left*base_right + right*base_left) % prime,
            )
        base_left, base_right = (
            (base_left*base_left + 6*base_right*base_right) % prime,
            (2*base_left*base_right) % prime,
        )
        exponent //= 2
    return left, right


def odd_rank(prime, primes):
    order = prime - (1 if prime % 8 in (1, 7) else -1)
    while order % 2 == 0:
        order //= 2
    if beta_power(order, prime) != (1, 0):
        return 0

    for factor in prime_support(order, primes):
        while order % factor == 0 and beta_power(order//factor, prime) == (1, 0):
            order //= factor
    return order


def small_prime_bound():
    primes = primes_through(PRIME_CUTOFF)
    totals = Counter()
    for prime in primes:
        if prime % 12 not in (1, 11):
            continue
        rank = odd_rank(prime, primes)
        if not 1 < rank <= RANK_CUTOFF:
            continue
        support = prime_support(rank, primes)
        if len(support) <= 3:
            totals[support] += (SCALE + prime - 2)//(prime - 1)

    cumulative = 0
    for size, allowed in ((1, 3), (2, 3), (3, 1)):
        ordered = sorted(
            (weight for support, weight in totals.items() if len(support) == size),
            reverse=True,
        )
        cumulative += sum(ordered[:allowed])
    return Fraction(cumulative, SCALE)


def powers_through(prime, limit):
    powers = [1]
    while powers[-1] <= limit//prime:
        powers.append(prime * powers[-1])
    return powers


def rank_bounds():
    # The two sums use all exponent rows in 3**i * 5**j * 7**k, including zero exponents.
    tail_sum = prod(Fraction(prime, prime - 1) for prime in BASE_PRIMES)
    tail_sum *= 1 + sum(bound/(prime - 1) for prime, bound in zip(BASE_PRIMES, LOG_BOUNDS))
    small_ranks = 0
    powers = [powers_through(prime, RANK_CUTOFF) for prime in BASE_PRIMES]
    for exponents in product(*(range(len(row)) for row in powers)):
        minimum_rank = prod(row[e] for row, e in zip(powers, exponents))
        if minimum_rank > RANK_CUTOFF:
            continue
        tail_sum -= (1 + sum(e*c for e, c in zip(exponents, LOG_BOUNDS))) / minimum_rank
        small_ranks += 1

    nonzero_small_ranks = small_ranks - 1
    large_prime_bound = Fraction(nonzero_small_ranks * RANK_CUTOFF, 10 * PRIME_CUTOFF)
    large_rank_bound = tail_sum * Fraction(RANK_CUTOFF, RANK_CUTOFF - 1)
    large_rank_bound += Fraction(11 * nonzero_small_ranks, RANK_CUTOFF - 1)
    return nonzero_small_ranks, large_prime_bound, large_rank_bound


def certify():
    # Rational exponential lower bounds justify the logarithm bounds in rank_bounds.
    for base, log_bound in zip(BASE_PRIMES + (10,), LOG_BOUNDS + (Fraction(5, 2),)):
        assert sum(log_bound**k/factorial(k) for k in range(6)) > base
    assert Fraction(16, 5)**10 < PRIME_CUTOFF

    small = small_prime_bound()
    rows, large_prime, large_rank = rank_bounds()
    assert rows == 72
    assert small < Fraction(7, 25)
    assert large_prime == Fraction(9, 125)
    assert large_rank < Fraction(107, 1000)
    assert small + large_prime + large_rank < Fraction(1, 2)
    print(f"Small-prime reciprocal bound: {small} ({float(small):.9f})")
    print(f"Large-prime, low-rank bound across {rows} rows: {large_prime}")
    print(f"High-rank geometric bound: {float(large_rank):.9f}")


if __name__ == "__main__":
    certify()
