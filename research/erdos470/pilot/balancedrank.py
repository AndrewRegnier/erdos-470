"""Exact controls for balancedrank.md. Standard library only."""
from math import prod, gcd
from fractions import Fraction as F
from collections import Counter
from crossmesh import factor as odd_factor, v, s, step
assert __debug__
def factor(n):
    e=(n&-n).bit_length()-1
    if e: yield 2,e
    yield from odd_factor(n>>e)
def mass(n):
    return prod(r for p,e in factor(n) if p>7 and e==1
                for r in (2,3,5,7) if (p+1)%r==0)
stats=Counter()
N=500000
sig=[0]*(N+1)
for i in range(1,N+1):
    for j in range(i,N+1,i):sig[j]+=i
for n in range(2,N+1):
    if sig[n]<=2*n:continue
    ps=list(factor(n))
    assert v(ps)==n and s(ps)==sig[n]
    if any(sig[n//p]>=2*(n//p) for p,e in ps):continue
    lin=[(p,e) for p,e in ps if e==1]
    H=n//v(lin)
    if H*H>=n or not lin:continue
    B=1<<(H.bit_length()-1)
    if H*H>=n*B:continue
    k=len(lin)
    p,e,w,R,nextprod=step(lin,lambda x:(x*H)**2>=n*B)
    V=H*R*w
    U=H*nextprod
    t=n//V
    u=n//U
    assert V*V<n*B<=U*U and u*p==t*w
    assert U<=2*H*k*V
    assert mass(V)*mass(t)==mass(n)
    assert mass(u)*mass(U)==mass(n)
    j=len(list(factor(V//H)))
    d=V if 2*j>=k else H*u
    stats['predecessor' if 2*j>=k else 'complement']+=1
    assert gcd(d,n//d)==1 and d%H==0 and mass(d//H)<=mass(n)
    assert 2*len(list(factor(d//H)))>=k-1
    assert d*d*B*(4*k)**2>=n and d*d<=4*n*B
    assert (n//d)*d==n and sig[n]%sig[d]==0
    if H>1:stats['nontrivial_H']+=1
print(dict(stats))
for lam in [F(1,2),F(1,4),F(1,16)]:
    # Use integer surrogates for local weights to check CRT algebra exactly.
    S=(2,3,5,7,11)
    Q=prod(S)
    weight={r:1/(1+r*lam) for r in S}
    units=[a for a in range(1,Q) if gcd(a,Q)==1]
    val=sum(prod(weight[r] for r in S if (a+1)%r==0) for a in units)
    assert val==len(units)*prod(1-(1-weight[r])/(r-1) for r in S)
print('CRT residue checks',3*len(units))
# log 2 from the atanh series with geometric remainder
lo=2*sum(F(1,3**j*j) for j in range(1,40,2))
hi=lo+2*F(1,41*3**41)*F(9,8)
assert F(7213475,10**7)<1/(2*hi)<1/(2*lo)<F(7213476,10**7)
print('coefficient enclosure',float(1/(2*hi)),float(1/(2*lo)))
