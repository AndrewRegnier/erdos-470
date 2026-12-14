"""Search two unrestricted fresh prime completions of the Mersenne-prefix cores."""
import argparse
import json
from collections import Counter
from functools import lru_cache
from math import gcd, prod

from prime_power_smooth_excess_two import mersennes, prime, sigma_power, subsets
from subproblems.CertificateSearch import leaf_subset

LIMIT = 10000
is_prime = lru_cache(maxsize=65536)(prime)


def scan(certificate_file=None):
    small = [p for _, p in mersennes(31) if p != 3]
    stats = Counter()
    certificates = []
    for p in range(7, 223, 2):
        if not is_prime(p):
            continue
        for a in (2, 4, 6, 8, 10):
            for b in range(1, 7):
                if p in small and b == 1:
                    continue
                for tail in subsets([q for q in small if q != p]):
                    bases = ((3, 1), (5, a), (p, b)) + tuple((q, 1) for q in tail)
                    rows = [(t, t**j, sigma_power(t, j), True) for t, j in bases]
                    m = prod(row[1] for row in rows)
                    s = prod(row[2] for row in rows)
                    deficiency = 2*m - s
                    if deficiency <= 0 or gcd(s, m) != 1:
                        continue
                    stats['cores'] += 1
                    # A possible positive excess with q>x requires x<2s/D+1.
                    for x in range(max(3, (s // deficiency + 1) | 1), 2*s // deficiency + 2, 2):
                        if m % x == 0 or not is_prime(x):
                            continue
                        stats['first primes'] += 1
                        den = deficiency*x - s
                        numerator = s*(x + 1)
                        low = max(x + 2, (numerator - LIMIT + den - 1)//den)
                        high = (numerator - 1)//den
                        for q in range(low | 1, high + 1, 2):
                            if m % q == 0 or not is_prime(q):
                                continue
                            n = m*x*q
                            e = numerator - den*q
                            assert e == s*(x+1)*(q+1)-2*n and 0 < e <= LIMIT
                            stats['abundant completions'] += 1
                            all_rows = rows + [(x,x,x+1,True), (q,q,q+1,True)]
                            witness, _ = leaf_subset(all_rows, e)
                            assert witness is not None, (bases,x,q,e)
                            assert len(witness) == len(set(witness)) and sum(witness) == e
                            assert all(0 < t < n and n%t == 0 for t in witness)
                            primitive = all((2*n + e)//g * (g - power) < 2*(n//base)
                                            for base, power, g, _ in all_rows)
                            stats['passes all prime deletions'] += int(primitive)
                            certificates.append(dict(core=bases, x=x, q=q, n=n, excess=e,
                                                     subset=witness, primitive=primitive))
    print(dict(stats), 'unresolved: 0')
    if certificates:
        smallest = min(certificates, key=lambda item: item['excess'])
        print('Smallest excess:', smallest)
    if certificate_file is not None:
        certificate_file.write(json.dumps(certificates, separators=(',', ':')) + '\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--certificates', type=argparse.FileType('x'))
    scan(parser.parse_args().certificates)
