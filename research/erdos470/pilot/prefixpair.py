"""Exact boundary and local controls for prefixpair.md. No asymptotic claims."""
from fractions import Fraction as F
from math import gcd,prod
from itertools import combinations
from squaremesh import powers, sigma
assert __debug__

w=F(21,113)
c=2+3*w
assert 1+2/c==F(515,289) and c/(2*c+4)==F(289,1030)
ymax=F(6,7)
assert 5*(c-ymax)>8*ymax
for x,y in [(1+w-ymax,ymax),((1+w)/2,(1+w)/2),(ymax,ymax)]:
    for loss in (x/3,(4*x+y-c)/3):
        for line in (0,(3*y-c)/2):
            assert x+y+x/6-loss-line>1
assert w>F(1,6) and 3*(1-w)<c and c>F(5,2)
amax=1-2*(1+w)/3
assert 4*(amax-w)<w and amax-w<w/4
for a in (w,amax):
    assert w-3*a/7>=3*(F(3,2)*(1-a)-1-w)
    assert 2*w>=3*(F(3,2)*(1-a)-1-w)
for k in (3,4,5):
    end=1-F(k,k+1)*(1+w)
    assert end<w
    for n,lo,hi in [(3,0,F(24,1000)),(2,F(24,1000),F(55,1000)),(1,F(55,1000),end)]:
        if lo>end:continue
        for a in (lo,min(hi,end)):
            assert 2**n*a<w+a
            assert n*(w+a)-(2**n-2)*a>=3*(F(k+1,k)*(1-a)-1-w)
print('affine endpoints passed',w,c,amax)

roots=large=0
for v in range(3,30000,2):
    ps=[(p,2*a) for p,a in powers(v)]
    S=sigma(ps)
    d=2*v*v-S
    if d<=0 or gcd(S,v)>1:continue
    for p,e in ps:
        if e==2:
            r=2*(v//p)**2-d*p
            assert r and r%(p*p+p+1)==0
            large+=1
    for i in range(1,len(ps)+1):
        for sub in combinations(ps,i):
            h=sigma(sub)
            u=prod(p**(e//2) for p,e in sub)
            assert gcd(d,h)==gcd(2*u*u,h)==1
            assert (v//u)**2%h==d*pow(2*u*u,-1,h)%h
            roots+=1
print('unit roots',roots,'square divisibility',large)

# A medium scale can never coexist with small scales totaling a minus w or more.
cases=0
for a in range(1,25):
    for W in range(18,22):
        for s in range(W,a):
            for j in range(1,W):
                for k in range(1,W):
                    if j+k>=a-W and s+j+k>=a:
                        t=s+j if s+j>=a else s+j+k
                        assert a<=t<a+W
                        cases+=1
print('greedy crossings',cases)
