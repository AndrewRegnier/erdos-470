"""Four squarefree center primes and two unrestricted squarefree far primes."""
from collections import Counter
from math import prod
from affine_two_far_sums import center_groups,two_prime_pairs
from affine_gap_search import sum_divisors
from argparse import ArgumentParser

def scan(m):
    assert m%3==0 and sum_divisors(m)==2*m-6
    counts=Counter()
    for x,near in center_groups(m,4,2):
        counts['four-center supports']+=1
        e=m+x
        A=(m-3)*prod(p+1 for p in near)
        B=m*prod(near)
        for q,r in two_prime_pairs(A,B-A,e//2,e+1,counts):
            n=m*prod(near)*q*r
            assert sum_divisors(n)==2*n+e
            raise RuntimeError(('exact affine witness',m,x,near,q,r))
    print('complete',m,dict(counts),flush=True)

if __name__=='__main__':
    cli=ArgumentParser(description=__doc__)
    cli.add_argument('core',type=int,nargs='+')
    for m in cli.parse_args().core:scan(m)
