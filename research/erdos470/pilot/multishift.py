"""Local controls for multishift.md. All comparisons use integers or fractions."""
from fractions import Fraction as F
from itertools import product
from math import gcd,prod
from crossmesh import factor as odd_factor,step,v,s
from collections import Counter
assert __debug__
def factor(n):
    assert n>0
    e=(n&-n).bit_length()-1
    if e: yield 2,e
    yield from odd_factor(n>>e)

primes=(2,3,5,7)
def weight(p):
    return prod(r for r in primes if (p+1)%r==0)
M=prod(primes)
for a in (1,2,3):
    vals=[F(1,weight(p)**a) for p in range(1,M) if gcd(p,M)==1]
    assert sum(vals)/len(vals)==prod(1-(1-F(1,r**a))/(r-1) for r in primes)
print('CRT means',3,'units',len(vals))
C=Counter()
def mass(n):
    return prod(weight(p) for p,e in factor(n) if p>13 and e==1)
for n in range(2,150000):
    ps=list(factor(n))
    S=s(ps)
    if S<=2*n:continue
    if any(S//s([(p,a)])*s([(p,a-1)])>=2*(n//p) for p,a in ps):continue
    C['primitive']+=1
    linear=[(p,a) for p,a in ps if a==1]
    H=n//v(linear)
    if H*H>=n:continue
    for p,a,w,R,U in [step(linear,lambda x:(x*H)**2>=n)]:
        V=H*w*R
        U*=H
        g=gcd(H*w,s(list(factor(H*w))))
        assert p*g<2*H*w*len(linear)
        C['jumps']+=1
        if g>1:C['shared']+=1
        if p<=13:
            assert mass(V)==mass(U) and mass(n//V)==mass(n//U)
            C['transfers']+=1
        for d in [V,U,n//V,n//U]:
            mod=s(list(factor(d)))*mass(n//d)
            assert S%mod==0 and (S-2*n)%gcd(2*d,mod)==0
            C['moduli']+=1
print(dict(C))
for d in range(1,121):
    for b,Y in product((1,2,3,6,10,30),(1,2,7,31,100)):
        mod=s(list(factor(d)))*b
        X=500
        count=sum((2*d*t+e)%mod==0 for e in range(1,Y+1) for t in range(1,X//d+1))
        assert count*mod*d<=Y*(mod*d+X)
print('aggregate comparisons',120*6*5)
