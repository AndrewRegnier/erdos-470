"""Screen fifth powers of a prime as odd parts at excess two."""
import argparse
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from math import isqrt, prod

from mersenne_three_once import mersenne_prime
from prime_power_smooth_excess_two import prime, sigma_power


def sieve(limit):
    flags = bytearray(b'\1') * (limit+1)
    flags[:2] = b'\0\0'
    for p in range(2, isqrt(limit)+1):
        if flags[p]:
            flags[p*p::p] = bytes((limit-p*p)//p+1)
    return flags


def verify(limit):
    flags = sieve(limit)
    powers = defaultdict(list)
    for p in range(3, isqrt(2*limit)+1, 2):
        if not flags[p]:
            continue
        a = 2
        while (q := sigma_power(p, a)) <= limit:
            if flags[q]:
                powers[q].append((p, a))
            a += 2
        if not p & (p+1):
            q = (p*p+1)//2
            if q <= limit and flags[q]:
                powers[q].append((p, 3))
    lengths = [a for a in range(2, (limit**5).bit_length()) if mersenne_prime(a)]
    pool = [2**a-1 for a in lengths]
    possible_prime = lru_cache(None)(prime)
    unresolved = []
    max_upper = Fraction(0)
    max_base = 0
    for q in range(3, limit+1, 2):
        if not flags[q]:
            continue
        baseline = Fraction(1)
        t = q**5
        for r in pool:
            z = t % r
            if r < t and z and not z & (z-1):
                baseline *= Fraction(r+1, r)
        scores = {}
        for p, a in powers[q]:
            if p == q:
                continue
            factor = Fraction(sigma_power(p, a), p**a)
            if not p & (p+1):
                residue = t % p
                if not residue or residue & (residue-1):
                    continue
                factor *= Fraction(p, p+1)
            scores[p] = max(scores.get(p, 1), factor)
        for j in range(1, 9):
            p = (q << j)-1
            if possible_prime(p):
                scores[p] = max(scores.get(p, 1), Fraction(p+1, p))
        omitted = Fraction(q << 9, (q << 9)-1)
        top = sorted([omitted]*5+list(scores.values()), reverse=True)[:5]
        upper = baseline*prod(top)
        if upper > max_upper:
            max_upper, max_base = upper, q
        if upper > 2:
            unresolved.append((q, powers[q]))
    print('q cutoff', limit, 'maximum upper index at', max_base, float(max_upper),
          'unresolved', unresolved)
    if unresolved:
        raise ArithmeticError(unresolved)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('limit', type=int)
    verify(parser.parse_args().limit)
