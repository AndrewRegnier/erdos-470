"""Exact controls for threeone.md. Assertions required."""
from fractions import Fraction as F
from collections import Counter
from itertools import combinations_with_replacement, product
from math import gcd
assert __debug__
stats=Counter()
# Test the necessary parity pattern directly on values of polynomial coefficients.
def mul(p,q):
    out=[0]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):out[i+j]+=x*y
    return out
for exps in [(1,1,1),(1,2),(2,1)]:
    for ks in combinations_with_replacement(range(1,41),len(exps)):
        if gcd(*ks)!=1:continue
        W=sum(F(1,k) for k in ks)
        if W<=1:continue
        if W.numerator%2==0:continue
        slope=W.denominator*pow(W.numerator,-1,4)%4
        for cs in product((1,3),repeat=len(exps)):
            p=[2,slope];q=[1,slope]
            for c,k,e in zip(cs,ks,exps):
                z=[c,k];g=[c+1,k]
                if e==2:
                    z=mul(z,z)
                    g=[z[0]+c+1,z[1]+k,z[2]]
                p=mul(p,z);q=mul(q,g)
            stats['mod4']+=1
            if any((x-y)%4 for x,y in zip(p[1:],q[1:])):continue
            assert ks[0]==1
            if len(ks)==2:assert exps==(2,1) and ks[1]%2==0
            else:assert sum(k%2==0 for k in ks)==1 and any(k%4==0 for k in ks)
            stats['surviving']+=1
# Integer slopes, actual displacement and available first product width.
for k in range(1,35):
    for l in range(k,61):
        if (k%2)+(l%2)!=1 or (k%4 and l%4):continue
        for b,e in product(range(-8,9),repeat=2):
            if (k+b)%2==0 or (l+e)%2==0 or not b or not e or -1 in (b,e):continue
            gap=F(1,k)+F(1,l)
            if abs(b)>=2:T=(-1,F(1,k),0)
            elif e<0:T=(0,F(1,k),-F(1,l))
            elif k*e>k+l:T=(-1,0,F(1,l))
            else:
                assert b==1 and k>=4
                x,y=F(2*b+1-k,2*k),F(2*e+1-l,2*l)
                assert abs(x)<=F(1,2) and abs(y)<=F(1,2)
                assert x*x/k+y*y/l<gap*(1+F(1,k))*(1+F(1,l))/4
                stats['variance']+=1
                continue
            assert T[0]+k*T[1]+l*T[2]==0
            span=abs(b*T[1]+e*T[2])
            assert span-gap>=F(1,k*l)
            cost=abs(T[0])+k*abs(T[1])+l*abs(T[2])
            assert 1+k+l-cost>=k*(1+gap)+1
            stats['width']+=1
for k in range(2,100,2):
    w=F(1,k)
    assert w/(1+w)*((1+3*w)/2)**2<1
    assert 1+k-1>=1+w+F(1,2)
    stats['square']+=1
print(dict(stats))
