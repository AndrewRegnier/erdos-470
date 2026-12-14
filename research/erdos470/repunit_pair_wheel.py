"""Periodic congruence certificates for common prime-length repunits."""
from functools import lru_cache
from math import gcd

from prime_power_smooth_excess_two import prime


@lru_cache(None)
def modulus(period):
    # Every unit at these prime powers has order dividing period.
    parts = []
    for q in range(2, period+2):
        if period % (q-1) or not prime(q):
            continue
        power = q
        while period % ((q-1)*power) == 0:
            power *= q
        parts.append(power)
    product = 1
    for x in parts:
        product *= x
    return product


@lru_cache(None)
def local_log(base, other):
    m = other**2
    v = base-1
    while v % other == 0:
        m *= other
        v //= other
    target = (other-base)*pow(other-1, -1, m) % m
    cur, found, k = 1, None, 0
    while True:
        if cur == target:
            found = k
        cur = cur*base % m
        k += 1
        if cur == 1:
            return found, k


def allowed(base, other, W):
    rem, order = local_log(base, other)
    if rem is None:
        return []
    step = gcd(W, order)
    return [a for a in range(rem % step, W, step) if gcd(a, W) == 1]


def certify_small(p, r, W):
    # Divisors of W can themselves be prime lengths. Check both sides.
    small = set()
    for a in range(2, 1+W.bit_length()):
        # Also handles preperiods of a nonunit power modulo modulus(W).
        if prime(a):
            small.add(a)
    v = W
    q = 2
    while q*q <= v:
        if v % q == 0:
            small.add(q)
            while v % q == 0:
                v //= q
        q += 1
    if v > 1:
        small.add(v)
    for base, other in ((p,r),(r,p)):
        for a in small:
            if a < 3:
                continue
            rep = (base**a-1)//(base-1)
            target = rep*(other-1)+1
            exp = 0
            while target % other == 0:
                target //= other
                exp += 1
            if target == 1 and exp >= 3 and prime(exp):
                raise ArithmeticError(('common repunit', p, r, rep))


def survives(p, r, W):
    certify_small(p, r, W)
    m = modulus(W)
    left = {((r-1)*pow(p, i+W, m) + p-r) % m for i in allowed(p,r,W)}
    return any(((p-1)*pow(r, j+W, m)) % m in left for j in allowed(r,p,W))


def pairs():
    return [(p,r) for p, cap in [(3,23),(5,439),(7,13),(11,19),(13,19)]
            for r in range(p+2,cap+1,2) if prime(r)]


if __name__ == '__main__':
    remaining = pairs()
    for W in (360, 1800, 12600, 27720, 65520):
        remaining = [(p,r) for p,r in remaining if survives(p,r,W)]
        print(W, len(remaining), remaining, flush=True)
        if not remaining:
            break
    assert not remaining, remaining
