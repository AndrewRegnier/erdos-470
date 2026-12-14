"""Exact postprocessing and independent local tests for pellthree.md."""
from fractions import Fraction as F
from math import gcd,isqrt,prod
from pathlib import Path
assert __debug__
def primes(n):
    return [p for p in range(2,n+1) if all(p%i for i in range(2,isqrt(p)+1))]
def sigma(x):
    return sum(d+x//d for d in range(1,isqrt(x)+1) if x%d==0)-isqrt(x)*(isqrt(x)**2==x)
def logbounds(x):
    t=(x-1)/(x+1)
    assert 0<t<1
    lo=2*sum(t**j/j for j in range(1,80,2))
    return lo,lo+2*t**81/(81*(1-t*t))
small=[]
for q in range(5,100001,2):
    M=(3*q*q+4*q+3)//2
    if isqrt(M)**2==M:
        assert sigma(M)!=3*q*q+q-1
        small.append(q)
print('small bases rejected',small)
assert {j for j in range(1,24,2) for q in range(1,24,2) if q%3==2 and (q*q+q+1)%8 in (1,7) and (j*(q*q+q+1)+q)%24==2}=={3}
assert all((x*x-8*27*y*y+26*82)%169 for x in range(169) for y in range(169))
tests=0
for r in primes(2000)[3:]:
    assert (pow(-5,(r-1)//2,r)==1)==(r%20 in (1,3,7,9))
    # Direct orbit and exponentiation by repeated multiplication.
    a,b=1,0
    orbit=[]
    while True:
        orbit.append((a,b))
        a,b=(5*a+12*b)%r,(2*a+5*b)%r
        if (a,b)==(1,0):break
    g=gcd(720720,len(orbit))
    h=len(orbit)//g
    for i,(a,b) in enumerate(orbit):
        if (a-b)%r:continue
        x,y=orbit[i%g]
        x,y=(-x+6*y)%r,(x-y)%r
        u,v=1,0
        for _ in range(h):u,v=(x*u+6*y*v)%r,(x*v+y*u)%r
        assert v==0
        tests+=1
print('orbit implications',tests)
S=[r for r in primes(71) if r not in (2,5)]
rho=F(1,5)*prod(F(r-1,r) for r in S)
error=4*2**len(S)
assert rho<F(64,1000) and error==1048576
base=Path(__file__).parent
head=(base/'pellthree.log').read_text().split()
tail=(base/'pellthreetail.log').read_text().splitlines()[-1].split()
assert int(head[1])==10**7 and int(head[3])==720720 and int(tail[0])==10**10
assert int(head[5])+int(tail[2])==455052511
mass=F(int(head[11]),int(head[13]))+F(int(tail[6]),int(tail[8]))
a=F(64,1000)
upper=mass+F(error+1,10**10)+a*logbounds(1+F(2*10**9,10**10)/a)[1]
lower=logbounds(F(19999,10000))[0]
assert upper<F(6929,10000)<F(693,1000)<lower
print('mass',float(mass),'upper',float(upper),'lower',float(lower))
