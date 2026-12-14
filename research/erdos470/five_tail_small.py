"""Five fresh prime powers at 1155 when the first pair of scales is too far apart.

The support enumeration uses saturated indices and the power boxes use exact
finite indices at their lower corners. Pseudoperfectness at a corner covers
its multiples. No exponent cutoff is applied.
"""

from bisect import bisect_right
from collections import Counter
from itertools import count
from math import isqrt, prod

from smooth_odd import digit_interval_represents


CORE_FACTORS = ((3, 1), (5, 1), (7, 1), (11, 1))
M = 1155
SIGMA = 2304
W = M - 42
EXAMPLE = (1117, 2237, 2239, 2243, 2251)
EXAMPLE_DIVISORS = (
    4861527701899715, 189410170203885, 308531300495, 106028853,
    1290135, 236355, 16755, 1155, 231, 11,
)


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def next_prime(lower):
    return next(p for p in count(lower | 1, 2) if prime(p))


def last_bound(num, den):
    # Saturating the final factor gives num*q > den*(q-1).
    assert num < den
    return (den - 1) // (den - num)


def supports():
    first_limit = M + 42
    far_floor = first_limit + W + 2
    # Every saturated prime factor decreases as its prime grows.
    assert SIGMA * first_limit * far_floor ** 4 < 2 * M * (first_limit - 1) * (far_floor - 1) ** 4

    smallest = [next_prime(M - 40)]
    smallest.append(next_prime(smallest[0] + W + 2))
    for _ in range(2):
        smallest.append(next_prime(smallest[-1] + 2))
    assert smallest == [1117, 2237, 2239, 2243]
    bound = last_bound(SIGMA * prod(smallest), 2 * M * prod(p - 1 for p in smallest))
    assert bound == 2737
    primes = [p for p in range(M - 40, bound + 1, 2) if prime(p)]

    def extend(prefix, start, num, den):
        remaining = 5 - len(prefix)
        if remaining == 1:
            stop = bisect_right(primes, last_bound(num, den))
            for p in primes[start:stop]:
                yield (*prefix, p)
            return
        for i in range(start, len(primes) - remaining + 1):
            least_tail = primes[i:i + remaining]
            if num * prod(least_tail) <= den * prod(p - 1 for p in least_tail):
                break
            p = least_tail[0]
            yield from extend((*prefix, p), i + 1, num * p, den * (p - 1))

    for p in primes:
        if p >= first_limit:
            break
        start = bisect_right(primes, p + W + 1)
        yield from extend((p,), start, SIGMA * p, 2 * M * (p - 1))


def verify_boxes(ps, stats):
    stack = [((1,) * 5, ps, frozenset(range(5)))]
    while stack:
        exponents, powers, free = stack.pop()
        stats['boxes'] += 1
        sums = [(p * power - 1) // (p - 1) for p, power in zip(ps, powers)]
        n = M * prod(powers)
        excess = SIGMA * prod(sums) - 2 * n
        if excess >= 0:
            stats['nondeficient minima'] += 1
            if excess == 0:
                stats['perfect minima'] += 1
                continue
            fs = CORE_FACTORS + tuple(zip(ps, exponents))
            assert excess < n
            assert digit_interval_represents(fs, n, excess), (ps, exponents, excess)
            stats['digit certificates'] += 1
            continue

        num = SIGMA * prod(p if i in free else sums[i] for i, p in enumerate(ps))
        den = 2 * M * prod(p - 1 if i in free else powers[i] for i, p in enumerate(ps))
        if num <= den:
            stats['deficient boxes'] += 1
            continue
        # On an infinite path the free set would stabilize and every free
        # power would grow. The minimum index would then cross two because
        # its saturated limit is strictly greater than two on that path.
        i = min(free, key=lambda j: ps[j] * powers[j])
        raised = list(exponents)
        raised[i] += 1
        raised_powers = list(powers)
        raised_powers[i] *= ps[i]
        stack.append((exponents, powers, free - {i}))
        stack.append((tuple(raised), tuple(raised_powers), free))


def verify_example():
    assert all(map(prime, EXAMPLE)) and EXAMPLE[0] >= M - 40
    assert EXAMPLE[1] > EXAMPLE[0] + W + 1
    n = M * prod(EXAMPLE)
    excess = SIGMA * prod(p + 1 for p in EXAMPLE) - 2 * n
    assert excess == 5051246510977590
    assert len(set(EXAMPLE_DIVISORS)) == len(EXAMPLE_DIVISORS)
    assert all(0 < d < n and n % d == 0 for d in EXAMPLE_DIVISORS)
    assert sum(EXAMPLE_DIVISORS) == excess
    print('example', EXAMPLE, 'n', n, 'excess', excess, 'proper divisors', EXAMPLE_DIVISORS)


def verify():
    assert prod(p ** a for p, a in CORE_FACTORS) == M
    assert prod(p + 1 for p, _ in CORE_FACTORS) == SIGMA == 2 * M - 6
    stats = Counter()
    for ps in supports():
        stats['supports'] += 1
        verify_boxes(ps, stats)
    assert stats == {
        'supports': 56852, 'boxes': 119790, 'nondeficient minima': 70283,
        'digit certificates': 70283, 'deficient boxes': 18038,
    }
    print(dict(stats), 'open 0')
    verify_example()


if __name__ == '__main__':
    verify()
