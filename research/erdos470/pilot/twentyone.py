"""Check the all-excess case 21 divides N and 5 does not."""
import fifteen as lib
from fifteen import X, after, div, rejects
from collections import Counter
assert __debug__

# Measure the central interval and test the scaled lists for prime exponent increases.
def check(a, b, p):
    f = {3: a, 7: b, p: 2 if a == 2 and b == 2 and (p == 53) else 1}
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
        if q == 7 and b == 2:
            continue
        total = 0
        for z in sorted([n] + [i * q ** (f[q] + 1) for i in div({t: v for (t, v) in f.items() if t != q})[:-1]]):
            assert z <= W + total, (a, b, p, q, z, W, total)
            total += z
        assert 3 * total >= n * q
    assert 100 * W >= 60 * n and G <= 8, (a, b, p, c, G, W / n)
    return [i for i in range(33, c, 2) if H >> i & 1]

def holes(a, b, p, E):
    for A in range(a, 3 if a == 2 else 126, 2):
        h = (3 ** (A + 1) - 1) // 2
        if rejects(h, E):
            continue
        for B in range(b, 3 if b == 2 else 72, 2):
            H = (7 ** (B + 1) - 1) // 6
            if rejects(H, E):
                continue
            w = p * p
            while 3 ** A * 7 ** B * w <= X:
                J = (p * w - 1) // (p - 1)
                if not rejects(J, E):
                    lib.visit(3 ** A * 7 ** B * w, h * H * J, p, E, (h, H, J))
                w *= p * p
if __name__ == '__main__':
    assert 3 ** 126 > X and 7 ** 72 > X
    lib.c = Counter()
    for a in range(2, 46, 2):
        for b in range(2, 32, 2):
            for k in range(1, 11):
                lib.go(3 ** a * 7 ** b, (3 ** (a + 1) - 1) * (7 ** (b + 1) - 1) // 12, 7, k, 187)
    print('deficiencies', lib.c)
    for (a, b, P) in [(2, 2, 58), (2, 4, 58), (4, 2, 72), (4, 4, 72)]:
        p = after(P - 1)
        (U, V) = (13, 9) if a == 2 else (3, 2)
        if b == 2:
            U *= 57
            V *= 49
        else:
            U *= 7
            V *= 6
        x = 3 ** a * 7 ** b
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
            for E in check(a, b, p):
                lib.c = Counter()
                holes(a, b, p, E)
                print(a, b, p, E, lib.c, flush=True)
            p = after(p)
