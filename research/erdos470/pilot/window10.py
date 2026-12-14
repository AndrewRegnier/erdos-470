"""Exact arithmetic controls for window10.md, not a proof of the counting estimates."""
from fractions import Fraction as F
from math import gcd
assert __debug__
d=F(3,14)
w=F(1,2)-2*d
assert w==F(1,14)
assert 1+2*d==F(10,7)
assert F(9,10)>4*d and F(9,10)<1-F(1,7)/2
assert F(5,6)*F(1,5)==F(1,6)
assert (F(1,2)-d)*F(3,4)==d
assert 3*w==d and 3*d<1
assert d-F(2,3)*(F(1,2)-d)==F(1,42)<w/2
assert min(F(1,2)-d,F(1,2)-3*d/2,1-3*d)+w/2==d
pairs=triples=0
for i in range(100,300):
    for j in range(100,i+1):
        t=i+j
        if t>400:
            assert t-j*F(1,2)>=300
            pairs+=1
        if t>=300: continue
        for k in range(100,j+1):
            z=t+k
            assert z>=300
            if z<=400:continue
            assert 300-t<50 and min(z,700-z,1400-2*z)+50>=300
            triples+=1
print('grid denominator 1400, pairs',pairs,'triples',triples)
tests=0
for u in range(3,502,2):
    s=sum(i for i in range(1,u*u+1) if u*u%i==0)
    # Res(G,F) = (2u²)^2 F(1/u)F(-1/u).
    res=4*((2*u*u-s*(u*u+1))**2-(s*u)**2)
    assert res>0
    for q in range(3,400,2):
        assert res%gcd(2*(u*u*q*q-1),2*u*u*q*q-s*(q*q+q+1))==0
        tests+=1
print('resultant controls',tests)
