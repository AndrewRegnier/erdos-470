"""Finite algebra and crossing tests for logpowers.md. Run without -O."""
from fractions import Fraction as F
from math import prod,gcd,isqrt
from collections import Counter
from crossmesh import factor as odd_factor,v,s
assert __debug__
def factor(n):
    assert n>0
    e=(n&-n).bit_length()-1
    if e: yield 2,e
    yield from odd_factor(n>>e)

C=Counter()
seen={}
for d in range(1,50000):
    ps=list(factor(d))
    if any(e>1 for p,e in ps): continue
    ratio=F(s(ps),d)
    assert ratio not in seen, (d,seen[ratio])
    seen[ratio]=d
C['distinct_indices']=len(seen)
for n in range(2,250000):
    ps=list(factor(n))
    S=s(ps)
    if S<=2*n:continue
    if any(S//s([(p,e)])*s([(p,e-1)])>=2*(n//p) for p,e in ps):continue
    C['primitive']+=1
    lin=[p for p,e in ps if e==1]
    H=n//prod(lin)
    if H**2>=n:continue
    seq=[H*prod(p for i,p in enumerate(lin) if mask>>i&1) for mask in range(2**len(lin))]
    for cutoff in (2,3,5,7,11,17,31,97):
        small=prod(p for p in lin if p<=cutoff)
        length=1<<sum(p<=cutoff for p in lin)
        for scale in (F(1),F(3,2),F(2)):
            if H**2*scale**2>=n:continue
            j=next(i for i,b in enumerate(seq) if b*b*scale**2>=n)
            V=seq[j-1]
            assert V*4*H*len(lin)*scale>=isqrt(n)
            end=((j-1)//length+1)*length
            top=seq[end-1]
            assert top==max(seq[j-1:end]) and top%small==0
            if top*top<n*scale**2:
                assert top<n and 0<(2*top-s(list(factor(top))))*cutoff<2*top*len(lin)
                C['short']+=1
            else:
                U=next(b for b in seq[j:end] if b*b>=n*scale**2)
                assert U<=4*H*len(lin)*scale*isqrt(n)*2
                assert {p for p in lin if p>cutoff and V%p==0}=={p for p in lin if p>cutoff and U%p==0}
                C['long']+=1
for a in [5,6,10,100,1000]:
    assert a+100*a-200*a<=5-a
    assert 12+a-15*a<=5-a
    assert 2*(803*a)+1<5000*a
    assert 204*a-300*a<5-a and 204*a-398*a<5-a
    assert F(69,100)*20*a>2*a+2
# Check the local weighted CRT factor without floating point.
for primes in [(2,),(2,3),(2,3,5),(2,3,5,7),(2,3,5,7,11)]:
    M=prod(primes)
    for lam in (1,2,3):
        values=[prod(F(1,r**lam) for r in primes if (d+1)%r==0) for d in range(1,M+1) if gcd(d,M)==1]
        assert sum(values)/len(values)==prod(1-(1-F(1,r**lam))/(r-1) for r in primes)
        C['means']+=1
print(dict(C))
# Independent check of the even-input fix and the local divisor sums.
direct=[0]*250000
for d in range(1,len(direct)):
    for m in range(d,len(direct),d):direct[m]+=d
for n in range(1,len(direct)):
    ps=list(factor(n))
    assert v(ps)==n and s(ps)==direct[n]
print('direct divisor sums',len(direct)-1)
