"""Exact exclusion for primitive weird n coprime to 3 with <=6 exceptions."""

from collections import Counter
from fractions import Fraction
from math import prod

from prime_power_smooth_excess_two import mersennes, prime, sigma_power, subsets


def exact_index(p, a):
    return Fraction(sigma_power(p, a), p**a)


def supports(pool, tail):
    pool_index = tail * prod(Fraction(p + 1, p) for p in pool)
    upgrades = {
        p: Fraction(p**2, p**2 - 1) if p in pool else Fraction(p, p - 1)
        for p in range(5, 151, 2)
        if prime(p)
    }
    bases = sorted(upgrades, key=upgrades.__getitem__, reverse=True)
    outside = Fraction(151, 150)
    assert upgrades[bases[4]] >= outside
    assert pool_index * prod(upgrades[p] for p in bases[:5]) * outside < 2

    def visit(available, index, selected):
        missing = 6 - len(selected)
        if missing == 0:
            assert {5, 11, 13} <= set(selected)
            assert 7 in selected or index * Fraction(7, 8) <= 2
            yield selected
            return
        for i in range(len(available) - missing + 1):
            if index * prod(upgrades[p] for p in available[i:i + missing]) <= 2:
                break
            p = available[i]
            yield from visit(available[i + 1:], index * upgrades[p], selected + (p,))

    return list(visit(bases, pool_index, ()))


def certify_excess(n, excess, factors, exceptional):
    # Establish the factor-two spacing of the nonunit proper divisors.
    core = set(exceptional) | {7}
    assert core <= {p for p, _ in factors}
    divisors = [1]
    for p in sorted(core):
        divisors += [d * p for d in divisors]
    divisors.sort()
    assert all(b <= 2 * a for a, b in zip(divisors[1:-1], divisors[2:-1]))
    current = divisors[-1]
    remaining = sorted(p for p, a in factors for _ in range(a - (p in core)))
    for p in remaining:
        assert 25 * p <= current
        current *= p
    assert current == n

    # Obtain an actual interval from all small proper divisors.
    cutoff = 10_000
    assert n > cutoff
    seed = [1]
    for p, a in factors:
        powers = [p**i for i in range(a + 1) if p**i <= cutoff]
        seed = [d * f for d in seed for f in powers if d * f <= cutoff]
    sums = 1
    for d in seed:
        sums |= sums << d
    total = sum(seed)
    middle = total // 2
    points = [i for i in range(max(0, middle - 5), middle + 1) if sums >> i & 1]
    assert points
    center = max(points)
    # The highest zero below center and the trailing run of ones above it
    # determine the two endpoints of the consecutive interval.
    low = (~sums & ((1 << center) - 1)).bit_length()
    shifted = sums >> center
    high = center + (shifted ^ (shifted + 1)).bit_length() - 2
    assert high - low + 1 >= 2 * max(seed)
    assert low <= excess and total - high <= n


def verify():
    composite = {37: 223, 41: 13367, 43: 431, 47: 2351, 53: 6361, 59: 179951}
    for k in range(32, 61):
        if prime(k):
            q = composite[k]
            assert 1 < q < 2**k - 1 and (2**k - 1) % q == 0
    tail = Fraction(2**60, 2**60 - 1)
    pool = [p for _, p in mersennes(31) if p != 3]
    admissible = supports(pool, tail)
    counts = Counter()
    exact = {}

    def visit(core, chosen, exponents, opened, lower, upper):
        if upper <= 2:
            counts["index at most two"] += 1
            return
        if lower >= 2:
            factors = list(zip(core, exponents)) + [(q, 1) for q in chosen]
            minimum = prod(p**a for p, a in factors)
            divisor_sum = prod(sigma_power(p, a) for p, a in factors)
            if any(
                divisor_sum // sigma_power(p, a) * sigma_power(p, a - 1)
                >= 2 * (minimum // p)
                for p, a in factors
            ):
                counts["nondeficient proper divisor"] += 1
                return
            counts["exact minima"] += 1
            exact[minimum] = (divisor_sum - 2 * minimum, factors, core)
            return

        assert opened, (core, chosen, exponents, lower, upper)
        i = min(opened, key=lambda j: core[j] ** (exponents[j] + 1))
        p, a = core[i], exponents[i]
        assert a <= 16, (core, chosen, exponents, opened, lower, upper)
        fixed = tuple(j for j in opened if j != i)
        visit(core, chosen, exponents, fixed, lower, upper * (1 - Fraction(1, p ** (a + 1))))
        raised = exponents[:i] + (a + 1,) + exponents[i + 1:]
        next_lower = lower * exact_index(p, a + 1) / exact_index(p, a)
        visit(core, chosen, raised, opened, next_lower, upper)

    for core in admissible:
        minima = tuple(2 if p in pool else 1 for p in core)
        for chosen in subsets([p for p in pool if p not in core]):
            other_index = prod(Fraction(p + 1, p) for p in chosen)
            lower = other_index * prod(exact_index(p, a) for p, a in zip(core, minima))
            upper = other_index * tail * prod(Fraction(p, p - 1) for p in core)
            visit(core, chosen, minima, tuple(range(len(core))), lower, upper)

    for n, (excess, factors, core) in exact.items():
        certify_excess(n, excess, factors, core)
    print(f"admissible supports: {len(admissible):,}")
    for label, count in sorted(counts.items()):
        print(f"{label}: {count:,}")
    print(f"interval certificates: {len(exact):,}")


if __name__ == "__main__":
    verify()
