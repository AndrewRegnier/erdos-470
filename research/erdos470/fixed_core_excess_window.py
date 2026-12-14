"""Exhaust all small positive excesses after arbitrary fresh Mersenne adjunctions."""
from itertools import product
import json
from math import prod
from pathlib import Path

from mersenne_three_once import mersenne_prime
from prime_power_smooth_excess_two import sigma_power, subsets


def valuation_two(n):
    return (n & -n).bit_length() - 1


def possible_lengths(h, s, limit):
    b = valuation_two(s)
    t = s >> b
    # For a nonempty tail the excess is twice an odd d.
    largest_d = limit // 2
    if largest_d == 0:
        return []
    cutoff = max(t * largest_d, largest_d + 1).bit_length()
    if t <= largest_d:
        absorbed = sum(a for a in range(2, t.bit_length() + 1)
                       if t % (2**a - 1) == 0 and h % (2**a - 1) != 0
                       and mersenne_prime(a))
        cutoff = max(cutoff, 2 * (b + absorbed) + 2)
    return [a for a in range(2, cutoff + 1)
            if mersenne_prime(a) and h % (2**a - 1) != 0]


def inspect(core, limit):
    h = prod(p**a for p, a in core)
    s = prod(sigma_power(p, a) for p, a in core)
    # At resonance the sole unbounded family has a perfect divisor.
    pool = possible_lengths(h, s, limit)
    for chosen in subsets(pool):
        n = h * prod(2**a - 1 for a in chosen)
        excess = (s << sum(chosen)) - 2*n
        if 0 < excess <= limit:
            yield n, excess, core + tuple((2**a - 1, 1) for a in chosen)


def represent(n, e, fs):
    divisors = sorted(prod(p**i for (p, _), i in zip(fs, indices))
                      for indices in product(*(range(a+1) for _, a in fs)))
    reached = {0: ()}
    for d in divisors:
        if d > e or d == n:
            break
        for total, subset in list(reached.items()):
            if total + d <= e:
                reached.setdefault(total + d, subset + (d,))
        if e in reached:
            return reached[e]
    raise AssertionError((n, e, fs))


def main():
    data = json.loads(Path(__file__).with_name('four_exception_pairs.json').read_text())
    cores = set()
    for item in data:
        fs = item['core'] + [[item['x'], 1], [item['q'], 1]]
        core = tuple(sorted((p, a) for p, a in fs if a != 1 or p & (p+1)))
        if len(core) == 4:
            cores.add(core)
    counts = []
    for core in sorted(cores):
        found = []
        for n, e, fs in inspect(core, 10000):
            cert = represent(n, e, fs)
            assert sum(cert) == e and len(set(cert)) == len(cert)
            assert all(0 < d < n and n % d == 0 for d in cert)
            found.append((n, e))
        counts.extend(found)
        print(core, found)
    assert all((item['n'], item['excess']) in counts for item in data if
               sum(a != 1 or bool(p & (p+1)) for p, a in
                   item['core'] + [[item['x'], 1], [item['q'], 1]]) == 4)
    print(len(cores), 'cores;', len(counts), 'certified completions')


if __name__ == '__main__':
    main()
