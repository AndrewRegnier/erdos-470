"""Exhaust deficient Propagate208 seeds coprime to 6 through 10^11."""
from collections import Counter
from math import gcd, isqrt

assert __debug__
BOUND = 10**11
PRIMES = [p for p in range(5, 5000, 2)
          if all(p % d for d in range(3, isqrt(p) + 1, 2))]


def candidates(m=1, s=1, start=0, factors=()):
    if s >= 2*m:  # index cannot decrease
        return
    # The jump from 1 to the least prime forces G >= 4.
    # Thus 50(2m-s) <= s is necessary.
    if 100*m <= 51*s:
        yield m, s, factors
    for j in range(start, len(PRIMES)):
        # Pack smallest available primes once to bound the number
        # of distinct new factors. Saturate each to bound the index.
        cost, num, den = m, s, m
        for k in range(j, len(PRIMES)):
            q = PRIMES[k]
            if cost*q > BOUND:
                break
            cost *= q
            num *= q
            den *= q-1
        else:
            raise AssertionError("extend prime table for packing")
        if cost == m or 51*num < 100*den:
            return  # also excludes every larger starting prime
        p = PRIMES[j]
        a, power, sigma = 1, p, 1+p
        while m*power <= BOUND:
            yield from candidates(m*power, s*sigma, j+1, factors+((p, a),))
            a += 1
            power *= p
            sigma += power
    raise AssertionError("extend prime table for enumeration")


def verify(m, s, factors):
    ds = [1]
    for p, a in factors:
        ds = [d*p**i for d in ds for i in range(a+1)]
    ds.sort()
    assert sum(ds) == s and ds.pop() == m and ds[:2] == [1, 5]
    bits, total = 1, 0
    for d in ds:
        # Adding d to sums with endpoints 0,total preserves spacing
        # at most 4 whenever d-total <= 4.
        assert d <= total+4
        if total < 500:
            bits |= bits << d
            total += d
            # Symmetry gives coverage up to total-L.
            L = (~bits & ((1 << (total//2+1))-1)).bit_length()
            prefix = d, total
        else:
            assert d <= total-2*L+1  # translated windows touch
            total += d
    h = gcd(2*m, s)
    assert total == s-m >= 2*L and h >= max(L, 4)
    assert 0 < 2*m-s and 50*(2*m-s+2*L) <= s and 192*L*L <= m
    return L, h, prefix


rows = sorted(candidates())
counts = Counter()
squarefree = False
for i, (m, s, factors) in enumerate(rows):
    L, h, prefix = verify(m, s, factors)
    counts[L] += 1
    if i == 0 or (not squarefree and all(a == 1 for p, a in factors)):
        print("first" if i == 0 else "first squarefree", m, factors)
        print("S", s, "D", 2*m-s, "G", 4, "L", L, "h", h,
              "prefix last,total", prefix, "slack", s-50*(2*m-s+2*L))
        squarefree |= all(a == 1 for p, a in factors)
print("bound", BOUND, "verified", len(rows), "by L", sorted(counts.items()))
