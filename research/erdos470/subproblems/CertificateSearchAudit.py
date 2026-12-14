"""Independently replay the complete case splits in a packed gzip trace."""

import gzip
import json
import sys
from functools import lru_cache
from math import isqrt, prod


@lru_cache(maxsize=100_000)
def is_prime(p):
    return p >= 3 and p % 2 and all(p % t for t in range(3, isqrt(p) + 1, 2))


@lru_cache(maxsize=100_000)
def next_prime(p):
    return next(t for t in range(p + 2, 2 * p + 1, 2) if is_prime(t))


def first_after(p, odd_steps):
    t = (p + 1) | 1
    return t if odd_steps or is_prime(t) else next_prime(t)


def from_slots(f):
    return prod(w for p, w, g, o in f), prod(g for p, w, g, o in f)


@lru_cache(maxsize=128)
def divisors(f):
    ds = [1]
    for p, w, _, _ in f:
        old = ds[:]
        k = p
        while k <= w:
            ds += [d * k for d in old]
            k *= p
    return sorted(ds)


@lru_cache(maxsize=128)
def covered_intervals(f):
    ds = divisors(f)[:-1]
    T = sum(ds)
    total = 0
    sums = {0}
    i = 0
    while i < len(ds) and total + ds[i] <= 1024:
        d = ds[i]
        sums |= {d + s for s in sums}
        total += d
        i += 1
    a = max((s + 1 for s in range(total // 2 + 1) if s not in sums), default=0)
    b = total - a
    if a <= b:
        for d in ds[i:]:
            if a + d > b + 1:
                break
            b += d
    return a, b, T, sums


def check_leaf(data, f, n, s):
    tag, nn, *args = data
    assert nn == n
    if tag == "nonprimitive":
        (p,) = args
        w, g = next((w, g) for q, w, g, o in f if q == p)
        assert s // g * (g - w) >= 2 * (n // p)
        return
    sy, *body = args
    assert sy == s and s > 2 * n
    if tag == "witnessBits":
        i, h, mask = body
        mask = int(mask, 16)
        if i is None:
            assert h == 0
            ds = divisors(f)[:-1]
        else:
            ds = divisors(f[:i] + f[i + 1:])
        assert mask.bit_length() <= len(ds)
        raw = mask.to_bytes((len(ds) + 7) // 8, "little")
        witness = [d for j, d in enumerate(ds) if raw[j // 8] >> (j % 8) & 1]
        if h:
            witness.append(h * f[i][0])
    else:
        assert tag == "witness"
        (witness,) = body
    assert len(witness) == len(set(witness))
    assert sum(witness) == s - 2 * n
    assert all(0 < d < n and n % d == 0 for d in witness)


def lower_bound(d, s, p, odd_steps):
    t = s // d
    return first_after(t, odd_steps) if p <= t else p


def check(filename):
    lines = iter(map(json.loads, gzip.open(filename, 'rt')))
    state = next(lines, None)
    while state is not None:
        tag, k, odd_steps, bulk, squarefree, three_once, lower = state
        assert tag == "support"
        stack = [(5, k - 1, ((3, 3, 4, not three_once),))]
        visited = 0
        while stack:
            p, r, f = stack.pop()
            tag, pp, rr, ff = next(lines)
            assert tag == 'node' and (p, r, f) == (pp, rr, tuple(map(tuple, ff)))
            visited += 1
            n, s = from_slots(f)
            row = next(lines)
            if s >= 2 * n:
                assert row == ['minimumNondeficient', n, s]
                if s > 2 * n and r == 0:
                    check_leaf(next(lines), f, n, s)
                continue
            d = 2 * n - s
            if r == 1 and squarefree:
                hi = (s - 1) // d
                assert row == ['squarefree', p, hi]
                row = next(lines)
                if p <= hi:
                    lo = p
                    for q,w,g,o in f:
                        z, t = n // q, s // g * (g - w)
                        assert t < 2 * z
                        lo = max(lo, t // (2 * z - t) + 1)
                    assert row == ['squarefreeLower', lo]
                    row = next(lines)
                    gaps = [(lo, hi)] if lo <= hi else []
                    while row[0] == 'range':
                        _, h, A, B, shift, L, H = row
                        assert h == 0 or 0 < h < n and n % h == 0
                        assert shift in (0, n)
                        assert L <= H
                        assert (d + h) * L + B + shift >= s >= (d + h) * H + A + shift
                        a,b,T,short = covered_intervals(f)
                        assert T == s - n
                        assert (a <= A <= B <= b or
                                B < 1025 and all(x in short for x in range(A,B+1)) or
                                T - A < 1025 and all(x in short for x in range(T-B,T-A+1)))
                        cut = []
                        for x,y in gaps:
                            if x < L:
                                cut.append((x,min(y,L-1)))
                            if H < y:
                                cut.append((max(x,H+1),y))
                        assert gaps != cut
                        gaps = cut
                        row = next(lines)
                    for x,y in gaps:
                        for q in range(max(3,x | 1), y + 1, 2):
                            if is_prime(q):
                                assert row == ['squarefreePrime',q]
                                new_f = f + ((q,q,q+1,False),)
                                check_leaf(next(lines), new_f, n*q, s*(q+1))
                                row = next(lines)
                if all(not o for q,w,g,o in f):
                    q = (s + d - 1) // d
                    assert row == ['fixedLast', q]
                    if q >= p and s < d*q < 2*n and is_prime(q):
                        ww, gg = q, q + 1
                        while s * gg < 2*n*ww:
                            ww *= q
                            gg += ww
                        assert next(lines) == ['fixedLastPower',ww,gg]
                        if s*gg > 2*n*ww:
                            check_leaf(next(lines), f+((q,ww,gg,False),), n*ww, s*gg)
                    continue
            if lower and (r >= 2 or r == 1 and squarefree):
                pp = lower_bound(d, s, p, odd_steps)
                if pp != p:
                    assert row == ['lower',pp]
                    p = pp
                    row = next(lines)
            if row[0] == 'saturated':
                U = prod(q if o else g for q,w,g,o in f)
                V = prod(q-1 if o else w for q,w,g,o in f)
                t = p
                for i in range(r):
                    U *= t
                    V *= t-1
                    if i + 1 != r:
                        t = t + 2 if odd_steps else next_prime(t)
                assert row == ['saturated',U,V] and U <= 2*V
            elif row[0] == 'exponent':
                _, i = row
                q,w,g,o = f[i]
                assert o
                stack.append((p,r,f[:i]+((q,q*w,g+q*w,True),)+f[i+1:]))
                stack.append((p,r,f[:i]+((q,w,g,False),)+f[i+1:]))
            else:
                label, pp, pnext = row
                assert r > 0 and p == pp
                assert pnext == (p + 2 if odd_steps else next_prime(p))
                stack.append((pnext,r,f))
                if label == 'composite':
                    assert odd_steps and not is_prime(p)
                else:
                    assert label == 'prime' and is_prime(p)
                    stack.append((pnext,r-1,f+((p,p,p+1,True),)))
        done, stats = next(lines)
        assert done == 'done' and stats['nodes'] == visited
        print(k, visited, flush=True)
        state = next(lines, None)


if __name__ == "__main__":
    check(sys.argv[1])
