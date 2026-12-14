"""Test simultaneous local odd costs q^i and q^j by exponent-period certificates."""
from argparse import ArgumentParser
from functools import lru_cache
from math import gcd

from fifth_power_pairs import saturated_pairs
from prime_power_smooth_excess_two import prime
from repunit_pair_wheel import modulus


def geom_mod(base, exponent, m):
    return ((pow(base, exponent, (base-1)*m)-1)//(base-1)) % m


@lru_cache(None)
def log_classes(base, other, own_cost, other_cost):
    # At the other base squared, its geometric sum is always 1+other.
    m = other*other
    target = pow(1+other, own_cost, m)
    value, exponent = 0, 0
    accepted = []
    while True:
        if pow(value, other_cost, m) == target:
            accepted.append(exponent)
        exponent += 1
        value = (base*value+1) % m
        if not value:
            return tuple(accepted), exponent


def classes(base, other, own_cost, other_cost, W):
    logs, order = log_classes(base, other, own_cost, other_cost)
    step = gcd(order, W)
    residues = {x % step for x in logs}
    return [x for c in residues for x in range(c, W, step) if gcd(x, W) == 1]


@lru_cache(None)
def small_lengths(W):
    lengths = {x for x in range(3, W.bit_length()+1, 2) if prime(x)}
    lengths.update(x for x in range(3, W+1, 2) if W % x == 0 and prime(x))
    return sorted(lengths)


def root(value, cost):
    if cost == 1:
        return value
    lo, hi = 0, 1 << ((value.bit_length()+cost-1)//cost)
    while lo+1 < hi:
        mid = (lo+hi)//2
        if mid**cost <= value:
            lo = mid
        else:
            hi = mid
    return lo if lo**cost == value else None


def check_small(base, other, own_cost, other_cost, W):
    for length in small_lengths(W):
        q = root((base**length-1)//(base-1), own_cost)
        if q is None or q <= 10000:
            continue
        target = q**other_cost*(other-1)+1
        n = 0
        while target % other == 0:
            target //= other
            n += 1
        if target == 1 and n >= 3 and prime(n):
            raise ArithmeticError(('shared cost', base, other, own_cost, other_cost, q))


def survives(p, r, i, j, W):
    for b, c, own, other in ((p,r,i,j),(r,p,j,i)):
        check_small(b,c,own,other,W)
    left = classes(p,r,i,j,W)
    right = classes(r,p,j,i,W)
    if not left or not right:
        return False
    m = modulus(W)
    for b in (p,r):
        power = 1
        while m % b == 0:
            m //= b
            power *= b
        m = power*gcd(m, geom_mod(b,W,m))
    values = {pow(geom_mod(p,a+W,m), j, m) for a in left}
    return any(pow(geom_mod(r,b+W,m), i, m) in values for b in right)


def run():
    cases = [(p,r,i,j) for p,r in saturated_pairs() for i,j in ((1,3),(3,1))]
    for W in (360,1800,2520,12600,27720,65520):
        cases = [case for case in cases if survives(*case,W)]
        print(W, len(cases), cases if len(cases) < 12 else '', flush=True)
        if not cases:
            break
    return cases


if __name__ == '__main__':
    remaining = run()
    if remaining:
        print('Unresolved:', remaining)
        raise SystemExit(1)
