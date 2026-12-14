"""Exact arbitrary-exponent search for thirteen affine tail primes at core 15."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from itertools import islice
from math import gcd, prod
from multiprocessing import Pool

from factor_design import prime

TARGET = 7


def eligible(p):
    return (p in (29, 31) or p > 42) and prime(p)


@lru_cache(maxsize=100_000)
def next_eligible(start):
    p = start | 1
    while not eligible(p):
        p += 2
    return p


def eligible_primes(start):
    while True:
        p = next_eligible(start)
        yield p
        start = p + 2


@lru_cache(maxsize=100_000)
def saturated_suffix(start, count):
    primes = tuple(islice(eligible_primes(start), count))
    return prod(primes), prod(p - 1 for p in primes)


def first_twelve():
    def visit(prefix, start, remaining, numerator, denominator):
        if remaining == 1:
            yield prefix
            return
        for p in eligible_primes(start):
            a, b = saturated_suffix(p, remaining)
            if numerator*a <= denominator*b:
                return
            yield from visit(prefix + (p,), p + 2, remaining - 1,
                             numerator*p, denominator*(p - 1))
    yield from visit((), 29, 13, 4, 5)


def least_admissible(p, power, divisor_sum, forbidden):
    while gcd(divisor_sum, forbidden) != 1:
        power *= p
        divisor_sum = p*divisor_sum + 1
    return power, divisor_sum


def exact_power(power, p, minimum):
    if power < minimum:
        return False
    while power % p == 0:
        power //= p
    return power == 1


def finish_prime(A, B, lower, prefix):
    """When the old exponents are fixed, at most two final equations remain."""
    D = B - A
    assert D > 0 and A > TARGET
    p, remainder = divmod(A - TARGET, D)
    if not remainder and p >= lower and eligible(p):
        raise AssertionError(('exact final prime', prefix, p))

    p = A//D + 1
    coefficient = B - D*p
    if p < lower or coefficient <= 0:
        return
    power, remainder = divmod(A + TARGET*(p - 1), coefficient)
    if not remainder and eligible(p) and exact_power(power, p, p*p):
        raise AssertionError(('exact final prime power', prefix, p, power))


def finish_exponent(A, B, index, factors):
    """Solve for the only open exponent in a fixed support."""
    p, power, divisor_sum, _ = factors[index]
    a, b = A//divisor_sum, B//power
    coefficient = a*p - b*(p - 1)
    if coefficient > 0:
        candidate, remainder = divmod(a + TARGET*(p - 1), coefficient)
        if not remainder and exact_power(candidate, p, power):
            raise AssertionError(('exact last exponent', factors, p, candidate))


def scan_prefix(prefix):
    counts = Counter()
    kernel = prod(prefix)
    forbidden = 35 * kernel
    factors = tuple((p, *least_admissible(p, p, p + 1, forbidden), True) for p in prefix)

    def visit(factors, remaining, lower, forbidden, A, B, U, V, opened):
        counts['boxes'] += 1
        if A >= B:
            if not remaining and A - B == TARGET:
                raise AssertionError(('exact exponent vector', factors))
            counts['lower endpoint'] += 1
            return

        if remaining:
            if not opened:
                counts['last prime equations'] += 1
                finish_prime(A, B, lower, factors)
                return
            first = next_eligible(lower)
            if U*first <= V*(first - 1):
                counts['upper endpoint'] += 1
                return
            if U < V:
                D = B - A
                bottom = next_eligible(max(lower, (A - TARGET + D - 1)//D))
                top = (V - 1)//(V - U)
                if bottom > top:
                    counts['empty last prime interval'] += 1
                    return
                if next_eligible(bottom + 2) > top:
                    counts['single prime intervals'] += 1
                    new_forbidden = forbidden*bottom
                    normalized = []
                    new_A, new_B = A, B
                    for p, power, divisor_sum, is_open in factors:
                        if divisor_sum % bottom == 0:
                            if not is_open:
                                return
                            raised, new_sum = least_admissible(p, power, divisor_sum, new_forbidden)
                            new_A = (new_A//divisor_sum)*new_sum
                            new_B = (new_B//power)*raised
                            power, divisor_sum = raised, new_sum
                        normalized.append((p, power, divisor_sum, is_open))
                    power, divisor_sum = least_admissible(bottom, bottom, bottom + 1, new_forbidden)
                    visit(tuple(normalized) + ((bottom, power, divisor_sum, True),),
                          False, bottom + 2, new_forbidden, new_A*divisor_sum, new_B*power,
                          U*bottom, V*(bottom - 1), opened + 1)
                    return
        elif U <= V:
            counts['upper endpoint'] += 1
            return
        elif opened == 1:
            counts['last exponent equations'] += 1
            index = next(i for i, factor in enumerate(factors) if factor[3])
            finish_exponent(A, B, index, factors)
            return

        assert opened
        _, index = min(
            (p*power, i) for i, (p, power, _, is_open) in enumerate(factors) if is_open
        )
        p, power, divisor_sum, _ = factors[index]
        fixed = factors[:index] + ((p, power, divisor_sum, False),) + factors[index + 1:]
        visit(fixed, remaining, lower, forbidden, A, B,
              U//p*divisor_sum, V//(p - 1)*power, opened - 1)

        raised, new_sum = least_admissible(p, p*power, p*divisor_sum + 1, forbidden)
        increased = factors[:index] + ((p, raised, new_sum, True),) + factors[index + 1:]
        visit(increased, remaining, lower, forbidden, A//divisor_sum*new_sum, B//power*raised,
              U, V, opened)

    visit(factors, True, prefix[-1] + 2, forbidden,
          4*prod(s for _, _, s, _ in factors), 5*prod(w for _, w, _, _ in factors),
          4*kernel, 5*prod(p - 1 for p in prefix), 12)
    return counts


def check_other_shifts():
    first_eleven = tuple(islice(eligible_primes(29), 11))
    assert 4*prod(first_eleven) < 5*prod(p - 1 for p in first_eleven)
    first_24 = tuple(islice((p for p in range(37, 150, 2)
                            if (p in (37, 41, 43, 47) or p > 54) and prime(p)), 13))
    later = tuple(islice((p for p in range(49, 150, 2) if prime(p)), 13))
    for primes in (first_24, later):
        assert len(primes) == 13 and 4*prod(primes) < 5*prod(p - 1 for p in primes)


def run(jobs):
    check_other_shifts()
    prefixes = list(first_twelve())
    assert len(prefixes) == 15_206
    counts = Counter()

    def collect(results):
        for index, result in enumerate(results, 1):
            counts.update(result)
            if index % 1000 == 0:
                print('progress', index, dict(counts), flush=True)

    if jobs == 1:
        collect(map(scan_prefix, prefixes))
    else:
        with Pool(jobs) as pool:
            collect(pool.imap_unordered(scan_prefix, prefixes, chunksize=4))
    print('complete', len(prefixes), dict(counts), 'zero hits', flush=True)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--jobs', type=int, default=1)
    args = parser.parse_args()
    assert args.jobs >= 1
    run(args.jobs)
