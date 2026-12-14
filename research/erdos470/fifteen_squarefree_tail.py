"""Exact affine squarefree tails at core 15, stopping with two unknown primes."""
from collections import Counter
from functools import lru_cache
from itertools import islice
from math import gcd
from argparse import ArgumentParser

from affine_two_far_sums import two_prime_pairs
from factor_design import prime

@lru_cache(100000)
def next_allowed(start, shift):
    t = (30+shift)//6
    nonfive = t
    while nonfive%5 == 0:
        nonfive //= 5
    p = start | 1
    while True:
        if (p>30+shift or p-15-shift in (-2,2,4,8)) and prime(p):
            if gcd(p+1,nonfive)==1 and (t%5==0 or (p+1)%5):
                return p
        p += 2

def candidates(start,shift,ps):
    while True:
        p=next_allowed(start,shift)
        if all((p+1)%q for q in ps):
            yield p
        start=p+2

def scan(rank):
    counts=Counter()
    for shift in range(12,5*rank-15+3,12):
        t=(30+shift)//6
        assert t < 15+shift-2
        def visit(ps,lo,r,A,B):
            counts['prefixes']+=1
            if A>=B:
                assert A>t
                return
            # Test the smallest available r primes, allowing mutual conflicts
            # among new primes. The index is decreasing in each prime.
            a,b=A,B
            for q in islice(candidates(lo,shift,ps),r):
                a*=q+1
                b*=q
            if a<=b:
                return
            if r==2:
                counts['pair boxes']+=1
                for q,v in two_prime_pairs(A,B-A,t,lo,counts):
                    tail=ps+(q,v)
                    if all(z>30+shift or z-15-shift in (-2,2,4,8) for z in (q,v)):
                        raise RuntimeError(('exact arithmetic hit',shift,tail))
                return
            for q in candidates(lo,shift,ps):
                # If all remaining primes were q the index would be larger.
                if A*(q+1)**r<=B*q**r:
                    break
                visit(ps+(q,),q+2,r-1,A*(q+1),B*q)
        # At this first call A may be smaller than t. Any active pair prefix
        # has at least one prime and hence A>t.
        visit((),max(3,15+shift-2),rank,4,5)
    print('complete',rank,dict(counts),flush=True)

if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('ranks',nargs='+',type=int)
    for r in parser.parse_args().ranks: scan(r)
