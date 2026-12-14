"""Verify the 15-core example and the finite data for its coverage rule."""

from math import gcd, isqrt, prod


ANCHOR = (3, 5, 29, 31, 43)
TAIL = (29, 31, 43, 47, 53, 59, 67, 71, 73, 79, 83, 89)
EXCESS_TERMS = (
    6259572111007339665,
    100180168653057585,
    778904285015055,
    1104828773071,
    3349376605,
    3954701,
    51465,
    335,
    5,
    43,
)
LOW = 116
GAP = 6


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def squarefree_divisors(primes):
    divisors = [1]
    for p in primes:
        divisors += [p * d for d in divisors]
    return sorted(divisors)


def subset_bits(weights):
    bits = 1
    for d in weights:
        bits |= bits << d
    return bits


def verify_example():
    support = (3, 5) + TAIL
    assert support == tuple(sorted(set(support)))
    assert all(prime(p) for p in support)
    assert 2 * 15 - (3 + 1) * (5 + 1) == 6

    target = 2 * 15 + 12
    offsets = (-2, 2, 4, 8)
    assert all(p > target or p - (15 + 12) in offsets for p in TAIL)
    k = prod(TAIL)
    assert gcd(k, prod(p + 1 for p in TAIL)) == 1

    n = prod(support)
    sigma = prod(p + 1 for p in support)
    excess = sigma - 2 * n
    assert n == 17270159454269250135735
    assert excess == 6360532292127568530 > 0
    assert all(sigma // (p + 1) < 2 * (n // p) for p in support)

    small = [d for d in squarefree_divisors(support) if d <= target]
    assert small == [1, 3, 5, 15, 29, 31]
    assert not (subset_bits(small) >> target) & 1
    assert len(set(EXCESS_TERMS)) == len(EXCESS_TERMS)
    assert all(0 < d < n and n % d == 0 for d in EXCESS_TERMS)
    assert sum(EXCESS_TERMS) == excess
    print(f"Candidate {n}, missing target {target}, represented excess {excess}")


def verify_anchor():
    anchor = prod(ANCHOR)
    proper = squarefree_divisors(ANCHOR)[:-1]
    seed = [d for d in proper if d <= 200]
    total = sum(seed)
    bits = subset_bits(seed)
    attained = [i for i in range(total + 1) if (bits >> i) & 1]
    assert total == 736
    assert all((bits >> i) & 1 for i in range(LOW, total - LOW + 1))
    assert max(b - a for a, b in zip(attained, attained[1:])) == GAP
    assert [e for e in range(6, LOW, 12) if not (bits >> e) & 1] == [42]

    for d in proper[len(seed):]:
        assert d <= total - 2 * LOW + 1
        total += d
    assert total == 433905 == prod(p + 1 for p in ANCHOR) - anchor
    width = total - 2 * LOW + 1
    assert all(p**2 * GAP <= width for p in ANCHOR)
    assert 7 * width > anchor
    print(f"Anchor {anchor}, proper central interval [{LOW}, {total - LOW}], gap {GAP}")


def verify_exclusion_patterns():
    assert (29 + 1) % 5 == (83 + 1) % 7 == (331 + 1) % 83 == 0
    assert (31**2 + 31 + 1) % 331 == (331**2 + 331 + 1) % 7 == 0
    assert all(prime(p) for p in (29, 31, 83, 331))

    support = (29, 31, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83)
    minimum_exponents = (4, 1, 1, 1, 1, 2, 2, 1, 1, 1, 4, 2)
    forbidden = 35 * prod(support)
    sums = []
    for p, a in zip(support, minimum_exponents):
        assert prime(p)
        for b in range(1, a):
            assert gcd((p ** (b + 1) - 1) // (p - 1), forbidden) > 1
        sigma = (p ** (a + 1) - 1) // (p - 1)
        assert gcd(sigma, forbidden) == 1
        sums.append(sigma)
    delta = 4 * prod(sums) - 5 * prod(p**a for p, a in zip(support, minimum_exponents))
    assert delta == 104003651747468299052214257877870929 > 7
    print(f"Twelve-prime subpattern exceeds target 7 at minimum admissible delta {delta}")


if __name__ == "__main__":
    verify_example()
    verify_anchor()
    verify_exclusion_patterns()
