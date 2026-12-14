"""Odd almost-perfect search by size. Run with assertions and python-flint."""
from math import gcd,isqrt
from collections import Counter
from functools import lru_cache
from flint import fmpz
from sys import argv
from ranknext import possible,factors,prime
from almostbox import good,nxt
assert __debug__
@lru_cache(100000)
def local(h):
    return good(h) and all(r%8 in (1,7) for r,a in factors(h))
def search(X,three,k,cap):
    c=Counter()
    def visit(n,s,last,left,hs):
        c['nodes']+=1
        if c['nodes']>cap:raise OverflowError((n,last,left))
        d=2*n-s
        lo=max(last+2,s//d+1)
        if n*lo**(2*left)>X:return
        if left==1:
            q=2*n//d
            if q<lo or (s+1)%q or not prime(q):return
            w=q*q
            while n*w<=X:
                assert 2*n*w-s*((q*w-1)//(q-1))!=1,(n,q,w)
                w*=q*q
            return
        if n**3>X and not possible(n,s,-1,hs,isqrt(X//n),c):return
        if left==k and three:
            lo=hi=3
        else:
            hi=min((2*left+1)*n//d,int(fmpz(X//n).root(2*left)))
            if lo>hi:return
            t=lo-1
            if (2*n*t**left-s*lo**left)*lo**(2*left)>=t**left:return
        if hi-lo>1000000:raise OverflowError(('wide',n,last,left,lo,hi))
        c['span']+=hi-lo+1
        for q in range(lo|1,hi+1,2):
            if s%q==0 or not prime(q):continue
            m=n*q**(2*left-2)
            w=q*q
            while m*w<=X:
                h=(q*w-1)//(q-1)
                if s*h>=2*n*w:break
                if gcd(h,n)==1 and local(h):
                    visit(n*w,s*h,q,left-1,hs+(h,))
                w*=q*q
    visit(1,1,1 if three else 3,k,())
    print(three,k,c,flush=True)
if __name__=='__main__':
    x,t,cap=map(int,argv[1:])
    X=10**x
    last=1 if t else 3
    m=1
    for k in range(1,10000):
        last=nxt(last)
        m*=last*last
        if m>X:break
        if k>=(7 if t else 11):search(X,t,k,cap)
