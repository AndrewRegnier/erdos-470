"""Decide whether one prime's finite or infinite divisor layers can represent one."""

from argparse import ArgumentParser
from collections import Counter
from math import gcd

from carry_layers import subset_mask
from factor_design import divisors, prime
from flint import fmpz


def classify_profile(m, p):
    """Return finite and infinite representability for the reciprocal target one."""
    if m < 1 or not prime(p) or gcd(m, p) != 1:
        raise ValueError("need a positive cofactor and a coprime prime")
    ds = sorted(divisors(m))
    sigma = sum(ds)
    proper = subset_mask(ds[:-1])
    full = proper | (proper << m)
    if (proper >> m) & 1:
        return True, True
    cap = sigma // (p - 1)
    starts = {c for c in range(1, min(m, cap) + 1) if (proper >> (m - c)) & 1}

    def successors(c):
        for b in range(max(0, p * c - sigma), min(cap, p * c) + 1):
            if (full >> (p * c - b)) & 1:
                yield b

    # Zero is both a finite completion and a loop. Other reachable cycles
    # give infinite completions. Use a stack to avoid recursion limits.
    edges = {}
    incoming = {}
    pending = set(starts)
    while pending:
        c = pending.pop()
        edges[c] = set(successors(c))
        if 0 in edges[c]:
            return True, True
        for b in edges[c]:
            incoming.setdefault(b, set()).add(c)
            if b not in edges:
                pending.add(b)

    # Delete sinks until only vertices admitting infinite paths remain.
    sinks = {c for c, children in edges.items() if not children}
    while sinks:
        c = sinks.pop()
        del edges[c]
        for b in incoming.get(c, ()):
            edges[b].remove(c)
            if not edges[b]:
                sinks.add(b)
    return False, bool(edges)


def verify_ternary_range():
    counts = Counter()
    covers_by_growth = 0
    for m in range(1, 20_001, 2):
        if m % 3 == 0:
            continue
        ds = sorted(divisors(m))
        if 3 * sum(ds) <= 4 * m:
            continue
        ds_set = set(ds)
        for d in ds[1:]:
            if d + 2 not in ds_set:
                continue
            seed = {1, d, d + 2}
            total = sum(seed)
            for weight in ds:
                if weight in seed:
                    continue
                if weight >= 3 * total:
                    break
                total += weight
            else:
                covers_by_growth += 1
                break
        for a in range(8):
            n = m * 3**a
            weights = (d * 3**j for j in range(a + 1) for d in ds if d * 3**j < n)
            if (subset_mask(weights) >> n) & 1:
                counts[a] += 1
                break
        else:
            raise AssertionError(f"no finite completion found for {m}")
    assert sorted(counts.items()) == list(enumerate((35, 102, 123, 15, 8, 1, 1), 1))
    assert covers_by_growth == 131
    print("First exponents through 7:", sorted(counts.items()))
    print("Cofactors satisfying the ternary growth criterion:", covers_by_growth)


def verify_first_ternary_crossings(bound, below_top_from=None, primitive_below_top=False):
    counts = Counter()
    nonprimitive_misses = 0
    largest = None
    for m in range(1, bound + 1, 2):
        if m % 3 == 0:
            continue
        ds = divisors(m)
        sigma = sum(ds)
        slope = 3 * sigma - 4 * m
        if slope <= 0:
            continue
        exponent, power = 0, 1
        while slope * power <= sigma:
            exponent, power = exponent + 1, 3 * power
        if below_top_from is not None and exponent < below_top_from:
            continue
        n = m * power
        excess = (slope * power - sigma) // 2
        mask = (1 << (excess + 1)) - 1
        bits = 1
        use_top_layer = below_top_from is None
        for level in range(exponent + int(use_top_layer)):
            scale = 3**level
            for d in ds:
                weight = d * scale
                if weight < n and weight <= excess:
                    bits = (bits | (bits << weight)) & mask
                    if bits >> excess:
                        break
            if bits >> excess:
                break
        if not bits >> excess:
            if primitive_below_top and any(sum(divisors(n // int(p))) >= 2 * (n // int(p))
                                           for p, _ in fmpz(m).factor()):
                nonprimitive_misses += 1
                continue
            raise AssertionError(f"unrepresented excess at m={m}, a={exponent}, n={n}, e={excess}")
        counts[exponent] += 1
        largest = max(largest or (0,), (n, m, exponent, excess))
    print(f"Odd 3-free cofactors through {bound}: {sum(counts.values())} crossings")
    print("First abundance exponents:", sorted(counts.items()))
    if below_top_from is not None:
        print(f"Checked with the top layer omitted for exponents ≥ {below_top_from}.")
    if primitive_below_top:
        print(f"Below-top misses with a nondeficient proper divisor: {nonprimitive_misses}")
    print("Largest (n, m, exponent, excess):", largest)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("cofactor", type=int, nargs="?")
    parser.add_argument("prime", type=int, nargs="?")
    parser.add_argument("--verify-ternary-range", action="store_true")
    parser.add_argument("--first-ternary-through", type=int)
    parser.add_argument("--below-top-from", type=int)
    parser.add_argument("--primitive-below-top", action="store_true")
    args = parser.parse_args()
    if args.primitive_below_top and args.below_top_from is None:
        parser.error("--primitive-below-top requires --below-top-from")
    if args.first_ternary_through is not None:
        verify_first_ternary_crossings(args.first_ternary_through, args.below_top_from,
                                       args.primitive_below_top)
    elif args.below_top_from is not None:
        parser.error("--below-top-from requires --first-ternary-through")
    elif args.verify_ternary_range:
        verify_ternary_range()
    elif args.cofactor is None or args.prime is None:
        parser.error("supply a cofactor and prime or use --verify-ternary-range")
    else:
        finite, infinite = classify_profile(args.cofactor, args.prime)
        print(f"Finite completion: {finite}. Infinite completion: {infinite}.")
