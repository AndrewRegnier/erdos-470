"""All shifts, three squarefree center primes and two squarefree far primes."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
from math import gcd, isqrt, prod
from flint import fmpz

from affine_gap_search import OFFSETS, sum_divisors


def two_prime_pairs(A, D, target, lower, counts):
    """Solve D*q*r = A*(q+r+1)-target for distinct primes lower <= q < r."""
    if D <= 0:
        assert A > target
        return
    common = gcd(A, D)
    if target % common:
        return
    A, D, target = A//common, D//common, target//common
    norm = A*A + D*(A-target)
    assert norm > 0 and A > target
    first = max(lower, A//D+1)
    last = (A+isqrt(norm))//D
    if first > last:
        return
    counts['eligible pair equations'] += 1
    split = min(last+1, max(first, A//D+2+isqrt(norm//(D**3))))
    for q in range(first | 1, split, 2):
        counts['small-denominator tests'] += 1
        r, remainder = divmod(A*(q+1)-target, D*q-A)
        if not remainder and q < r and fmpz(q).is_prime() and fmpz(r).is_prime():
            yield q, r
    if split > last:
        return
    top = split + (A*(split+1)-target)//(D*split-A)
    bottom = 2*split+1
    residue = (target*pow(A, -1, D)-1) % D
    first_sum = bottom + (residue-bottom) % D
    for total in range(first_sum, top+1, D):
        counts['sum residues tested'] += 1
        product = (A*(total+1)-target)//D
        disc = total**2 - 4*product
        if disc <= 0:
            continue
        root = isqrt(disc)
        if root**2 != disc or (total-root)%2:
            continue
        q, r = (total-root)//2, (total+root)//2
        if split <= q <= last and q < r and fmpz(q).is_prime() and fmpz(r).is_prime():
            yield q, r


def center_groups(m, near_count, far_count):
    assert m%3 == 0 and 2 <= near_count <= 4 and far_count > 0
    # All primes in the four intrinsic offsets, at shifts divisible by twelve.
    high = (near_count+far_count)*m//3+2
    length = 12*100_000
    sieve = bytearray([1])*(isqrt(high+8)+1)
    primes = []
    for p in range(2,len(sieve)):
        if sieve[p]:
            primes.append(p)
            if p*p < len(sieve):
                sieve[p*p::p] = bytes(1+(len(sieve)-1-p*p)//p)
    for start in range(m+12, high+1, length):
        last = min(high, start+length-1)
        lo, hi = start-2, last+8
        flags = bytearray([1])*(hi-lo+1)
        for p in primes:
            i = max(p*p, ((lo+p-1)//p)*p)
            if i <= hi:
                flags[i-lo::p] = bytes(1+(hi-i)//p)
        columns = [flags[c+2:last-start+c+3:12] for c in OFFSETS]
        for i,(a,b,c,d) in enumerate(zip(*columns)):
            if a+b+c+d < near_count:
                continue
            x = start+12*i
            if near_count*m*(m+x)+far_count*m*(x-2) <= 3*(x-2)*(m+x):
                return
            near = [x+offset for offset,ok in zip(OFFSETS,(a,b,c,d)) if ok]
            for selection in combinations(near,near_count):
                yield x, selection


def scan(m):
    assert m%3 == 0 and sum_divisors(m) == 2*m-6
    counts = Counter()
    hits = []
    for x, near in center_groups(m,3,2):
        counts['prime triples'] += 1
        A = (m-3)*prod(p+1 for p in near)
        D = m*prod(near)-A
        target = (m+x)//2
        assert 2*target == m+x and min(near)>m
        for q,r in two_prime_pairs(A,D,target,m+x+1,counts):
            n = m*prod(near)*q*r
            assert 2*A*(q+1)*(r+1) == 2*n+m+x
            hits.append((n,x,near,q,r))
            print('exact arithmetic hit', hits[-1], flush=True)
    print('core',m,dict(counts),'hits',len(hits),flush=True)
    return hits


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('core', type=int)
    parser.add_argument('--four-near', action='store_true',
                        help='check four near powers and one far power at arbitrary exponents')
    args = parser.parse_args()
    if args.four_near:
        from affine_gap_free_tail import scan as scan_exponents
        scan_exponents(args.core, 5, ((args.core+x, ps) for x, ps in center_groups(args.core, 4, 1)))
    else:
        scan(args.core)
