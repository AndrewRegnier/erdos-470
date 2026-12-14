"""Exact four-tail coverage at 105 and two-far coverage at 1155, with no exponent cap."""

from bisect import bisect_left, bisect_right
from collections import Counter
from itertools import count
from math import gcd, prod

from anchor105_equation import prime
from smooth_odd import digit_interval_represents


CORES = {
    105: ((3, 1), (5, 1), (7, 1)),
    1155: ((3, 1), (5, 1), (7, 1), (11, 1)),
}


def next_prime(lower, m):
    return next(p for p in count(lower | 1, 2) if gcd(p, m) == 1 and prime(p))


def supports(m, sigma, first, third):
    p = next_prime(first, m)
    q = next_prime(p + 2, m)
    r = next_prime(max(q + 2, third), m)
    smallest = (p, q, r)
    # Saturation decreases in each prime. The smallest triple bounds the
    # index of every triple, regardless of which exponent is free.
    den = m * prod(p - 1 for p in smallest)
    delta = 2 * den - sigma * prod(smallest)
    assert delta > 0
    # The finite last factor has index strictly below Q/(Q-1), so even
    # perfection requires delta * Q < 2 * den.
    bound = (2 * den - 1) // delta
    if m == 105:
        assert smallest == (31, 37, 41) and bound == 211
        # In particular the two-far subcase is already deficient.
        far_minima = (31, 37, 89, 97)
        assert sigma * prod(far_minima) < 2 * m * prod(p - 1 for p in far_minima)
    else:
        assert smallest == (1117, 1123, 2203) and bound == 2776
    eligible = [p for p in range(first | 1, bound + 1, 2) if gcd(p, m) == 1 and prime(p)]
    first_far = bisect_left(eligible, third)
    for i, p in enumerate(eligible[:-3]):
        if p * (2 * m - sigma) >= 8 * m:
            break
        for j in range(i + 1, len(eligible) - 2):
            q = eligible[j]
            start = max(j + 1, first_far)
            if start >= len(eligible) - 1:
                break
            for k in range(start, len(eligible) - 1):
                r = eligible[k]
                den = m * (p - 1) * (q - 1) * (r - 1)
                delta = 2 * den - sigma * p * q * r
                assert delta > 0
                end = bisect_right(eligible, (2 * den - 1) // delta)
                if end <= k + 1:
                    break
                for last in eligible[k + 1:end]:
                    yield p, q, r, last
            else:
                continue
            if k == start:
                # Even the two smallest remaining primes could not reach 2.
                # Increasing the second prime gives no larger upper bound.
                break


def verify(m):
    core = CORES[m]
    sigma = prod(p + 1 for p, _ in core)
    assert sigma == sum(d for d in range(1, m + 1) if m % d == 0)
    first = 31 if m == 105 else m - 40
    third = first if m == 105 else 2 * m - 122
    stats = Counter()
    open_endpoints = []

    def visit(ps, powers, free):
        stats["boxes"] += 1
        sums = [(p * power - 1) // (p - 1) for p, power in zip(ps, powers)]
        n = m * prod(powers)
        total = sigma * prod(sums)
        if total >= 2 * n:
            stats["nondeficient minima"] += 1
            excess = total - 2 * n
            if excess == 0:
                stats["perfect minima"] += 1
                return
            factors = core + tuple((p, exponent(p, power)) for p, power in zip(ps, powers))
            if digit_interval_represents(factors, n, excess):
                stats["interval certificates"] += 1
                return
            open_endpoints.append((ps, powers, n, excess))
            return

        upper_num = sigma * prod(p if i in free else sums[i] for i, p in enumerate(ps))
        upper_den = m * prod(p - 1 if i in free else powers[i] for i, p in enumerate(ps))
        if upper_num <= 2 * upper_den:
            stats["deficient boxes"] += 1
            return
        i = min(free, key=lambda j: ps[j] * powers[j])
        visit(ps, powers, free - {i})
        raised = list(powers)
        raised[i] *= ps[i]
        visit(ps, tuple(raised), free)

    for ps in supports(m, sigma, first, third):
        stats["supports"] += 1
        if m == 1155:
            assert ps[0] <= 1171 and 2 * ps[-1] > 3 * ps[0]
        visit(ps, ps, set(range(4)))
    assert stats["supports"] == {105: 146, 1155: 14240}[m]
    print("core", m, dict(stats), "open", len(open_endpoints))
    assert not open_endpoints, open_endpoints[:3]


def exponent(p, power):
    a = 0
    while power > 1:
        power //= p
        a += 1
    return a


if __name__ == "__main__":
    for core in CORES:
        verify(core)
