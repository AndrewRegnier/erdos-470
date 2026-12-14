"""Rational margin checks and exact identities for oddgroups.md."""
from fractions import Fraction as F
from math import gcd,prod
from squaremesh import powers,sigma
assert __debug__
d=F(3,14)
w=F(1,2)-2*d
assert w==F(1,14)
assert 3*d<1
assert F(3,4)*(d+w)==d
assert 3*w==d and F(1,2)-3*d/2+w/2==d
assert 2*(d-2*(d+w)/3)<w
assert d-2*(d+w)/3+3*d/2<F(1,2)
assert d/(1-d)<1-d
for z in (d,d+w,3*d/2):
    assert min(z,F(1,2)-z,1-2*z)+ (w/2 if z>d+w else 0)>=d
for k in (3,4):
    bound=F(1,2)+(F(k,2)-2-d)/(k+2)
    assert bound==({3:F(5,14),4:F(13,28)}[k])
    assert 2>=(k-1)*d and 3>(k+1)*d
    hits=checks=0
    for s in range(400,1201):
        for b in range(s//k+1):
            cost=F(1200-s,2)-b*d+min(max(0,2*s-1200),s-F(2*(s-b),k-1))
            assert cost<=1200*bound
            checks+=1
            hits+=cost==1200*bound
    assert hits==1
    print(k,'scales',checks,'equality points',hits,'bound',bound)
# Check deletion and progression on exact odd input, including non-target offsets.
cases=positive=0
for n in range(3,150000,2):
    ps=list(powers(n))
    singles=[p for p,a in ps if a==1]
    if len(singles)<3:continue
    E=sigma(ps)-2*n
    M=prod(p**a for p,a in ps if a%2==0)
    S=sigma([(p,a) for p,a in ps if a%2==0])
    assert (2*M*(n//M)+E)%S==0
    if gcd(n,sigma(ps))==1:
        assert n//M%S==(-E*pow(2*M,-1,S))%S
    q,r=singles[-2:]
    V=n//(q*r)
    s=sigma(ps)//((q+1)*(r+1))
    D=2*V-s
    assert (D*q-s)*(D*r-s)==2*V*s-D*E
    if E>0:positive+=1
    cases+=1
print('deletions',cases,'positive excess',positive)
# Normalize a near-square by log P in units of 1/168. Test the
# difficult case with the two largest blocks totalling below d.
triples=0
for a in range(12,36):
    for b in range(12,a+1):
        if a+b>=36:continue
        for c in range(12,b+1):
            if a+b+c<=48:continue
            for small in range(36-a-b):
                assert 2*small<12
                assert a+b+c+small<84
                assert a+b+c<=54
                assert 84-(a+b+c)+6>=36
                triples+=1
print('three-block margins',triples)
