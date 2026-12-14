"""Classify primitive abundant n coprime to 6 through 10^11. Packing from seeds210."""
from collections import Counter
from math import gcd, isqrt

assert __debug__
BOUND = 10**11
PRIMES = [p for p in range(5, 5000, 2)
          if all(p % d for d in range(3, isqrt(p) + 1, 2))]


def candidates(m=1, s=1, start=0, factors=()):
    if s >= 2*m:  # index cannot decrease
        if s > 2*m:
            yield m, s, factors
        return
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
        if cost == m or num < 2*den:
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


def classify(n, s, fs):
    # The index increases strictly under divisibility.
    for p, a in fs:
        t = sum(p**i for i in range(a+1))
        m, u = n//p, s//t*(t-p**a)
        if u >= 2*m:
            return 'nonprimitive'
    for p, a in fs:
        t = sum(p**i for i in range(a+1))
        m, u = n//p, s//t*(t-p**a)
        if 100*m <= 51*u:
            verify(m, u, tuple((q,b-(p==q)) for q,b in fs if q!=p or b>1))
            return 'seed'
    return 'seedless'


counts = Counter()
for n,s,fs in sorted(candidates()):
    kind = classify(n,s,fs)
    counts[kind] += 1
    if kind == 'seedless':
        print(n, fs, 'E',s-2*n)
        ds = [1]
        for p,a in fs:
            ds = [d*p**i for d in ds for i in range(a+1)]
        target = s-2*n
        # Find one subset by descending backtracking.
        ds.sort(reverse=True)
        def solve(i, t):
            if t == 0:
                return []
            for j in range(i,len(ds)):
                if ds[j]<=t:
                    rest = solve(j+1,t-ds[j])
                    if rest is not None:
                        return [ds[j]]+rest
        chosen = solve(1,target)
        assert sum(chosen)==target and len(set(chosen))==len(chosen)
        assert all(n%d==0 and d<n for d in chosen)
        print('excess certificate',chosen)
print(BOUND, sorted(counts.items()))
