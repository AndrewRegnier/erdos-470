"""Finite mechanism checks for cutoffrate.md, standard Python."""
from math import prod, isqrt
from itertools import product
from fractions import Fraction as F
from collections import Counter

assert __debug__
def powers(x):
    out=[]
    for p in range(2,isqrt(x)+1):
        if x%p: continue
        t=1
        while x%p==0:
            t*=p
            x//=p
        out.append((p,t))
    if x>1:out.append((x,x))
    return out

def sig(f):
    return prod((p*t-1)//(p-1) for p,t in f)

def pseudo(f):
    ds=[1]
    for p,t in f:
        old=ds[:]
        while t>1:
            ds.extend(t*d for d in old)
            t//=p
    target=sum(ds)-2*max(ds)
    if target<0:return False
    b=1
    for d in ds:
        if d<max(ds) and d<=target:b|=b<<d
    return bool((b>>target)&1)

def verify():
    c=Counter()
    for n in range(2,25001):
        F0=powers(n)
        if sig(F0)<2*n:continue
        good=pseudo(F0)
        for i in range(len(F0)):
            f=F0[:i]
            s=sig(f)
            m=prod(t for p,t in f)
            z=sum(F(1,p) for p,t in F0[i:])
            if good and not pseudo(f):
                assert (s+1)*z>=1
                c['lost gap']+=1
            if s>=2*m:continue
            assert z*2*m>=1
            c['deficient']+=1
            if m==1:continue
            delta=F(2*m-s,m)
            H=1/delta
            if H<1:continue
            # Test the complementary interval covering sqrt(H) from below.
            L=2*len(F0)
            assert any(V*V<=H and (m//r*L)**2>=H
                for mask in product([0,1],repeat=i)
                for V in [prod(t for bit,(p,t) in zip(mask,f) if bit)]
                for r in [prod(p for bit,(p,t) in zip(mask,f) if not bit)])
            c['interval']+=1
    print(dict(c))

def stopcheck():
    # Truncate independent prime valuations at one to make a small exact model.
    ps=[p for p in range(2,32) if len(powers(p))==1 and powers(p)[0][0]==p]
    paths=[]
    for bits in product([0,1],repeat=len(ps)):
        weight=prod(1 if bit else p-1 for p,bit in zip(ps,bits))
        vals=[sum(p.bit_length() for p,bit in zip(ps,bits) if p<=2**j and bit) for j in range(6)]
        paths.append((weight,vals))
    mass=prod(ps)
    assert sum(w for w,v in paths)==mass
    means=[sum(w*v[j] for w,v in paths) for j in range(6)]
    for b in range(5):
        residual=survive=large=both=0
        for w,v in paths:
            hit=next((j for j in range(1,6) if v[j]<j-b),None)
            t=hit or 5
            residual+=w*(mass*v[t]-means[t])
            survive+=w*(hit is None)
            large+=w*(v[-1]>=10)
            both+=w*(hit is None and v[-1]>=10)
        assert residual==0 and both*mass>=survive*large
    print('weighted paths',len(paths),'barriers',5)
if __name__=='__main__':
    verify()
    stopcheck()
