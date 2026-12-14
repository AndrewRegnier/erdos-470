"""Enumerate unit returns with all new prime bases above the core."""
from math import gcd,prod
from functools import lru_cache
from collections import Counter
from flint import fmpz
import sys
assert __debug__

@lru_cache(200000)
def after(n):
    q=n+1+n%2
    while not fmpz(q).is_prime():q+=2
    return q

def run(A,cut,rank,cap=3000000):
    assert A>1 and A%2 and cut>=A and rank>0
    c=Counter()
    hits=set()
    def visit(C,b,free,last,left):
        c['boxes']+=1
        if c['boxes']>cap: raise OverflowError(c)
        # C=A*fixed, b=(A-1)*sigma(fixed), powers with exponent floors
        a,s,U,V=C,b,C,b
        for p,x in free:
            a*=x
            s*=(p*x-1)//(p-1)
            U*=p-1
            V*=p
        if a<=s:return
        if not left:
            if a-s==1:
                hits.add(a//A)
                return
            if not free or a*(U-V)>U:return
        if left:
            assert U!=V
            if U>V:
                lo=max(last+1,a//(a-s))
                hi=left*U//(U-V)
                if hi<lo:return
                # Only enumerate narrow ranges for last prime.
                if left>1 or hi-lo<10:
                    p=after(lo-1)
                    while p<=hi:
                        if b%p:
                            visit(C,b,free+((p,p),),p,left-1)
                        p=after(p)
                    return
        # Partition by the power with largest relative uncertainty.
        assert free
        p,x=min(free,key=lambda v:v[0]*v[1])
        rest=tuple(z for z in free if z[0]!=p)
        bases=C*prod(r for r,_ in free)
        assert gcd(b,bases)==1
        t=(p*x-1)//(p-1)
        if gcd(t,bases)==1:
            visit(C*x,b*t,rest,last,left)
        else:c['gcd']+=1
        visit(C,b,rest+((p,x*p),),last,left)
    visit(A,A-1,(),cut,rank)
    print(A,cut,rank,dict(c),sorted(hits),flush=True)
    return hits
if __name__=='__main__':
    run(*map(int,sys.argv[1:]))
