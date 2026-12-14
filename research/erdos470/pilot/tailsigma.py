"""Exact finite checks of loss accounting and sigma divisibility."""
from math import prod
from fractions import Fraction as F
from itertools import product
assert __debug__
for r,m in [(2,845),(3,259),(5,34)]:
    assert (F(11547,10000)+F(m,1000))**(r-1)<2
def val(x,r):
    n=0
    while x%r==0:
        x//=r
        n+=1
    return n
primes=[11,13,17,19,23,29,31,37,41]
runs=0
# Use decreasing rational proxy 1/p, integer cost p, and lambda=1/Y^2.
for Y in [22,28,36]:
    l=F(1,Y*Y)
    for exps in product(range(3),repeat=len(primes)):
        pairs=list(zip(primes,exps))
        s=prod(sum(p**j for j in range(a+1)) for p,a in pairs)
        left=sum(F(1,p)-l*p for p,a in pairs if not a and p<=Y)
        left+=l*sum(p*(a-1) for p,a in pairs if a)
        right=sum(F(1,p)-l*p for p in primes if p<=Y)
        right+=sum(l*a*p-F(1,p) for p,a in pairs if a)
        assert left<=right
        for r in [2,3,5,7]:
            hits=sum(a==1 and (p+1)%r==0 for p,a in pairs)
            assert val(s,r)>=hits
        runs+=1
print('proxy inequalities',runs,'valuation comparisons',4*runs)
