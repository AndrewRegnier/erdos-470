"""Check squarefree excess-two candidates with at most 26 prime factors."""
from math import gcd, prod, isqrt
from collections import Counter
from functools import lru_cache
from flint import fmpz
P = 3000
primes = [p for p in range(3, P, 2) if fmpz(p).is_prime()]
bad = [sum((1 << j for (j, q) in enumerate(primes) if j > i and (q + 1) % p == 0)) for (i, p) in enumerate(primes)]
st = Counter()

def tail_check(R, r, prev, m, s, fs):
    if R <= 1 or gcd(R, m) != 1:
        return
    fac = fmpz(R).factor()
    if len(fac) != r or any((a != 1 or p <= prev for (p, a) in fac)):
        return
    extra = tuple((int(p) for (p, a) in fac))
    if s * prod((p + 1 for p in extra)) == 2 * (m * R + 1):
        raise AssertionError(('witness', fs, extra, m * R))

@lru_cache(maxsize=None)
def sieve_base(cap):
    flags = bytearray(b'\x01') * (cap + 1)
    for p in range(2, isqrt(cap) + 1):
        if flags[p]:
            first = p * p
            flags[first::p] = bytes((cap - first) // p + 1)
    return tuple(p for p in range(3, cap + 1, 2) if flags[p])

def tail_primes(lo, hi, fs):
    """Yield the odd primes in the interval that avoid all prefix conflicts."""
    lo |= 1
    base = sieve_base((isqrt(hi) // 1000 + 1) * 1000)
    segment_size = 1 << 18
    for start in range(lo, hi + 1, 2 * segment_size):
        count = min(segment_size, (hi - start) // 2 + 1)
        stop = start + 2 * (count - 1)
        flags = bytearray(b'\x01') * count
        for p in base:
            if p * p > stop:
                break
            first = max(p * p, ((start + p - 1) // p) * p)
            if first % 2 == 0:
                first += p
            idx = (first - start) // 2
            if idx < count:
                flags[idx::p] = bytes((count - 1 - idx) // p + 1)
        for p in fs:
            # The index solves start + 2*idx = -1 modulo p.
            idx = ((p - 1 - start) * ((p + 1) // 2)) % p
            if idx < count:
                flags[idx::p] = bytes((count - 1 - idx) // p + 1)
        for idx, bit in enumerate(flags):
            if bit:
                yield start + 2 * idx

def visit(m, s, r, mask, prev, fs, product_floor=0):
    st['nodes'] += 1
    if st['nodes'] % 1000000 == 0:
        print('progress', st, fs, flush=True)
    if s >= 2 * m:
        return
    if r == 1:
        (q, rem) = divmod(s - 2, 2 * m - s)
        if rem == 0 and q > prev and fmpz(q).is_prime():
            raise AssertionError(('witness', fs, q, m * q))
        return
    if r == 2 and s > 1:
        lo = max(prev + 1, s // (2 * m - s) + 1)
        if mask:
            lo = max(lo, primes[(mask & -mask).bit_length() - 1])
        else:
            lo = max(lo, P)
        D = 2 * m - s
        hi = (4 * m - 1) // D - 1
        lo |= 1
        if hi < lo:
            return
        if product_floor and all(
            z * (s * (z + 1) - 2) < product_floor * (D * z - s)
            for z in (lo, hi)
        ):
            st['prefix residue exclusions'] += 1
            return
        bound = max((z * (s * (z + 1) - 2) // (D * z - s) for z in (lo, hi)))
        modulus = s << (r - 1)
        residue = -pow(m, -1, modulus) % modulus
        if bound < residue:
            st['convex exclusions'] += 1
            return
        if bound // modulus < 16:
            st['pair products'] += 1
            for R in range(residue, bound + 1, modulus):
                (tot, rem) = divmod(D * R + 2 - s, s)
                disc = tot * tot - 4 * R
                if rem or disc < 0:
                    continue
                z = isqrt(disc)
                if z * z != disc or (tot - z) % 2:
                    continue
                (p, q) = ((tot - z) // 2, (tot + z) // 2)
                if prev < p < q and fmpz(p).is_prime() and fmpz(q).is_prime():
                    assert s * (p + 1) * (q + 1) == 2 * (m * R + 1)
                    raise AssertionError(('witness', fs, p, q, m * R))
            return
    M = m
    S = s
    U = 1
    bits = mask
    lower = max(P, prev + 1)
    for j in range(r):
        if bits:
            bit = bits & -bits
            bits -= bit
            p = primes[bit.bit_length() - 1]
        else:
            p = lower
        if S < 2 * M:
            cap = (2 * (r - j) * M - 1) // (2 * M - S) - 1
            if cap < p:
                return
            if U:
                U *= cap
        else:
            U = 0
        M *= p
        S *= p + 1
    if S <= 2 * M:
        return
    if U and s > 1:
        modulus = s << (r - 1)
        residue = -pow(m, -1, modulus) % modulus
        if residue > U:
            st['residue exclusion'] += 1
            return
        if U.bit_length() <= 125 and U // modulus < 12:
            st['unique tails'] += 1
            for R in range(residue, U + 1, modulus):
                tail_check(R, r, prev, m, s, fs)
            return
    if mask:
        bit = mask & -mask
        i = bit.bit_length() - 1
        p = primes[i]
        mask -= bit
        visit(m * p, s * (p + 1), r - 1, mask & ~bad[i], p, fs + (p,))
        visit(m, s, r, mask, prev, fs)
        return
    D = 2 * m - s
    lower = max(lower, s // D + 1)
    cap = (2 * r * m - 1) // D - 1
    if cap < lower:
        return
    if cap - lower > 10 ** 9:
        raise RuntimeError(('open range', fs, r, cap))
    st['max scanned cap'] = max(st['max scanned cap'], cap)
    modulus = s << (r - 1)
    parent_residue = -pow(m, -1, modulus) % modulus
    if cap - lower > 10000:
        candidates = tail_primes(lower, cap, fs)
    else:
        candidates = (p for p in range(lower | 1, cap + 1, 2)
                      if fmpz(p).is_prime() and gcd(m, p + 1) == 1)
    for p in candidates:
        product_floor = (parent_residue + p - 1) // p
        visit(m * p, s * (p + 1), r - 1, 0, p, fs + (p,), product_floor)

def check(k):
    mask = (1 << len(primes)) - 1
    visit(1, 1, k, mask ^ 1, 3, ())
    if k % 2 == 0:
        visit(3, 4, k - 1, (mask ^ 1) & ~bad[0], 3, (3,))
    print(k, st)
if __name__ == '__main__':
    for k in range(2, 27):
        st.clear()
        check(k)
