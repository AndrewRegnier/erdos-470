"""Exact controls for powerflip.md. No floating-point membership tests."""
from uniformflip import prime, divisors, sums, gap
from fractions import Fraction as F
from math import prod
from itertools import combinations
assert __debug__

def example():
    w=70
    rs=[331,503,521]
    h=prod(rs)
    m=w*h
    S=sum(divisors(w))
    assert gap(w)==1 and S>2*w
    assert all(prime(p) and w%p for p in rs)
    D=h-S*(prod(r+1 for r in rs)-h)
    assert D==2581 and m==6071999710
    ds=divisors(w)
    for r in rs:ds+=[r*d for d in ds]
    assert len(set(ds))==len(ds)==64 and all(m%d==0 for d in ds)
    B=33606
    assert B**5>m**2
    # Independent bitset and interval representations. The full range
    # for fresh multipliers uses only weights below the largest target.
    target=B*D
    fresh=[d for d in ds if d<=target]
    I=sums(fresh)
    assert any(a<=2*D and b>=target for a,b in I)
    bits=1
    for d in sorted(fresh):bits|=bits<<d
    # Intersect the inverted set with the entire requested interval.
    assert ((~bits)>> (2*D)) & ((1<<(target-2*D+1))-1)==0
    for p in [2,5,7]+rs:
        Z=[d for d in ds if d%p and d<=D*p]
        A=1
        for d in Z:A|=A<<d
        assert (A>>(p*D))&1 and any(a<=p*D<=b for a,b in sums(Z))
    print('even weird base',m,'undershoot',D,'all multipliers 2 through',B,'repeated primes',6)

def grids():
    # Test the power window using rational products directly.
    for X in [500,1000,2000]:
        primes=[p for p in range(X,2*X+1) if prime(p)]
        # Targets 1+z/X, z=2.10,...,2.20. Compare with the product
        # in a relative interval from 1+1/Y to 1+2/Y above it.
        lo,hi=X*X,X**3
        while hi-lo>1:
            mid=(lo+hi)//2
            if mid**20<X**41:lo=mid
            else:hi=mid
        Y=hi
        counts=[0]*11
        for a,b,c in combinations(primes,3):
            num=(a+1)*(b+1)*(c+1)
            den=a*b*c
            # 100 X (num/den-1) rounds down to at most the target.
            z=100*X*(num-den)//den+1
            if 210<=z<=220 and (Y+1)*100*X*num<=(100*X+z)*den*Y<=(Y+2)*100*X*num:
                counts[z-210]+=1
        print('triples',X,counts)
        assert min(counts)>0

def margins():
    # h = frequency exponent relative to X. Bound all exponent
    # margins via their linear endpoints on [0,1.065].
    for h in [F(0),F(213,200)]:
        assert h/2-F(62,100)<=-F(7,100)
        assert h/3-F(1,2)<=-F(14,100)
        assert (h+F(15,100)+F(1,2))/2-1<=-F(14,100)
    lam=F(59,40)
    assert 1/(lam-1)-1/lam>1
    assert F(205,100)/(3+1/(lam-1))>F(2,5)
    print('phase, deletion and size margins passed')

if __name__=='__main__':
    margins()
    example()
    grids()
