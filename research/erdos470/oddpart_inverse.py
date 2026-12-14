"""Invert the odd part of n+1 for odd excess-two solutions."""

import argparse
from array import array
from collections import Counter, defaultdict
from fractions import Fraction
from math import isqrt

from mersenne_three_once import mersenne_prime, prime
from prime_power_smooth_excess_two import odd_part

SMALL_PRIME_LIMIT = 127


def factor(n, sieve=None):
    if sieve is not None:
        while n > 1:
            p = sieve[n // 2] or n
            yield p
            n //= p
        return
    p = 3
    while p * p <= n:
        while n % p == 0:
            yield p
            n //= p
        p += 2
    if n > 1:
        yield n


def divisor_info(n, sieve):
    divisors = {1: 0}
    for p, multiplicity in Counter(factor(n, sieve)).items():
        extension = {d * p**k: count + k for d, count in divisors.items()
                     for k in range(1, multiplicity + 1)}
        divisors.update(extension)
    return divisors


def odd_sieve(limit):
    sieve = array('I', [0]) * ((limit + 1) // 2)
    for p in range(3, isqrt(limit) + 1, 2):
        if sieve[p // 2] == 0:
            for m in range(p*p, limit + 1, 2*p):
                if sieve[m // 2] == 0:
                    sieve[m // 2] = p
    return sieve


class Search:
    def __init__(self, limit):
        self.counts = Counter()
        self.hits = set()
        self.mersennes = [2**a - 1 for a in range(2, limit.bit_length()) if mersenne_prime(a)]
        self.by_cost = defaultdict(list)
        for p in range(3, SMALL_PRIME_LIMIT + 1, 2):
            if prime(p) and (c := odd_part(p+1)) > 1:
                self.by_cost[c].append((p, p, p+1))
        power_limit = limit**3
        for p in range(3, isqrt(2*limit) + 1, 2):
            if not prime(p):
                continue
            power = p*p
            sigma = 1+p+power
            while power <= power_limit:
                c = odd_part(sigma)
                if c <= limit:
                    self.by_cost[c].append((p, power, sigma))
                power *= p
                sigma = p*sigma + 1
        first_large_odd = SMALL_PRIME_LIMIT + 2
        self.large_index = [Fraction(first_large_odd+1, first_large_odd)**k
                            for k in range(limit.bit_length())]

    def inverse(self, t, divisors):
        self.counts['odd parts tested'] += 1
        if t == 1:
            # The entire exponent-one Mersenne pool has index at most two.
            self.counts['deficient full pool'] += 1
            return
        groups = defaultdict(list)
        for p in self.mersennes:
            if p >= t:
                break
            residue = t % p
            if residue and residue & (residue - 1) == 0:
                groups[p].append((p, p+1, 1))
        for c in divisors:
            for p, power, sigma in self.by_cost.get(c, ()):
                if t % p:
                    groups[p].append((power, sigma, c))
        large = self.large_index[divisors[t]]
        numerator, denominator = large.numerator, large.denominator
        for choices in groups.values():
            # For a fixed prime, the largest power also has the largest index.
            power, sigma, _ = max(choices)
            numerator *= sigma
            denominator *= power
        if numerator <= 2*denominator:
            self.counts['deficient full pool'] += 1
            return
        self.counts['refined odd parts'] += 1
        rows = sorted(groups.items())
        upper = [Fraction(1)]
        for _, choices in reversed(rows):
            power, sigma, _ = max(choices)
            upper.append(upper[-1] * Fraction(sigma, power))
        upper.reverse()
        self.bounded_factors(t, divisors, rows, upper, 0, t, 1, 1)

    def bounded_factors(self, t, divisors, rows, upper, i, residue, n, sigma):
        self.counts['bounded-factor nodes'] += 1
        if sigma >= 2*n:
            if residue == 1 and sigma == 2*(n+1):
                self.hits.add((t, n))
            return
        bound = upper[i] * self.large_index[divisors[residue]]
        if sigma * bound.numerator <= 2*n*bound.denominator:
            return
        if i == len(rows):
            self.large_primes(t, divisors, residue, n, sigma, SMALL_PRIME_LIMIT)
            return
        self.bounded_factors(t, divisors, rows, upper, i+1, residue, n, sigma)
        for power, g, c in rows[i][1]:
            if residue % c == 0:
                self.bounded_factors(t, divisors, rows, upper, i+1, residue//c, n*power, sigma*g)

    def large_primes(self, t, divisors, residue, n, sigma, previous):
        self.counts['large-prime nodes'] += 1
        if sigma >= 2*n:
            if residue == 1 and sigma == 2*(n+1):
                self.hits.add((t, n))
            return
        remaining = divisors[residue]
        if remaining == 0:
            return
        deficiency = 2*n-sigma
        q, rem = divmod(sigma-2, deficiency)
        if (not rem and q > previous and n % q and t % q
                and odd_part(q+1) == residue and prime(q)):
            self.hits.add((t, n*q))
        high = (2*remaining*n-1)//deficiency
        low = max(previous+2, sigma//deficiency+1)
        if remaining < 2 or low > high:
            return
        for c in divisors:
            if not 1 < c < residue or residue % c:
                continue
            successor = 2*c
            while successor <= low:
                successor *= 2
            while successor <= high+1:
                q = successor-1
                if n % q and t % q and prime(q):
                    self.large_primes(t, divisors, residue//c, n*q, sigma*successor, q)
                successor *= 2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--t', type=int, help='check one positive odd part')
    mode.add_argument('--through', type=int, help='check every positive odd part up to this limit')
    args = parser.parse_args()
    limit = args.t if args.t is not None else args.through
    if limit < 1 or args.t is not None and limit % 2 == 0:
        parser.error('use a positive bound or a positive odd t')
    search = Search(limit)
    if args.t is not None:
        search.inverse(limit, divisor_info(limit, None))
    else:
        sieve = odd_sieve(limit)
        for t in range(1, limit+1, 2):
            search.inverse(t, divisor_info(t, sieve))
    print(dict(search.counts), 'solutions', sorted(search.hits))


if __name__ == '__main__':
    main()
