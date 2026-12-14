"""Certify an abundancy bound for Pell indices supported on at most 26 primes."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, lcm, prod

from twin_few_index import odd_rank, prime_support, primes_through
from twin_forced_index import EDGES

PRIME_CUTOFF = 10_000_000
RANK_CUTOFF = 79_000
SUPPORT_LIMIT = 26
SCALE = 10**9
RANK_CAP = Fraction(36, 10**6)
LOG_LIMIT = Fraction(33, 50)


def log_interval(z, terms=12):
    """Bound log((1+z)/(1-z)) by its positive series and a geometric tail."""
    lower = 2 * sum(z**(2*k + 1)/(2*k + 1) for k in range(terms))
    upper = lower + 2 * z**(2*terms + 1)/((2*terms + 1)*(1 - z*z))
    return lower, upper


def log_upper(number):
    exponent = number.bit_length() - 1
    power = 2**exponent
    _, log_two = log_interval(Fraction(1, 3))
    _, log_reduced = log_interval(Fraction(number - power, number + power))
    return Fraction(ceil_scaled(exponent * log_two + log_reduced), SCALE)


def ceil_scaled(value):
    return -(-value.numerator * SCALE // value.denominator)


def certify_rank_caps():
    for residue in (1, 3, 5, 7, 9, 11):
        entries = []
        for index in range(1, 25):
            for sign in (-1, 1):
                prime_residue = 2*index*residue + sign
                frobenius_sign = 1 if prime_residue % 8 in (1, 7) else -1
                if prime_residue % 12 in (1, 11) and sign == frobenius_sign:
                    entries.append(index)
        assert entries == sorted(set(entries))
        assert all(index >= 2*i + 1 for i, index in enumerate(entries))
        assert all(right - left >= 4 for left, right in zip(entries, entries[2:]))

    alpha_upper = Fraction(63, 20)
    assert alpha_upper**2 > 5 and (alpha_upper**2 - 5)**2 > 24
    assert alpha_upper**14 < PRIME_CUTOFF
    assert alpha_upper**8 < 2*RANK_CUTOFF - 1
    assert 3 * log_interval(Fraction(1, 3))[0] > 2
    assert log_upper(RANK_CUTOFF)/(4*(RANK_CUTOFF - 1)) < RANK_CAP

    # The only possible interior minimum of (5/6)t - log(1+t²)
    # occurs at (6 + sqrt(11))/5.
    lower, upper = Fraction(186, 100), Fraction(187, 100)
    assert 0 < 5*lower - 6 and (5*lower - 6)**2 < 11 < (5*upper - 6)**2
    _, log_high = log_interval(upper**2/(2 + upper**2))
    assert Fraction(5, 6)*lower > log_high

    assert Fraction(100, 14*PRIME_CUTOFF) < RANK_CAP
    remainder = RANK_CAP - Fraction(2, PRIME_CUTOFF)
    assert remainder > 0
    assert remainder**2 > Fraction(5, 6)**2 * Fraction(50, 2793*PRIME_CUTOFF)
    assert log_interval(Fraction(47, 147), terms=3)[0] > LOG_LIMIT


def small_prime_weights(primes):
    weights = Counter()
    for prime in primes:
        if prime % 12 not in (1, 11):
            continue
        rank = odd_rank(prime, primes)
        if rank <= 1 or rank % 7 == 0:
            continue
        support = prime_support(rank, primes)
        if len(support) <= SUPPORT_LIMIT:
            weights[support] += (SCALE + prime - 2)//(prime - 1)
    return weights


def small_prime_bound(weights, required, forbidden):
    grouped = Counter()
    for support, weight in weights.items():
        if forbidden.isdisjoint(support):
            free_support = tuple(prime for prime in support if prime not in required)
            grouped[free_support] += weight

    groups_by_size = [[] for _ in range(SUPPORT_LIMIT - len(required) + 1)]
    for free_support, weight in grouped.items():
        if len(free_support) < len(groups_by_size):
            groups_by_size[len(free_support)].append(weight)
    free_count = SUPPORT_LIMIT - len(required)
    total = sum(
        sum(sorted(group, reverse=True)[:comb(free_count, size)])
        for size, group in enumerate(groups_by_size)
    )
    return Fraction(total, SCALE)


def low_rank_rows(bases, log_bounds, index=0, rank=1, logarithm=0):
    if index == len(bases):
        yield rank, logarithm
        return
    while rank <= RANK_CUTOFF:
        yield from low_rank_rows(bases, log_bounds, index + 1, rank, logarithm)
        rank *= bases[index]
        logarithm += log_bounds[index]


def large_prime_bound(bases):
    log_bounds = tuple(log_upper(prime) for prime in bases)
    geometric = prod(Fraction(prime, prime - 1) for prime in bases)
    geometric *= sum(log/(prime - 1) for prime, log in zip(bases, log_bounds))
    rows = 0
    for rank, logarithm in low_rank_rows(bases, log_bounds):
        if rank > 1:
            geometric -= logarithm / rank
            rows += 1
    return rows * RANK_CAP + geometric * Fraction(RANK_CUTOFF, 4*(RANK_CUTOFF - 1))


def required_primes(seed, primes):
    forced = prod(seed)
    while True:
        extended = lcm(forced, *(prime**power for rank, prime, _, power in EDGES
                                if forced % rank == 0))
        if extended == forced:
            return set(prime_support(forced, primes))
        forced = extended


def certify():
    certify_rank_caps()
    primes = primes_through(PRIME_CUTOFF)
    weights = small_prime_weights(primes)
    for has_three, has_five, has_eleven in product((False, True), repeat=3):
        if has_three and not has_eleven:
            continue
        flags = {3: has_three, 5: has_five, 11: has_eleven}
        required = required_primes((prime for prime, present in flags.items() if present), primes)
        forbidden = {2, 7} | {prime for prime, present in flags.items() if not present}
        if not required.isdisjoint(forbidden) or len(required) > SUPPORT_LIMIT:
            continue
        excluded = required | forbidden
        first_free = [prime for prime in primes[:SUPPORT_LIMIT + len(excluded)]
                      if prime not in excluded][:SUPPORT_LIMIT - len(required)]
        bases = sorted(required | set(first_free))
        assert len(bases) == SUPPORT_LIMIT
        small = small_prime_bound(weights, required, forbidden)
        large = large_prime_bound(bases)
        total = small + large
        assert total < LOG_LIMIT
        print(f"Presence of 3, 5, 11: {tuple(map(int, flags.values()))}"
              f" | small: {float(small):.9f}"
              f" | large: {float(large):.9f}"
              f" | total: {float(total):.9f}")


if __name__ == "__main__":
    certify()
