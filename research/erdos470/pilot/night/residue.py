"""Small-excess filter for fully specified supports, independent of running trees."""
import run
import six_distinct as sd
from functools import lru_cache
from math import prod,gcd,lcm
from collections import Counter
from itertools import product
import json
from pathlib import Path

@lru_cache(8192)
def orbit(q,s,w,op,m):
    states=set()
    while (s,w) not in states:
        states.add((s,w))
        if not op:break
        for _ in range(2 if op==2 else 1):
            w=w*q%m
            s=(s+w)%m
    return states

def residues(f,m):
    values={(1,1)}
    for q,s,w,op in f:
        local=orbit(q%m,s%m,w%m,op,m)
        values={(a*c%m,b*d%m) for a,b in values for c,d in local}
    return {(a-2*b)%m for a,b in values}

@lru_cache(40000)
def order(x,p):
    assert x%p
    y=x%p
    d=1
    while y!=1:
        y=y*x%p
        d+=1
    return d

@lru_cache(8192)
def divisors(S):
    return tuple(p for p in range(3,1000,2) if S%p==0 and sd.is_prime(p))

def subgroup(f,n,holes):
    fixed=prod(s for q,s,w,o in f if not o)
    for p in divisors(fixed):
        if n%p==0:continue
        d=lcm(*(order(q if o is True else q*q,p) for q,s,w,o in f if o))
        target=pow(-2*n,d,p)
        holes={e for e in holes if pow(e,d,p)==target}
        if not holes:break
    return holes

def screen(f):
    n=prod(w for q,g,w,o in f)
    s=prod(g for q,g,w,o in f)
    if s>=2*n:return 'nondeficient'
    if prod(q if o else g for q,g,w,o in f)<=2*prod(q-1 if o else w for q,g,w,o in f):return 'deficient'
    if sd.palette(3,0,f,n,s):return 'old palette'
    if sd.parity_refinement(3,0,f,n,s,True) is not None:return "old refinement"
    full=tuple((q,w) for q,g,w,o in f)
    c,hi,cap,bits=sd.quick_ranges(full)
    if c>cap or hi!=s-n-c or hi<c or not sd.palette(3,0,f,n,s,conditional_divisor=max(2,c)):return 'no interval'
    h=gcd(2*n,prod(g for q,g,w,o in f if not o))
    holes={t for t in range(h,c,h) if not (bits>>t)&1}
    if not holes:return 'no holes'
    holes=subgroup(f,n,holes)
    if not holes:return 'subgroup'
    for m in [4,3,8,5,7,9,11,13,16,19,23,29,31,37,41]:
        allowed=residues(f,m)
        holes={e for e in holes if e%m in allowed}
        if not holes:return 'excluded at '+str(m)
    return 'unresolved'

def sample():
    # A neighborhood of the observed rank7 frame at node 8,010,000.
    ps=(3,7,11,19,211,42403)
    counts=Counter()
    for exps in product((12,13,14),(1,),(6,7,8),(3,),(2,3,4),(1,)):
        for opens in [(False,False,False,False,True,True),(True,False,False,False,True,True)]:
            base=tuple((p,(p**(a+1)-1)//(p-1),p**a,o) for p,a,o in zip(ps,exps,opens))
            n=prod(w for p,g,w,o in base)
            s=prod(g for p,g,w,o in base)
            if s>=2*n:continue
            q=max(42403,s//(2*n-s))
            q-=(q+1)%2
            for j in range(10):
                q=sd.next_prime(q)
                for op in (True,2):
                    w=q if op is True else q*q
                    f=base+((q,(q*w-1)//(q-1),w,op),)
                    counts[screen(f)]+=1
    return counts
if __name__=='__main__':
    counts=sample()
    print(counts)
