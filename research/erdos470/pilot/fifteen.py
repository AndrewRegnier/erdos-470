"""All-excess square multiples of 15. Use python-flint with assertions enabled."""
from math import gcd, isqrt, prod
from flint import fmpz
from collections import Counter
from functools import lru_cache
assert __debug__
X = 10 ** 60

@lru_cache(100000)
def prime(p):
    return bool(fmpz(p).is_prime())

@lru_cache(100000)
def after(p):
    assert p % 2 == 1
    p += 2
    while not prime(p):
        p += 2
    return p

def div(f):
    d = [1]
    for (p, a) in f.items():
        d = [x * p ** i for x in d for i in range(a + 1)]
    return sorted(d)

# Measure the central interval and test the scaled lists for prime exponent increases.
def check(a, b, p):
    f = {3: a, 5: b, p: 1}
    ds = div(f)
    n = ds.pop()
    B = 1
    T = 0
    G = 0
    for i in ds:
        B |= B << i
        G = max(G, i - T)
        T += i
    H = (1 << T // 2 + 1) - 1 & ~B
    c = H.bit_length()
    W = T - 2 * c + 1
    for q in f:
        if q == 3 and a == 2:
            continue
        if q == 5 and b == 2:
            continue
        total = 0
        for z in sorted([n] + [i * q ** (f[q] + 1) for i in div({t: v for (t, v) in f.items() if t != q})[:-1]]):
            assert z <= W + total, (a, b, p, q, z, W, total)
            total += z
        assert 3 * total >= n * q
    assert 100 * W >= 77 * n and G <= 2, (a, b, p, c, G, W / n)
    return [i for i in range(33, c, 2) if H >> i & 1]

def seeds():
    bset = 1
    for d in div({3: 2, 5: 2, 7: 2})[:-1]:
        bset |= bset << d
    assert bset >> 11025 & 1
    rows = []
    count = 0
    for (a, b, P) in [(2, 2, 96), (2, 4, 113), (4, 2, 149), (4, 4, 181)]:
        p = after(P if P % 2 else P - 1)
        (U, V) = (13, 9) if a == 2 else (3, 2)
        if b == 2:
            U *= 31
            V *= 25
        else:
            U *= 5
            V *= 4
        x = 3 ** a * 5 ** b
        j = 0
        while x * p * p <= X:
            j += 1
            U *= p
            V *= p - 1
            x *= p * p
            p = after(p)
        assert U <= 2 * V
        print('cutoff', a, b, P, j, U, V)
        p = 11
        while p <= P:
            holes = check(a, b, p)
            for E in holes:
                if pow(-2 * E, 6, 13) == 12 or (b == 2 and pow(-2 * E, 15, 31) == 30):
                    assert a == 2
                    continue
                assert a == 2
                rows.append((p, b, E))
            count += 1
            p = after(p)
    print('seeds', count, 'remaining', rows)
    return rows

# Search for a deficient square prefix with deficiency at most cap.
def go(n, s, last, k, cap=31, ceiling=10**21):
    c[k] += 1
    d = 2 * n - s
    if d <= 0:
        return
    if k == 0:
        assert d > cap, (n, d)
        return
    lo = max(last + 2, s // d + 1)
    X = ceiling
    if n * lo ** (2 * k) > X:
        return
    hi = cap if k == 1 else isqrt(isqrt(X // n))
    q = after(lo - 2 if lo % 2 else lo - 1)
    while q <= hi:
        if (2 * n * (q - 1) ** k - s * q ** k) * q ** (2 * k) > cap * (q - 1) ** k:
            break
        w = q * q
        while n * w * q ** (2 * k - 2) <= X:
            go(n * w, s * ((w * q - 1) // (q - 1)), q, k - 1, cap, ceiling)
            w *= q * q
        q = after(q)
    if k == 1:
        q = 2 * n // d
        if q > cap and lo <= q and (n * q * q <= X) and prime(q):
            w = q * q
            while n * w <= X:
                go(n * w, s * ((w * q - 1) // (q - 1)), q, 0, cap, ceiling)
                w *= q * q

def rejects(h, e):
    while (g := gcd(h, e)) > 1:
        h //= g
    return fmpz(-2 * e).jacobi(h) != 1

@lru_cache(100000)
def local(h, e):
    while (g := gcd(h, e)) > 1:
        h //= g
    if fmpz(-2 * e).jacobi(h) != 1:
        return None
    fs = fmpz(h).factor() if h < 10 ** 18 else fmpz(h).factor_smooth(16)
    assert prod((int(p) ** a for (p, a) in fs)) == h
    known = []
    for (p, a) in fs:
        p = int(p)
        if not prime(p):
            continue
        if pow(-2 * e, (p - 1) // 2, p) != 1:
            return None
        known.append((p, a))
    return known

@lru_cache(100000)
def root(p, a, E):
    v = int(fmpz(-2 * E % p).sqrtmod(p))
    t = p
    for _ in range(a - 1):
        v += t * ((-2 * E - v * v) // t * pow(2 * v, -1, p) % p)
        t *= p
    assert (v * v + 2 * E) % t == 0
    return (t, v)

# Enumerate every sign combination on the retained prime powers.
def feasible(n, s, E, hs):
    if E % gcd(n, s):
        return False
    fs = Counter()
    for h in hs:
        vals = local(h, E)
        if vals is None:
            return False
        for (p, a) in vals:
            fs[p] += a
    L = isqrt(X // n)
    M = prod((p ** a for (p, a) in fs.items()))
    assert s % M == 0
    if M <= L:
        return True
    c['crt'] += 1
    parts = [0]
    for (p, a) in fs.items():
        (t, v) = root(p, a, E)
        r = M // t
        u = r * (v * pow(2 * isqrt(n) * r, -1, t) % t)
        parts = [(x + y) % M for x in parts for y in (u, -u)]
    return min(parts) <= L

# Search exact excess E. Supply local sums hs to enable CRT filtering.
def visit(n, s, last, E, hs=()):
    c['nodes'] += 1
    if c['nodes'] > 500000:
        raise OverflowError
    if s >= 2 * n:
        assert s != 2 * n + E, (n, E)
        return
    bits = 1
    for t in range(1, E + 1):
        if n % t == 0:
            bits |= bits << t
    if bits >> E & 1:
        return
    if hs and (not feasible(n, s, E, hs)):
        return
    D = 2 * n - s
    lo = max(last + 2, s // D + 1)
    q = s // D + 1
    if q >= lo and n * q * q <= X and ((s - E) % q == 0) and prime(q):
        w = q * q
        while n * w <= X:
            assert s * ((q * w - 1) // (q - 1)) != 2 * n * w + E
            w *= q * q
    q = after(lo - 2 if lo % 2 else lo - 1)
    while n * q ** 4 <= X:
        if q <= E and bits >> E - q & 1:
            q = after(q)
            continue
        r = q
        U = s
        V = n
        P = 1
        j = 0
        while True:
            P *= r * r
            if n * P > X:
                return
            U *= r
            V *= r - 1
            j += 1
            if j >= 2 and U > 2 * V:
                break
            r = after(r)
        w = q * q
        while n * w * (P // (q * q)) <= X:
            h = (q * w - 1) // (q - 1)
            if s * h >= 2 * n * w:
                break
            if not rejects(h, E) and E % gcd(n, h) == 0 and (E % gcd(q, s) == 0):
                visit(n * w, s * h, q, E, hs + (h,) if hs else ())
            w *= q * q
        q = after(q)

def run(p, b, E):
    for B in range(b, 3 if b == 2 else 86, 2):
        h = (5 ** (B + 1) - 1) // 4
        if rejects(h, E):
            continue
        w = p * p
        while 9 * 5 ** B * w <= X:
            H = (p * w - 1) // (p - 1)
            if not rejects(H, E):
                visit(9 * 5 ** B * w, 13 * h * H, p, E)
            w *= p * p
if __name__ == '__main__':
    rows = seeds()
    c = Counter()
    assert 225 * 11 ** 22 > 10 ** 21 and 3 ** 46 * 25 > 10 ** 21 and (9 * 5 ** 32 > 10 ** 21)
    for a in range(2, 46, 2):
        for b in range(2, 32, 2):
            for k in range(1, 11):
                go(3 ** a * 5 ** b, (3 ** (a + 1) - 1) * (5 ** (b + 1) - 1) // 8, 7, k)
    print('deficiencies', c, flush=True)
    assert 9 * 5 ** 86 > X
    for (p, b, E) in rows:
        c = Counter()
        run(p, b, E)
        print('hole', p, b, E, c, flush=True)
