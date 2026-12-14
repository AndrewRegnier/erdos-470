"""Finite arithmetic checks for the concentration argument."""
from itertools import combinations, product
from math import prod,gcd,isqrt
from fractions import Fraction as F
assert __debug__
# K = (2/sqrt(3))*2^.55802, checked after raising to 50000.
assert 2**77901*10**50000>17**50000*3**25000
print('strict threshold > 17/10')
for c in (1,2):
    for i,j in product(range(32),repeat=2):
        if i%c or j%c:continue
        assert i+j+min(i,j)+gcd(i+1,j+1)-1>=c*(int(i+j>0)+3*int(i*j>0))
print('local weights through 31')
def primes(k):
    return [n for n in range(2,k+1) if all(n%p for p in range(2,isqrt(n)+1))]
# Exact ordered moments under independent prime divisibility.
P=primes(17)
for j in (1,2,3):
    moment=F()
    for mask in range(1<<len(P)):
        A=[p for i,p in enumerate(P) if mask>>i&1]
        prob=prod(F(1,p) if p in A else F(p-1,p) for p in P)
        total=sum(F(1,p) for p in A)
        ordered=prod(range(1,j+1))*sum(F(1,prod(row)) for row in combinations(A,j))
        if total>=F(j-1,min(P)):
            assert ordered>=prod(total-F(i,min(P)) for i in range(j))
        moment+=prob*ordered
    assert moment<=sum(F(1,p*p) for p in P)**j
print('ordered moment subset checks',3*2**len(P))
# For m=Cv with C the complete 13-smooth part, check all small errors
# and bound the harmonic sum over the corresponding residue classes.
L=100000
s=[0]*(L+1)
for i in range(1,L+1):
    for j in range(i,L+1,i):s[j]+=i
groups={}
for m in range(3,L+1,2):
    e=s[m]-2*m
    if not 0<abs(e)<=250:continue
    v=m
    for p in primes(13):
        while v%p==0:v//=p
    C=m//v
    if C==1 or v==1:continue
    assert (2*C*v+e)%s[C]==0
    groups.setdefault((C,e),[]).append(v)
nontrivial=0
for (C,e),vs in groups.items():
    Q=s[C]//gcd(2*C,s[C])
    assert all((v-vs[0])%Q==0 for v in vs)
    assert sum(F(1,v) for v in vs)<=F(1,vs[0])+sum(F(1,Q*j) for j in range(1,len(vs)))
    res=[v for v in range(vs[0],vs[0]+5*Q+1) if (2*C*v+e)%s[C]==0]
    assert res==[vs[0]+j*Q for j in range(6)]
    assert sum(F(1,v) for v in res)<=F(1,res[0])+sum(F(1,Q*j) for j in range(1,len(res)))
    nontrivial+=len(res)>1
print('progression groups',len(groups),'six-term congruence checks',nontrivial)
# Verify isolation of a prime when the remaining factor is fixed.
hits=0
P=primes(101)
for a in range(1,L,2):
    pp=[p for p in P if a%p and abs(s[a]*(p+1)-2*a*p)*3*101**2<=a*p]
    assert len(pp)<=1
    hits+=len(pp)
print('isolated primes',hits)
