"""Enumerate the odd primitive abundant n with v_3(n)=1, 5|n and omega(n)<=5."""

from argparse import ArgumentParser
from bisect import bisect_right
from dataclasses import dataclass, replace
from functools import cache
from itertools import accumulate
from math import isqrt, prod


@dataclass(frozen=True)
class Factor:
    prime: int
    power: int
    sigma: int
    open: bool


@dataclass(frozen=True)
class State:
    least: int
    remaining: int
    factors: tuple[Factor, ...]


@cache
def prime(n):
    return n == 2 or (
        n > 2 and n % 2 == 1 and all(n % d for d in range(3, isqrt(n) + 1, 2))
    )


def divisors(factors):
    ds = [1]
    for factor in factors:
        old = ds[:]
        power = factor.power
        while power > 1:
            ds.extend(d * power for d in old)
            power //= factor.prime
    return sorted(ds)


def subset(ds, target):
    sums = list(accumulate(ds, initial=0))
    if target < 0 or target > sums[-1]:
        return None
    small = min(target, sums[-1] - target)

    @cache
    def search(end, left):
        if left == 0:
            return ()
        end = bisect_right(ds, left, hi=end)
        if sums[end] < left:
            return None
        if sums[end] == left:
            return tuple(ds[:end])
        weight = ds[end - 1]
        included = search(end - 1, left - weight)
        if included is not None:
            return (weight,) + included
        return search(end - 1, left)

    result = search(len(ds), small)
    if result is not None and small != target:
        chosen = set(result)
        return tuple(d for d in ds if d not in chosen)
    return result


def excess_witness(factors, excess):
    for i, factor in enumerate(factors):
        others = factors[:i] + factors[i + 1 :]
        ds = divisors(others)
        extras = [0, factor.prime] + [factor.prime * f.prime for f in others]
        for extra in extras:
            result = subset(ds, excess - extra)
            if result is not None:
                return tuple(sorted(result + ((extra,) if extra else ())))
    raise AssertionError((factors, excess))


def visit(state):
    p, r, factors = state.least, state.remaining, state.factors
    m = prod(f.power for f in factors)
    sigma = prod(f.sigma for f in factors)
    if sigma >= 2 * m:
        if (
            r == 0
            and sigma > 2 * m
            and all(
                sigma // f.sigma * (f.sigma - f.power) < 2 * (m // f.prime)
                for f in factors
            )
        ):
            return [], (m, sigma, factors)
        return [], None

    new = range(p, p + 2 * r, 2)
    numerator = prod(f.prime if f.open else f.sigma for f in factors) * prod(new)
    denominator = prod(
        f.prime - 1 if f.open else f.power for f in factors
    ) * prod(q - 1 for q in new)
    if numerator <= 2 * denominator:
        return [], None

    cursor = min(
        ((f.prime * f.power, i) for i, f in enumerate(factors) if f.open),
        default=None,
    )
    if cursor is not None and (r == 0 or cursor[0] < p):
        power, i = cursor
        f = factors[i]
        fixed = replace(f, open=False)
        raised = replace(f, power=power, sigma=f.sigma + power)
        return [
            replace(state, factors=factors[:i] + (fixed,) + factors[i + 1 :]),
            replace(state, factors=factors[:i] + (raised,) + factors[i + 1 :]),
        ], None

    assert r > 0
    children = [replace(state, least=p + 2)]
    if prime(p):
        children.append(State(p + 2, r - 1, factors + (Factor(p, p, p + 1, True),)))
    return children, None


def certify(remaining, fuel):
    pending = [State(7, remaining, (Factor(3, 3, 4, False), Factor(5, 5, 6, True)))]
    checked = {}
    visited = 0
    while pending:
        assert visited < fuel, pending[-1]
        children, candidate = visit(pending.pop())
        pending.extend(children)
        visited += 1
        if candidate is None:
            continue
        n, sigma, factors = candidate
        witness = excess_witness(factors, sigma - 2 * n)
        assert (
            len(witness) == len(set(witness))
            and all(0 < d < n and n % d == 0 for d in witness)
            and sum(witness) == sigma - 2 * n
        ), (n, sigma, witness)
        assert n not in checked, n
        checked[n] = witness
    return visited, checked


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--lean", action="store_true", help="print Lean witness rows")
    args = parser.parse_args()
    expected_nodes = [1, 1, 63, 8034]
    expected_cases = [0, 0, 13, 1511]
    rows = {}
    for r, (nodes, cases) in enumerate(zip(expected_nodes, expected_cases)):
        visited, checked = certify(r, nodes)
        assert (visited, len(checked)) == (nodes, cases)
        rows.update(checked)
        if not args.lean:
            print(
                f"{r + 2} primes, {visited} nodes, {len(checked)} cases, "
                f"largest {max(checked, default=0)}, "
                f"longest witness {max(map(len, checked.values()), default=0)}"
            )
    if args.lean:
        for n, witness in sorted(rows.items()):
            print(f"  ({n}, {list(witness)}),")


if __name__ == "__main__":
    main()
