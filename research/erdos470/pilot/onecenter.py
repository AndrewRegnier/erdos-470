"""Exact controls for the single-center argument. No witness search claimed."""
from fractions import Fraction as F
from itertools import combinations,product
from math import prod
from bisect import bisect_left
from second import check
assert __debug__
check()
m=4*10**88
h=4426397269208420140782
assert F(8,10)*m/(F(998,1000)*(m-h))+F(64,100)*h*h/(F(998,1000)**2*m**3)<F(81,100)
rel=F(81,100)*F(h*h,m*m)+2*h/(F(998,1000)*m**4)
assert rel<F(11,10**135)
print('relative upper bound',float(rel))
def divisors(f):
    return sorted(prod(row) for row in product(*([p**j for j in range(a+1)] for p,a in f)))
cases=0
for ps in combinations((3,5,7,11,13,17,23,41,113,347,997),4):
    for exps in [(1,1,1,1),(2,1,2,1),(1,3,1,2)]:
        f=list(zip(ps,exps))
        ds=divisors(f)
        for z in ds[1:-1]:
            p=next(p for p in ps if z%p==0)
            u=divisors([(q,a) for q,a in f if q<p])
            j=bisect_left(ds,z)
            if u[-1]>p:
                i=bisect_left(u,p)
                assert u[i-1]*z//p<=ds[j-1]<z<ds[j+1]<=u[i]*z//p
            else:
                scales=[d*(z//q) for q in ps if z%q==0 for d in u]
                assert len(scales)==len(set(scales)) and max(scales)<z
                assert sum(ds[:j])>=sum(scales)
            cases+=1
print('divisor comparisons',cases)
hits=tests=0
for a in range(3,31,2):
    for U in range(a,10*a+1,2*a):
        for q in range(U,2*U+1,2):
            d=q+1-U
            n=(2*U-a)*q
            for r in range(n//(2*d)-2,n//(2*d)+3):
                E=2*(U-1)*(q+1)*(r+1)-2*U*q*r
                good=(a-2)*q+2*(U-1)<E<a*q
                assert good==(r==n//(2*d) and n%(2*d)!=0)
                hits+=good
                tests+=1
print('floor comparisons',tests,'inside open interval',hits)
# Test the odd-multiple fringe calculation in scaled parameter models.
fringe=0
for g in (21,23,55,101):
    for a in range(501,1000,2):
        M=a*g
        R=M-2*g
        for v in range(g,2*M,2*g):
            assert (19<=v<=R-19 or v in (R,M) or
                    M+19<=v<=M+R-19 or 199*M+1900<=100*v)
            fringe+=1
print('fringe comparisons',fringe)
