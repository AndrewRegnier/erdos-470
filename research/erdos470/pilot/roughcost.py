"""Constant checks and finite illustration of the receiver sieve, not asymptotic evidence."""
from math import log,sqrt,isqrt,exp
from fractions import Fraction as F
from collections import Counter
assert __debug__
k=(25-sqrt(17))/38
assert .54939<k<.5494 and abs(.75*k+.25*sqrt(k*(1-k)/2)-.5)<1e-14
assert 2*30**2*exp(.75)<5000
c=F(1,10**7)
assert F(1,4)-F(1,12)-F(25,1000)-200000*c>F(1,10)
assert F(195,100)*F(52,100)>1
print('kappa',k,'cost',2**k)
N=2**20
spf=list(range(N+2))
for p in range(2,isqrt(N+1)+1):
    if spf[p]==p:
        for j in range(p*p,N+2,p):
            if spf[j]==j:spf[j]=p
def factors(n):
    while n>1:
        yield spf[n]
        n//=spf[n]
for X in (2**12,2**16,2**20):
    J=[s for s in range(X//2+1,X+1) if spf[s]==s]
    rec=Counter()
    total=0
    for s in J:
        fs=set(factors(s+1))
        big=[r for r in fs if r*r>X]
        assert len(big)<=1
        if big:
            r=big[0]
            assert (s+1)%r==0
            rec[r]+=1
            total+=log(r)
    assert all(count==sum(spf[j]==j for j in range(((X//2+1)//r+1)*r-1,X+1,r)) for r,count in rec.items())
    print(X,len(J),'primes',sum(rec.values()),'sources',len(rec),'receivers','log weight / interval',round(2*total/X,5))
