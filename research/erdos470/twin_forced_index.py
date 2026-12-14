"""Check divisibility implications for all positive odd twin-Pell indices."""
from math import isqrt, lcm

from twin_few_index import beta_power

# A row (d,r,t,v) asserts d|n forces r^v|n. Each tester divides r²+r+1.
EDGES = (
    (3, 11, 7, 2),
    (11, 23, 7, 2),
    (23, 47, 61, 1),
    (47, 1223, 19, 1),
    (1223, 2447, 13, 2),
    (141, 563, 31, 1),
    (253, 3541, 19, 1),
    (517, 7237, 13, 1),
    (5, 109, 7, 1),
)


def prime(n):
    return n >= 2 and all(n % p for p in range(2, isqrt(n) + 1))


def verify():
    for d, r, t, v in EDGES:
        assert prime(r) and prime(t) and d % r
        assert beta_power(d, r) == (1, 0) and beta_power(d, r*r) != (1, 0)
        assert (r*r+r+1) % t == 0
        assert t == 7 or all(((6*x*x-5)**2-28) % t for x in range(t))
        if v == 2:
            assert r % 4 == 3 and r % 7 in (2, 4)
        else:
            assert v == 1
    for seed in (3, 5, 11):
        forced = seed
        while True:
            next_forced = lcm(forced, *(r**v for d, r, _, v in EDGES if forced % d == 0))
            if next_forced == forced:
                break
            forced = next_forced
        print(seed, forced)
    y = x = 1
    for n in range(1, 17, 2):
        if n % 16 not in (1, 15):
            assert (3*y-2) % 5 == 0 or (3*y-4) % 7 == 0
        y, x = (5*y+4*x) % 35, (6*y+5*x) % 35
    assert (y, x) == (1, 1)


if __name__ == '__main__':
    verify()
