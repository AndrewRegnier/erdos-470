"""Search A*v-(A-1)*sigma(v)=1 using coprimality-adjusted exponent boxes."""
from math import gcd
from collections import Counter
from functools import lru_cache
from flint import fmpz
from wideunit import after
import sys
assert __debug__

@lru_cache(200000)
def allowed(p,x,m):
    # x=p^a. Local divisibility at a forbidden exponent excludes it exactly.
    while gcd((x*p-1)//(p-1),m)!=1:x*=p
    return x

def run(A,cut,rank,cap=100000000):
    assert A>1 and A%2 and cut>=A and rank>0
    c=Counter()
    hits=set()
    def visit(C,b,free,last,left,rad):
        c['boxes']+=1
        if c['boxes']>cap:raise OverflowError(c)
        a,s,U,V=C,b,C,b
        box=[]
        for p,x in free:
            x=allowed(p,x,rad)
            box.append((p,x))
            a*=x
            s*=(p*x-1)//(p-1)
            U*=p-1
            V*=p
        if s>=a:return
        if not left:
            if a-s==1:
                hits.add(a//A)
                return
            if not free or a*(U-V)>U:return
        elif U>V:
            lo=max(last+1,a//(a-s))
            hi=left*U//(U-V)
            if hi<lo:return
            if left>1 or hi-lo<=2:
                p=after(lo-1)
                while p<=hi:
                    if left>1:
                        # Saturate at successive primes. Even the smallest
                        # completion must have product at least their product.
                        m,t=1,1
                        q=p
                        for j in range(left):
                            m*=q
                            t*=q-1
                            if j+1<left:q=after(q)
                        if a*m*(U*t-V*m)>U*t:break
                    if b%p:
                        visit(C,b,tuple(box)+((p,p),),p,left-1,rad*p)
                    p=after(p)
                return
        assert box
        p,x=min(box,key=lambda z:z[0]*z[1])
        box.remove((p,x))
        rest=tuple(box)
        visit(C*x,b*((p*x-1)//(p-1)),rest,last,left,rad)
        visit(C,b,rest+((p,p*x),),last,left,rad)
    visit(A,A-1,(),cut,rank,A)
    print(A,cut,rank,dict(c),sorted(hits),flush=True)
    return hits
if __name__=='__main__':run(*map(int,sys.argv[1:]))
