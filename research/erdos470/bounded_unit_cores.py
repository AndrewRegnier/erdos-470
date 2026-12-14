"""Find every coprime deficiency-six core 105u up to a specified value."""
import argparse
from bisect import bisect_right
from collections import Counter
from math import isqrt

from flint import fmpz


def primes_through(limit):
    sieve = bytearray(b'\x01') * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p*p::p] = bytes(1 + (limit - p*p)//p)
    return [p for p in range(11, limit + 1) if sieve[p]]


def classify(max_core):
    limit = max_core // 105
    if limit < 1:
        return [], Counter()
    # Every nonterminal prime satisfies p^2 v <= limit and p <= 35 k v.
    cap = int(fmpz(35 * limit.bit_length() * limit).root(3))
    primes = primes_through(cap)
    stats = Counter()
    found = []

    def visit(v, sigma, last):
        stats['prefixes'] += 1
        D = 35*v - 32*sigma
        if D <= 0:
            return
        # For the last power, (35v-Dp) sigma(p^(a-1)) = D-1.
        p, residue = divmod(35*v, D)
        if (residue and p > last and v*p <= limit
                and (D-1) % residue == 0 and fmpz(p).is_prime()):
            stats['last-prime tests'] += 1
            target = (D-1)//residue
            geometric = 1
            number = v*p
            while geometric < target and number <= limit:
                geometric = p*geometric + 1
                number *= p
            if geometric == target and number <= limit:
                found.append(105*number)
        # D=1 and residue=0 would require p=35v, which is composite.
        budget = limit // v
        power = 1
        k = 0
        while power <= budget // (last+1):
            power *= last+1
            k += 1
        upper = min(isqrt(budget), 35*k*v//D)
        for i in range(bisect_right(primes, last), bisect_right(primes, upper)):
            p = primes[i]
            n = v*p
            geometric = p+1
            while n <= limit//(p+2):
                if 35*n <= 32*sigma*geometric:
                    break
                visit(n, sigma*geometric, p)
                n *= p
                geometric = p*geometric + 1

    visit(1, 1, 7)
    return sorted(found), stats


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('max_core', type=int)
    args = parser.parse_args()
    cores, stats = classify(args.max_core)
    print('inclusive core bound', args.max_core, 'solutions', cores, dict(stats))
