"""Independent interval and small excess checks for the supports from squareall."""
from squareall import rows
from math import prod,gcd,isqrt
from heapq import merge
from itertools import product
from collections import Counter
assert __debug__

def sums(ds):
    intervals=[(0,0)]
    for d in ds:
        pairs=[]
        for l,r in merge(intervals,((a+d,b+d) for a,b in intervals)):
            if not pairs or l>pairs[-1][1]+1:
                pairs.append([l,r])
            else:
                pairs[-1][1]=max(r,pairs[-1][1])
        intervals=[tuple(pair) for pair in pairs]
    return intervals

def prime_factors(n):
    for p in range(2,isqrt(n)+1):
        if n%p==0:
            yield p
            while n%p==0:n//=p
        if p*p>n:break
    if n>1:yield n

def inspect(L):
    m=prod(L)**2
    ds=sorted(prod(row) for row in product(*[(1,p,p*p) for p in L]))
    assert ds.pop()==m
    T=sum(ds)
    S=T+m
    assert S==prod(p*p+p+1 for p in L)
    I=sums(ds)
    c,h=next((l,r) for l,r in I if l<=T//2<=r)
    assert c+h==T and 5*(h-c+1)>=2*m
    assert all(l-r<=16 for (_,r),(l,_) in zip(I,I[1:]))
    for p in L:
        w=h-c+1
        for t in sorted([m]+[p**3*d for d in ds if d%p and d<m//p**2]):
            assert t<=w
            w+=t
        assert 3*(w-(h-c+1))>=p*m
    holes=[e for e in range(1,c,2) if not any(l<=e<=r for l,r in I)]
    leftover=[]
    for e in holes:
        if e%gcd(m,S):continue
        if any((-2*e)%p and pow(-2*e,(p-1)//2,p)!=1 for p in prime_factors(S)):continue
        # Every prime common to S and e must divide the candidate.
        if S%e==0:continue
        leftover.append(e)
    return holes,leftover

if __name__=='__main__':
    c=Counter()
    for start,first in [([3],11),([],5)]:
        for L,(_,expected) in rows(start,first):
            holes,remaining=inspect(L)
            assert sorted(e for e in holes if e>31)==expected
            c['checks']+=1
            if remaining:
                print(L,remaining)
                c['exceptional']+=1
    print(c)
