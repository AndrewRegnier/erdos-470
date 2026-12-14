"""Sufficient proper-divisor coverage for boxes with one arbitrary final prime.

F contains frozen (prime, exponent) pairs; slots contains (prime, minimum
exponent, prime**minimum exponent) triples, as in symbolic_last_prime.py.
The final prime must be fresh and distinct from every listed prime.  A True
result certifies pseudoperfectness whenever a completion is nondeficient.
False means only that this bounded search found no certificate.
"""
from itertools import combinations
from math import gcd, isqrt, prod


def proper_box(F, slots, budget=100000):
    """Return whether the stated whole-box sufficient condition is certified."""
    if budget < 1:
        return False
    fixed = tuple(F)
    opened = tuple(slots)
    try:
        factors = fixed + tuple((p, a) for p, a, _ in opened)
        primes = [p for p, _ in factors]
        if (len(set(primes)) != len(primes) or
            any(p < 3 or p % 2 == 0 or a < 0 or
                any(p % d == 0 for d in range(3, isqrt(p)+1, 2))
                for p, a in factors) or
            any(a < 1 or w != p**a for p, a, w in opened)):
            return False
    except (TypeError, ValueError):
        return False
    # A frozen factor with exponent zero contributes no divisor to the core.
    fixed = tuple((p, a) for p, a in fixed if a)
    for size in range(len(fixed), 0, -1):
        for chosen in combinations(fixed, size):
            f = prod(p**a for p, a in chosen)
            if f > budget:
                continue
            ds = [1]
            for p, a in chosen:
                ds = [d*p**e for d in ds for e in range(a+1)]
            s = sum(ds)
            t = s-f
            common = gcd(f, s)
            if common <= 1:
                continue
            # Any divisor of the common gcd can be the normalization.
            gs = [g for g in range(3, common+1, 2) if common % g == 0]
            bits = 1
            for d in ds:
                if d < f:
                    bits |= bits << d
            used = {p for p, _ in chosen}
            remaining = [p for p, a in factors if a and p not in used]
            for g in reversed(gs):
                H, M = t//g, f//g
                if (all((bits >> x) & 1 for x in range(0, t+1, g)) and
                    all(p <= H+1 and M <= p*H for p in remaining)):
                    return True
    return False
