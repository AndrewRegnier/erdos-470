"""Finite controls for the Frobenius sieve. No assertions about prime distribution."""
from math import gcd, isqrt, prod
from collections import Counter
assert __debug__
def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]
def mul(a,b,D,p):
    x,y=a
    z,w=b
    return ((x*z+D*y*w)%p,(x*w+y*z)%p)
def power(a,e,D,p):
    t=(1,0)
    while e:
        if e&1:t=mul(t,a,D,p)
        a=mul(a,a,D,p)
        e//=2
    return t
def local(j,x,y):
    D=8*j
    n=-(j-1)*(3*j+1)
    assert x*x-D*y*y==n
    hits=Counter()
    for p in primes(3000):
        if D*n%p==0:continue
        s=1 if pow(D,(p-1)//2,p)==1 else -1
        # alpha/bar(alpha)=alpha^2 / norm(alpha)
        a,b=mul((x,y),(x,y),D,p)
        u=pow(n,-1,p)
        delta=a*u%p,b*u%p
        assert power(delta,p-s,D,p)==(1,0)
        assert (delta==(1,0))==(y%p==0)
        for l in (3,5,7,11,13,17):
            if (p-s)%l:continue
            bad=power(delta,(p-s)//l,D,p)!=(1,0)
            if y%p==0:assert not bad
            hits[s,bad]+=1
    return hits
total=Counter()
for j,x,y,u,v in [(3,-2,1,5,1),(51,-50,5,101,5)]:
    assert u*u-8*j*v*v==1
    for _ in range(18):
        total.update(local(j,x,y))
        x,y=u*x+8*j*v*y,v*x+u*y
print('local tests by (quadratic sign, forbidden)',sorted(total.items()))
assert all(total[s,b]>0 for s in (-1,1) for b in (True,False))
for j in range(3,100000,24):
    a,b=(j-1)//2,(3*j+1)//2
    assert gcd(a,b)==1 and b%12==5 and isqrt(b)**2!=b
    assert gcd(8*j,b)==1
print('odd norm valuation checks',len(range(3,100000,24)))
# Enumerate automorphisms via images of the three field generators.
for d in (3,5,7,11,15,21,35,105):
    count=bad=0
    for s in (-1,1):
        for k in range(d):
            if gcd(k,d)>1:continue
            for a in range(d):
                count+=1
                bad+=(k-s)%d==0 and gcd(a,d)==1
    assert d*bad==count
    print('d, simultaneous exclusions, group size',d,bad,count)
# Test the uniform harmonic lower bound by clearing denominators.
from fractions import Fraction as F
for P in (10,30,42,210,2310,2*1000003):
    ratio=prod(F(r-1,r) for r in primes(100) if P%r==0)
    if P==2*1000003:ratio*=F(1000002,1000003)
    full=restricted=F(0)
    for n in range(1,401):
        full+=F(1,n)
        if gcd(P,n)==1:restricted+=F(1,n)
        assert restricted>=ratio*full
print('harmonic comparisons',6*400)
