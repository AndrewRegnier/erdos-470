"""Exhaust the first saturable tail rank for each excess-198 palette of 105."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from itertools import islice
from math import prod
from multiprocessing import Pool

from factor_design import prime
from fifteen_thirteen import exact_power, least_admissible
from rough_105_palette import misses

EXCESS = 198
TARGET = 33
OBSTACLE = 3 * 5 * 7 * 11
PALETTES = (
    (79, 181),
    (97, 103, 107, 109, 113, 181),
    (101, 103, 107, 109, 113, 181),
)


def verify_palettes():
    assert misses(1, EXCESS)
    eligible = tuple(p for p in range(11, EXCESS, 2) if prime(p) and misses(p, EXCESS))
    assert all(3*p > EXCESS and p*p > EXCESS for p in eligible)
    assert all(p*q > EXCESS for p in eligible for q in eligible)
    for mask in range(1 << len(eligible)):
        support = {p for i, p in enumerate(eligible) if (mask >> i) & 1}
        assert misses(prod(support), EXCESS) == any(support.issubset(palette) for palette in PALETTES)


def prime_stream(palette, start):
    for p in palette:
        if p >= start:
            yield p
    p = max(start, EXCESS + 1) | 1
    while True:
        if prime(p):
            yield p
        p += 2


@lru_cache(maxsize=100_000)
def saturated_suffix(palette, start, count):
    ps = tuple(islice(prime_stream(palette, start), count))
    return prod(ps), prod(p - 1 for p in ps)


def first_rank(palette):
    rank = 1
    while True:
        n, d = saturated_suffix(palette, 11, rank)
        if 32*n > 35*d:
            return rank
        # The preceding rank must be strictly deficient for finite enumeration.
        assert 32*n < 35*d
        rank += 1


def supports(palette, rank):
    def visit(prefix, start, remaining, upper_num, upper_den):
        if remaining == 0:
            yield prefix
            return
        for p in prime_stream(palette, start):
            a, b = saturated_suffix(palette, p, remaining)
            if upper_num*a <= upper_den*b:
                return
            yield from visit(prefix + (p,), p + 2, remaining - 1,
                             upper_num*p, upper_den*(p - 1))
    yield from visit((), 11, rank, 32, 35)


def scan_support(ps):
    counts = Counter(supports=1)
    forbidden = OBSTACLE*prod(ps)
    factors = [least_admissible(p, p, p + 1, forbidden) for p in ps]
    floor_num = 32*prod(s for _, s in factors)
    floor_den = 35*prod(w for w, _ in factors)
    upper_num = 32*prod(ps)
    upper_den = 35*prod(p - 1 for p in ps)

    def witness():
        k = prod(w for w, _ in factors)
        divisor_sum = prod(s for _, s in factors)
        assert 32*divisor_sum == 35*k + TARGET and misses(k, EXCESS)
        raise RuntimeError(('odd weird witness', 105*k, ps, tuple(w for w, _ in factors)))

    def visit(A, B, U, V, opened):
        counts['boxes'] += 1
        gap = U - V
        if gap <= 0:
            counts['upper exclusions'] += 1
            return
        # Unsaturating only the p coordinate already requires p*w*gap > U.
        # Raise every lower endpoint before checking the lower ratio.
        cutoff = U//gap
        raised = []
        try:
            for i in opened:
                p = ps[i]
                w, s = factors[i]
                if p*w > cutoff:
                    continue
                raised.append((i, w, s))
                minimum = cutoff//p
                power, divisor_sum = w, s
                while power <= minimum:
                    power *= p
                    divisor_sum = p*divisor_sum + 1
                power, divisor_sum = least_admissible(p, power, divisor_sum, forbidden)
                factors[i] = power, divisor_sum
                A = A//s*divisor_sum
                B = B//w*power

            if A >= B:
                counts['lower exclusions'] += 1
                if A - B == TARGET:
                    witness()
                return

            i = min(opened, key=lambda j: ps[j]*factors[j][0])
            p = ps[i]
            w, s = factors[i]
            if len(opened) == 1:
                counts['last exponent equations'] += 1
                a, b = A//s, B//w
                coefficient = a*p - b*(p - 1)
                assert coefficient > 0
                power, rem = divmod(a + TARGET*(p - 1), coefficient)
                if not rem and exact_power(power, p, w):
                    factors[i] = power, (p*power - 1)//(p - 1)
                    witness()
                return

            visit(A, B, U//p*s, V//(p - 1)*w, tuple(j for j in opened if j != i))
            power, divisor_sum = least_admissible(p, p*w, p*s + 1, forbidden)
            factors[i] = power, divisor_sum
            try:
                visit(A//s*divisor_sum, B//w*power, U, V, opened)
            finally:
                factors[i] = w, s
        finally:
            for i, w, s in raised:
                factors[i] = w, s

    visit(floor_num, floor_den, upper_num, upper_den, tuple(range(len(ps))))
    return counts


def run(index, jobs):
    palette = PALETTES[index - 1]
    rank = first_rank(palette)
    source = supports(palette, rank)
    counts = Counter()
    by_small_support = Counter()

    def collect(results):
        for small_support, count in results:
            counts.update(count)
            by_small_support[small_support] += count['supports']
            if counts['supports'] % 5000 == 0:
                print('progress', index, rank, dict(counts), flush=True)

    if jobs == 1:
        collect(map(scan, source))
    else:
        with Pool(jobs) as pool:
            collect(pool.imap_unordered(scan, source, chunksize=32))
    print('complete', index, palette, 'rank', rank, dict(counts),
          'small supports', dict(sorted(by_small_support.items())), 'zero hits', flush=True)


def scan(ps):
    return tuple(p for p in ps if p <= EXCESS), scan_support(ps)


if __name__ == '__main__':
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('palettes', nargs='*', type=int, choices=(1, 2, 3))
    cli.add_argument('--jobs', type=int, default=1)
    args = cli.parse_args()
    assert args.jobs >= 1
    verify_palettes()
    for index in args.palettes or (1, 2, 3):
        run(index, args.jobs)
