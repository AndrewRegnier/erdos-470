"""Finite arithmetic controls for nestedcount.md, no asymptotic certification."""
from fractions import Fraction as F
from math import gcd,isqrt,prod
from itertools import combinations
from squaremesh import powers,sigma
assert __debug__
half=F(1,2)
prev=F(1,5)
for step in range(10):
    theta=1/(F(11,2)-prev)
    L=half-theta
    assert F(1882,10000)<theta<prev
    assert (F(7,2)-prev)*theta/2==L
    assert F(3,2)-7*theta<theta
    assert 2*theta-L>0 and theta/2>F(3,4)*(L-theta)
    assert L-theta<2*theta
    assert 2*theta**2-11*theta+2<0
    prev=theta
print('tenth iteration',prev,float(prev))
# Directly enumerate the normalized crossing inequalities on a rational grid.
theta=F(942,5000)
L=half-theta
old=F(189,1000)
assert (F(7,2)-old)*theta/2>=L
rows=0
for i in range(1,158):
    b=F(i,1000)
    for u in range(2*i,313-i):
        r=F(u,1000)
        t=L-r
        if r+2*b<=2*theta or t<b:continue
        assert b>3*t/4 and t<=L-theta
        assert r+b+(half-old)*b>=L
        rows+=1
assert rows
print('crossing endpoints',rows)
pairs=roots=0
for v in range(3,30000,2):
    ps=list(powers(v))
    # Include nontrivial squarefree parts by making some exponents odd.
    for parity in (0,1):
        full=[(p,2*a-(parity and p%4==3)) for p,a in ps]
        N=prod(p**a for p,a in full)
        S=sigma(full)
        e=S-2*N
        evens=[(p,a) for p,a in full if a%2==0]
        for size in range(len(evens)+1):
            for tail in combinations(evens,size):
                z=prod(p**(a//2) for p,a in tail)
                U=N//(z*z)
                M=S//sigma(tail)
                g=gcd(2*U,M)
                assert (2*U*z*z+e)%M==0 and g<=2*gcd(N,S)
                assert gcd(z*z,M//g)<=gcd(N,S)
                roots+=1
        for q,r in combinations([p for p,a in evens if a==2],2):
            m=N//(q*r)**2
            P=q*r
            s=q+r
            A=(q*q+q+1)*(r*r+r+1)
            d=2*m-S//A
            h=2*m*(s-1)-d*P
            assert h*A==2*m*(q**3+r**3-1)+e*P
            assert ((3*d+h)*s-h)*2*m==d*d*(s*s+s+1)-h*d*(s-1)+h*h+e*d
            pairs+=1
print('congruences',roots,'pair identities',pairs)
