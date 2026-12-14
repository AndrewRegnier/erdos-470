"""Replay the seven-prime sectors containing all of 3, 5, and 7."""

from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
from math import gcd, isqrt, prod
from pathlib import Path

from balanced_four_small import verify as verify_small_anchor
from seven_anchor_315 import verify as verify_315
from seven_distinct import read_checkpoint, source_digests, write_checkpoint
from seven_tail_gaps import scan
from six_distinct import is_prime, next_prime, stats, tree
from two_prime_powers import prime as exact_prime, stabilized_tail


EXCESSES = (2, 14)


def prime_power(p, a, free):
    return p, (p ** (a + 1) - 1) // (p - 1), p ** a, free


def seven_valuation():
    factors = (prime_power(3, 1, False), prime_power(5, 1, False), prime_power(7, 2, True))
    stats.clear()
    pending = tree(13, 4, factors, two_prime_scan=scan, skip_anchors=False,
                   all_parity_moduli=True)
    assert not pending and stats == {'nodes': 456, 'palette': 204, 'parity': 3}
    print('v3=v5=1, v7>=2', dict(stats), 'open 0', flush=True)


def core_digit_seeds():
    for b, c in ((1, 1), (2, 1), (3, 1), (2, 2), (3, 2), (4, 2)):
        m = 3 * 5 ** b * 7 ** c
        weights = [p * 5 ** j * 7 ** k
                   for p, j, k in product((1, 3), range(b + 1), range(c + 1))
                   if p * 5 ** j * 7 ** k < m]
        total = sum(weights)
        bits = 1
        for d in weights:
            bits |= bits << d
        holes = {2, 14, 17, total - 2, total - 14, total - 17}
        assert bits == (1 << (total + 1)) - 1 - sum(1 << h for h in holes)


@lru_cache(maxsize=32768)
def prefix_measures(primes, powers, free):
    m = 3 * prod(powers)
    sums = [(q * w - 1) // (q - 1) for q, w in zip(primes, powers)]
    deficiency = 2 * m - 4 * prod(sums)
    upper_num = 4 * prod(q if i in free else sums[i] for i, q in enumerate(primes))
    upper_den = 3 * prod(q - 1 if i in free else powers[i] for i, q in enumerate(primes))
    return m, deficiency, upper_num, upper_den


def split_power(stack, primes, powers, free):
    assert free, (primes, powers)
    i = min(free, key=lambda j: primes[j] * powers[j])
    raised = list(powers)
    raised[i] *= primes[i]
    stack.append((powers, free - {i}))
    stack.append((tuple(raised), free))


def first_layer_deficiency():
    boxes = 0
    second_bound = 0
    for p in range(19, 132, 2):
        if not is_prime(p):
            continue
        primes = (5, 7, p)
        stack = [((25, 7, p), frozenset(range(3)))]
        while stack:
            powers, free = stack.pop()
            boxes += 1
            m, deficiency, num, den = prefix_measures(primes, powers, free)
            if deficiency <= 0:
                continue
            if m * (2 * den - num) >= 18 * den:
                second_bound = max(second_bound, 6 * den // (2 * den - num))
                continue
            split_power(stack, primes, powers, free)
    assert (boxes, second_bound) == (45, 3888)
    print('first layer deficiency bound', boxes, 'boxes, second prime at most', second_bound, flush=True)
    return second_bound


def target_deficiency_two(primes, powers, free):
    stack = [(powers, free)]
    boxes = 0
    while stack:
        powers, free = stack.pop()
        boxes += 1
        m, deficiency, num, den = prefix_measures(primes, powers, free)
        if deficiency <= 0 or m * (2 * den - num) > 2 * den:
            continue
        assert free, (primes, powers, deficiency)
        split_power(stack, primes, powers, free)
    return boxes


def third_layer_deficiency(primes, powers, free, counts):
    stack = [(powers, free)]
    while stack:
        powers, free = stack.pop()
        counts['quotient boxes'] += 1
        m, deficiency, num, den = prefix_measures(primes, powers, free)
        if deficiency <= 0:
            continue
        assert deficiency > 2
        if num >= 2 * den:
            split_power(stack, primes, powers, free)
            continue
        lo = max(47, primes[-1] + 1, 2 * m // deficiency)
        hi = 2 * den // (2 * den - num)
        if hi < lo:
            continue
        if free and hi - lo > 24:
            split_power(stack, primes, powers, free)
            continue
        if not free:
            assert hi == 2 * m // deficiency
            residue = 2 * m - deficiency * hi
            if residue and (deficiency - 2) % residue == 0 and is_prime(hi):
                target = (deficiency - 2) // residue
                geometric = 1
                while geometric < target:
                    geometric = hi * geometric + 1
                assert geometric != target, (primes, powers, hi)
            continue
        for q in range(lo | 1, hi + 1, 2):
            if is_prime(q):
                counts['third prime tests'] += 1
                counts['completion boxes'] += target_deficiency_two((*primes, q), (*powers, q), free | {4})


def last_width_failures(second_bound):
    primes = [p for p in range(19, second_bound + 1, 2) if is_prime(p)]
    supports = [(5, 7, p, q) for p, q in combinations(primes, 2) if p <= 131]
    assert len(supports) == 12950
    free = frozenset(range(4))
    boxes = sum(target_deficiency_two(support, (25, 7, *support[2:]), free) for support in supports)
    assert boxes == 27726
    counts = Counter()
    for support in supports:
        third_layer_deficiency(support, (25, 7, *support[2:]), free, counts)
    assert counts == {'quotient boxes': 93110, 'third prime tests': 35417, 'completion boxes': 221367}
    print('no deficiency-two width failures', boxes, 'second layer boxes', dict(counts), flush=True)


@lru_cache(maxsize=100000)
def next_allowed_power(p, w):
    w *= p
    geometric = (p * w - 1) // (p - 1)
    while gcd(geometric, 15) != 1:
        w *= p
        geometric += w
    return w


def split_allowed(stack, state):
    start, left, primes, powers, free = state
    i = min(free, key=lambda j: next_allowed_power(primes[j], powers[j]))
    raised = list(powers)
    raised[i] = next_allowed_power(primes[i], powers[i])
    stack.append((start, left, primes, tuple(raised), free))
    stack.append((start, left, primes, powers, free - {i}))


def exact_last(m, sigma, lower, targets):
    deficiency = 2 * m - sigma
    for excess in targets:
        q, remainder = divmod(sigma - excess, deficiency)
        assert remainder or q < lower or not exact_prime(q), (m, q, excess)
    q, residue = divmod(2 * m, deficiency)
    if q < lower or residue == 0:
        return
    for excess in targets:
        power, remainder = divmod(sigma + excess * (q - 1), residue)
        if remainder or power < q * q:
            continue
        while power % q == 0:
            power //= q
        assert power != 1 or not exact_prime(q), (m, q, excess)


@lru_cache(maxsize=64)
def sieve_primes(limit):
    return [p for p in range(3, limit + 1, 2) if is_prime(p)]


def prime_interval(lo, hi):
    lo |= 1
    if hi - lo < 1000:
        yield from (p for p in range(lo, hi + 1, 2) if exact_prime(p))
        return
    bases = sieve_primes((isqrt(hi) // 1000 + 1) * 1000)
    width = 1 << 18
    for start in range(lo, hi + 1, 2 * width):
        count = min(width, (hi - start) // 2 + 1)
        sieve = bytearray(b'\1') * count
        for p in bases:
            first = max(p * p, ((start + p - 1) // p) * p)
            if first % 2 == 0:
                first += p
            offset = (first - start) // 2
            if offset < count:
                sieve[offset::p] = bytes((count - 1 - offset) // p + 1)
        yield from (start + 2 * i for i, flag in enumerate(sieve) if flag)


def exact_last_two(m, sigma, lower, targets, counts):
    deficiency = 2 * m - sigma
    upper = (2 * m + isqrt(2 * m * sigma)) // deficiency
    for p in prime_interval(max(lower, sigma // deficiency + 1), upper):
        counts['fixed two-tail prime tests'] += 1
        power = next_allowed_power(p, 1)
        h = deficiency * p - 2 * m
        assert h != 0
        while True:
            base = m * power
            base_sum = sigma * ((p * power - 1) // (p - 1))
            delta = 2 * base - base_sum
            if delta <= 0:
                break
            if h > 0:
                corner = (sigma * p + h - 1) // h
                if corner <= p:
                    break
                if base_sum - max(targets) > (corner - 1) * delta:
                    stabilized_tail(m, sigma, p, power, corner, targets, counts)
                    break
            exact_last(base, base_sum, p + 2, targets)
            power = next_allowed_power(p, power)


def exact_small_excesses(second_bound, first_primes=None, *, original_order=False):
    available = [p for p in range(19, second_bound + 1, 2) if is_prime(p)]
    counts = Counter()
    previous = None
    for p1, p2 in combinations(available, 2):
        if p1 > 131:
            break
        if first_primes is not None and p1 not in first_primes:
            continue
        if p1 != previous and previous is not None:
            print('exact excesses through first prime', previous, dict(counts), flush=True)
        previous = p1
        counts['two-prime supports'] += 1
        if counts['two-prime supports'] % 100 == 0:
            print('exact excess progress', (p1, p2), dict(counts), flush=True)
        primes = (5, 7, p1, p2)
        powers = (25, 7, next_allowed_power(p1, 1), next_allowed_power(p2, 1))
        stack = [(max(47, p2 + 2), 2, primes, powers, frozenset(range(4)))]
        while stack:
            start, left, primes, powers, free = state = stack.pop()
            counts['exact excess boxes'] += 1
            m, deficiency, num, den = prefix_measures(primes, powers, free)
            sigma = 2 * m - deficiency
            if deficiency <= 0:
                if left == 0:
                    assert -deficiency not in EXCESSES, (primes, powers)
                    # Raising any exponent adds at least the divisor sum of its coprime part.
                    assert all(sigma // ((primes[i] * powers[i] - 1) // (primes[i] - 1)) > 14
                               for i in free)
                continue
            fixed_sum = 4 * prod((primes[i] * powers[i] - 1) // (primes[i] - 1)
                                for i in range(len(primes)) if i not in free)
            divisor = gcd(m, fixed_sum)
            if divisor not in (1, 7):
                continue
            targets = EXCESSES if divisor == 1 else (14,)
            if not left:
                if num > 2 * den:
                    split_allowed(stack, state)
                continue
            if not free:
                if left == 1:
                    exact_last(m, sigma, start, targets)
                else:
                    exact_last_two(m, sigma, start, targets, counts)
                continue
            if num >= 2 * den:
                split_allowed(stack, state)
                continue
            if left == 1:
                assert deficiency >= 6
                lo = max(start, 2 * m // deficiency - 4)
                hi = 2 * den // (2 * den - num)
                if lo > hi:
                    continue
                if hi - lo > 24:
                    split_allowed(stack, state)
                    continue
                for q in prime_interval(lo, hi):
                    stack.append((q + 2, 0, (*primes, q), (*powers, next_allowed_power(q, 1)),
                                  free | {len(primes)}))
                continue
            lo = max(start, sigma // deficiency + 1) | 1
            hi = (4 * den - 1) // (2 * den - num)
            if lo > hi:
                continue
            if not original_order and max(next_allowed_power(primes[i], powers[i]) for i in free) <= hi:
                split_allowed(stack, (lo, left, primes, powers, free))
                continue
            if min(next_allowed_power(primes[i], powers[i]) for i in free) < lo:
                split_allowed(stack, state)
                continue
            p = lo if is_prime(lo) else next_prime(lo)
            if p <= hi:
                stack.append((p + 2, left, primes, powers, free))
                stack.append((p + 2, 1, (*primes, p), (*powers, next_allowed_power(p, 1)),
                              free | {len(primes)}))
    print('exact excesses 2 and 14 excluded', dict(counts), 'first primes', first_primes, flush=True)


def five_valuation(checkpoint_path):
    # At p=13 or 17 the proper divisor 525*p is already abundant.
    assert all(992 * (p + 1) > 2 * 525 * p for p in (13, 17))
    far_minima = (137, 139, 149, 151)
    assert [p for p in range(137, 152, 2) if is_prime(p)] == list(far_minima)
    assert 35 * prod(far_minima) < 36 * prod(p - 1 for p in far_minima)
    factors = (prime_power(3, 1, False), prime_power(5, 2, True), prime_power(7, 1, True))
    small = [p for p in range(19, 47, 2) if is_prime(p)]
    assert small == [19, 23, 29, 31, 37, 41, 43]
    # At most two of the four new primes can be below 47, by cutoff 43.
    initial = [(47, 4 - k, factors + tuple(prime_power(p, 1, True) for p in ps))
               for k in (0, 1, 2) for ps in combinations(small, k)]
    assert len(initial) == 29
    stats.clear()
    pending = list(reversed(initial))
    metadata = {'sector': 'fifth-largest-7-v5', 'sources': source_digests()}
    metadata['sources']['fifth_largest7'] = sha256(Path(__file__).read_bytes()).hexdigest()
    if checkpoint_path and checkpoint_path.exists():
        pending = read_checkpoint(checkpoint_path, metadata)

    def progress(stack):
        if checkpoint_path:
            write_checkpoint(checkpoint_path, metadata, stack)
        print('v3=1, v5>=2 progress', dict(stats), 'pending', len(stack), flush=True)

    pending = tree(47, 4, factors, pending=pending, two_prime_scan=scan,
                   skip_anchors=False, all_parity_moduli=True, checkpoint=progress,
                   checkpoint_every=250000)
    assert not pending
    if checkpoint_path:
        write_checkpoint(checkpoint_path, metadata, pending)
    print('v3=1, v5>=2', dict(stats), 'open 0', flush=True)


def verify(checkpoint_path=None, first_primes=None, *, original_order=False):
    verify_small_anchor(105)
    verify_315()
    seven_valuation()
    core_digit_seeds()
    bound = first_layer_deficiency()
    last_width_failures(bound)
    if checkpoint_path:
        five_valuation(checkpoint_path)
    else:
        exact_small_excesses(bound, first_primes, original_order=original_order)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--checkpoint', type=Path, help='use the general sector search with a resumable stack')
    mode.add_argument('--first-prime', type=int, nargs='+', help='run only these exact-excess shards')
    parser.add_argument('--original-order', action='store_true', help='use the completed exact-excess ordering')
    args = parser.parse_args()
    if args.first_prime and any(not (19 <= p <= 131 and is_prime(p)) for p in args.first_prime):
        parser.error('each first prime must be prime and between 19 and 131')
    if args.checkpoint and args.original_order:
        parser.error('--original-order applies to the exact-excess replay')
    verify(args.checkpoint, set(args.first_prime) if args.first_prime else None,
           original_order=args.original_order)
