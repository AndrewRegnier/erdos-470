"""Exact three-near, one-distant prime-power check at the core 1155."""
from bisect import bisect_right
from collections import Counter
from itertools import combinations
from math import gcd, isqrt, prod

CORE = 1155
SIGMA = 2304
LAYER_RADIUS_BOUND = 200_000
PRIME_BOUND = 14_385_837


def prime_sieve(limit):
    prime = bytearray(b"\1") * (limit + 1)
    prime[:2] = b"\0\0"
    for p in range(2, isqrt(limit) + 1):
        if prime[p]:
            start = p * p
            prime[start::p] = b"\0" * ((limit - start) // p + 1)
    return [p for p in range(2, limit + 1) if prime[p]]


def powers_and_sums(primes, exponents):
    powers = [p**a for p, a in zip(primes, exponents)]
    sums = [(p * w - 1) // (p - 1) for p, w in zip(primes, powers)]
    return powers, sums


def saturated_index(primes, powers, sums, free):
    upper_num = SIGMA * prod(p if i in free else sums[i] for i, p in enumerate(primes))
    upper_den = 2 * CORE * prod(p - 1 if i in free else powers[i] for i, p in enumerate(primes))
    return upper_num, upper_den


def split(stack, exponents, free, powers):
    i = min(free, key=lambda i: (powers[i], i))
    raised = list(exponents)
    raised[i] += 1
    stack.extend(((exponents, free - {i}), (tuple(raised), free)))


def verify_small_cores():
    limit = (10**8 - 1) // 105
    sigma = [0] * (limit + 1)
    for d in range(1, limit + 1):
        for u in range(d, limit + 1, d):
            sigma[u] += d
    cores = [
        105 * u
        for u in range(1, limit + 1, 2)
        if gcd(u, 105) == 1 and 35 * u - 32 * sigma[u] == 1
    ]
    assert cores == [CORE]


def verify():
    verify_small_cores()
    primes = prime_sieve(PRIME_BOUND)
    near = primes[bisect_right(primes, 1114):bisect_right(primes, 1924)]
    counts = Counter()
    minimum = None
    for p in near:
        if p >= 1540:
            break
        for tail in combinations((x for x in near if p < x <= 5 * p // 4), 2):
            triple = p, *tail
            triples = [((1, 1, 1), frozenset(range(3)))]
            while triples:
                exponents, free = triples.pop()
                powers, sums = powers_and_sums(triple, exponents)
                a = SIGMA * prod(sums) // 2
                d = CORE * prod(powers) - a
                if d <= 0:
                    counts["nondeficient triple boxes"] += 1
                    continue

                upper_num, upper_den = saturated_index(triple, powers, sums, free)
                if upper_num >= upper_den:
                    counts["triple splits"] += 1
                    split(triples, exponents, free, powers)
                    continue

                qmax = (upper_den - 1) // (upper_den - upper_num)
                assert qmax <= PRIME_BOUND
                floor = 5 * p // 4
                if qmax <= floor:
                    continue
                counts["deficient triple boxes"] += 1
                first = bisect_right(primes, floor)
                # At these lower corners the exact excess is 2*(a-d*q).
                bulk_limit = max(floor, (a - LAYER_RADIUS_BOUND // 2) // d)
                bulk = bisect_right(primes, min(qmax, bulk_limit))
                last = bisect_right(primes, qmax)
                counts["bulk completions"] += bulk - first
                for q in primes[bulk:last]:
                    support = *triple, q
                    stack = [(exponents + (1,), free | {3})]
                    while stack:
                        corner, open_coords = stack.pop()
                        corner_powers, corner_sums = powers_and_sums(support, corner)
                        excess = SIGMA * prod(corner_sums) - 2 * CORE * prod(corner_powers)
                        if excess >= 0:
                            counts["individual nondeficient corners"] += 1
                            if excess and (minimum is None or excess < minimum):
                                minimum = excess
                            assert not excess or excess >= LAYER_RADIUS_BOUND, (support, corner, excess)
                            continue
                        num, den = saturated_index(support, corner_powers, corner_sums, open_coords)
                        if num <= den:
                            counts["individual deficient leaves"] += 1
                            continue
                        counts["four-prime splits"] += 1
                        split(stack, corner, open_coords, corner_powers)

    assert counts == Counter({
        "nondeficient triple boxes": 71,
        "deficient triple boxes": 29_501,
        "bulk completions": 10_108_793,
        "triple splits": 25,
        "individual nondeficient corners": 2_930_331,
        "individual deficient leaves": 4_863_222,
        "four-prime splits": 5_588_038,
    })
    assert minimum == 112_147_602
    print(dict(counts))
    print("Minimum positive excess at the individual corners", minimum)


if __name__ == "__main__":
    verify()
