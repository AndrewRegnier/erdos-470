"""Squarefree affine five-tails with two centers and three comparable far primes."""
from argparse import ArgumentParser
from collections import Counter
from math import gcd, prod
from flint import fmpz
from affine_gap_search import sum_divisors
from affine_two_far_sums import center_groups


def scan(m, upper_num=5, upper_den=4):
    counts = Counter()
    assert sum_divisors(m) == 2*m-6 and m%3 == 0
    for x, near in center_groups(m,2,3):
        counts['two-center supports'] += 1
        e = m+x
        lo, hi = e+1, upper_num*e//upper_den
        A = (m-3)*prod(p+1 for p in near)
        B = m*prod(near)
        t = e//2
        if (A*(hi+1)**3-B*hi**3)*lo**3 > t*hi**3:
            continue
        if A*(lo+1)**3 <= B*lo**3:
            continue
        g = gcd(A,B)
        if t%g:
            continue
        a, b, t0 = A//g, B//g, t//g
        mod = 8*a
        residue = -t0*pow(b,-1,mod) % mod
        lower = lo**3
        start = lower+(residue-lower)%mod
        for k in range(start,hi**3+1,mod):
            counts['product residues'] += 1
            if k%2 == 0 or gcd(k,3*5*7*11*13*17*19*23*29*31*37) != 1:
                continue
            counts['wheel survivors'] += 1
            # Keep only products compatible with the necessary reciprocal weight.
            diff = (b*k+t0)//a - k - 1
            # diff is the sum of the three primes and their three pair products.
            # AM-GM applied to the pair products. Upper bound uses r_i >= lo.
            if (diff-3*lo)**3 < 27*k*k or diff > 3*hi + 3*k//lo:
                continue
            counts['factored'] += 1
            factors = [(int(p),power) for p,power in fmpz(k).factor()]
            if len(factors)!=3 or any(power!=1 or not lo<=p<=hi for p,power in factors):
                continue
            counts['balanced prime products'] += 1
            far = tuple(p for p,_ in factors)
            assert prod(far)==k and all(fmpz(p).is_prime() for p in far)
            if A*prod(p+1 for p in far)-B*k==t:
                print('exact arithmetic hit',m,x,near,far,flush=True)
                raise RuntimeError('verify candidate with the witness theorem')
    print('complete', m, (upper_num,upper_den), dict(counts), flush=True)


if __name__=='__main__':
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('core', type=int)
    cli.add_argument('--ratio', nargs=2, type=int, default=(5,4))
    args=cli.parse_args()
    scan(args.core,*args.ratio)
