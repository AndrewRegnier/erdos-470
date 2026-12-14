"""Exhaust squarefree affine tails of a prescribed size on a deficiency-six core."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
from math import prod

from affine_gap_search import OFFSETS, sum_divisors
from factor_design import divisors, prime


def scan(m, size):
    assert m >= 9 and m % 2 and sum_divisors(m) == 2*m-6 and size >= 1
    counts = Counter()
    hits = []

    def finish(n, sigma, lower, remaining, excess):
        if remaining == 0:
            if sigma == 2*n+excess:
                hits.append((n, excess))
            return
        d = 2*n-sigma
        if d <= 0:
            assert sigma > excess  # n already contains a tail prime
            return
        # Even the smallest possible primes cannot complete this prefix.
        if sigma*(lower+1)**remaining <= 2*n*lower**remaining:
            return
        if remaining == 1:
            q, rem = divmod(sigma-excess, d)
            if not rem and q >= lower and prime(q):
                hits.append((n*q, excess))
            return
        if remaining == 2:
            counts['hyperbolas'] += 1
            rhs = 2*n*sigma-d*excess
            if rhs <= 0:
                return
            for f in divisors(rhs):
                if f*f >= rhs:
                    continue
                p, rp = divmod(f+sigma, d)
                q, rq = divmod(rhs//f+sigma, d)
                if not rp and not rq and p >= lower and prime(p) and prime(q):
                    hits.append((n*p*q, excess))
            return
        # Abundance needs d/(2n) < sum(1/p) <= remaining/p_min.
        cap = (2*n*remaining-1)//d
        for p in range(lower|1, cap+1, 2):
            if sigma*(p+1)**remaining <= 2*n*p**remaining:
                break
            if prime(p):
                counts['far prefixes'] += 1
                finish(n*p, sigma*(p+1), p+1, remaining-1, excess)

    step = 12 if m%3 == 0 else 4
    for s in range(step if step>4 else 8, (size*m)//3-m+3, step):
        counts['shifts'] += 1
        excess = 2*m+s
        candidates = [m+s+c for c in OFFSETS if prime(m+s+c)]
        for k in range(min(size,len(candidates))+1):
            for near in combinations(candidates,k):
                finish(m*prod(near), (2*m-6)*prod(p+1 for p in near),
                       excess+1, size-k, excess)
    for n, e in hits:
        assert sum_divisors(n) == 2*n+e
    print('finished',m,size,dict(counts),'hits',hits,flush=True)


if __name__ == '__main__':
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('core',type=int)
    cli.add_argument('size',type=int)
    args = cli.parse_args()
    scan(args.core, args.size)
