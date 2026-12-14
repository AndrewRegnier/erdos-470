"""Finite checks for supportpower.md. The asymptotic proof is separate."""
from math import gcd,isqrt
from fractions import Fraction as F
from collections import Counter
assert __debug__
def primes(n):
    table=bytearray([1])*(n+1)
    for i in range(2,isqrt(n)+1):
        if table[i]:table[i*i::i]=bytes((n-i*i)//i+1)
    return [i for i in range(2,n+1) if table[i]]
ps=primes(2000)
# Direct roots and the lift rule, including 2 and the ramified prime.
counts=Counter()
for l in ps[:16]:
    for r in ps[:45]:
        roots=[x for x in range(r) if sum(pow(x,i,r) for i in range(l))%r==0]
        if r==l:
            assert roots==[1]
            if r!=2:
                assert all(sum(pow(1+j*r,i,r*r) for i in range(l))%(r*r) for j in range(r))
            counts['ramified']+=1
        else:
            assert len(roots)==(l-1 if (r-1)%l==0 else 0)
            for x in roots:
                assert sum(pow(x+j*r,l,r*r)==1 for j in range(r))==1
                counts['lifts']+=1
# Explicit log weights approximated only for reporting. Verify lower
# bound on ordered off-diagonal mass as an integer inequality on logs
# measured in arbitrary equal units. Allow total above minimum.
for l in range(2,100):
    for weight in range(4*(l-1),8*l):
        assert weight**2-weight>=12*(l-1)**2
        counts['mass']+=1
# Root packing threshold and the minimum sum of a list of lengths.
for s in range(1,501):
    for l in (128*s*s,128*s*s+1,137*s*s,256*s*s):
        k=(l-1)//(4*s)
        assert (k+1)*(k+2)//2>l and 2*k*s<l-1
        counts['packing']+=1
    for n in (1,s,s+1,2*s-1,2*s+1,10*s+3):
        q,t=divmod(n,s)
        assert 2*s*(s*q*(q+1)//2+(q+1)*t)>=n*n
        counts['budget']+=1
for k in range(1,1001):
    eps=F(k,1000)
    delta=eps/100000
    assert 5*delta<F(1,4)
    assert (4-eps+delta)/2<2-eps/4
    assert 10**7*delta**2<eps/8
    counts['margins']+=1
# Direct check of CRT event counts for two distinct small prime powers.
for l in (2,3,5,7):
    moduli=[r**a for r in ps[:20] if r!=l and (r-1)%l==0 for a in (1,2) if r**a<200]
    for u in moduli:
        for v in moduli:
            if u>=v or gcd(u,v)!=1:continue
            assert sum(sum(pow(x,i,u*v) for i in range(l))%(u*v)==0 for x in range(u*v))==(l-1)**2
            counts['crt']+=1
print(sorted(counts.items()))
