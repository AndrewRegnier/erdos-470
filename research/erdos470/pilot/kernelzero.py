"""Finite checks of signs, scale packing, and removing imprimitive factors."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from evenlength import leg,prime,disc,sf
assert __debug__
# Rational majorant for t^2 exp(-t) at a geometric sequence of scales.
# t<=1 costs t^2, t>1 costs 6/t by the third exponential term.
for a,b in product(range(1,32),repeat=2):
    t=F(a,b)
    assert sum(min((2**j*t)**2,6/(2**j*t)) for j in range(30))<14
# For rho=1-u+iv the real part of -(1+x-rho)^(-2)
# is positive only when v^2>(x+u)^2.
n=0
for x,u,v,R in product(range(1,9),range(15),range(-30,31),range(8,33,4)):
    d=(x+u)**2+v*v
    s=F(v*v-(x+u)**2,d*d)
    if s>0:assert abs(v)>x
    if u*u+v*v>=R*R:
        assert abs(s)<=F(4,(R+u)**2+v*v)
    n+=1
print('scale checks',31**2,'zero comparisons',n)
# Character orthogonality for small twists using count of powers of a generator.
checks=0
for ell in [3,5,7,11,13]:
    h=ell-1
    g=next(i for i in range(2,ell) if len({pow(i,j,ell) for j in range(h)})==h)
    logs={pow(g,j,ell):j for j in range(h)}
    for r in range(3,500,2):
        if not prime(r) or r==ell:continue
        m=h//gcd(logs[r%ell],h)
        assert sorted((j*logs[r%ell])%h for j in range(h))==sorted(list(range(0,h,h//m))*(h//m))
        assert (m==1)==(r%ell==1)
        checks+=1
print('twist orthogonality',checks)
# Triviality on the progression is possible only at the conductor exception.
checks=0
for k in range(1,120):
    if k!=sf(k):continue
    d=disc(-k)
    for ell in (3,5,7,11):
        if abs(d)==ell:continue
        assert any(prime(r) and leg(d,r)==-1 for r in range(ell+1,100000,ell) if r%2)
        checks+=1
print('nonprincipal examples',checks)
