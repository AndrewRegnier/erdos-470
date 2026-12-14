"""Finite controls for densitylift.md. Run python3 -B densitylift.py."""
from collections import Counter
from fractions import Fraction as F
from math import prod
from splitlift import S, m, T, prime, sigma
assert __debug__

def discrepancy(q,H):
    # Exact maximum discrepancy over all intervals/shifts, in units 1/q.
    # Centered counts sum to zero, so wrapping gives the same absolute maximum.
    costs=[]
    for a in range(1,q):
        c=Counter(a*x%q for x in H)
        v=hi=lo=0
        for x in range(q):
            v+=q*c[x]-len(H)
            hi=max(hi,v)
            lo=min(lo,v)
        assert v==0
        costs.append(hi-lo)
    harmonic=sum(F(1,i) for i in range(1,(q+1)//2))
    energy=sum(x*x for x in Counter(x%q for x in H).values())
    assert sum(x*x for x in costs)<=q*q*harmonic**2*(q*energy-len(H)**2)
    return max(costs)

# Remove roughly one quarter of even the available sums.
D={x:S[x] for x in S if x%4!=2}
A=[x for x in D if 4*x<=m]
def witness(tail,r):
    s=tail[-1]
    n=m*prod(tail)
    total=(m+T)*prod(q+1 for q in tail)-2*n
    if total<=0:return
    if any(sigma(m//p)*prod(q+1 for q in tail)>=2*(n//p) for p in [3,5,7]):return
    if any((m+T)*prod(q+1 for q in tail if q!=p0)>=2*(n//p0) for p0 in tail):return
    e=total
    f=1
    used=[]
    def add(x,k):
        used.extend(f*k*d for d in D[x])
    for q in tail:
        if q==s or q==r:continue
        match=next(((a,b) for a in A for b in A if (e-a-r*b)%q==0),None)
        if match is None:return
        a,b=match
        add(a,1);add(b,r)
        f*=q
        e=(e-a-r*b)//q
    shift=200*e>201*m*r
    if shift:
        used.append(f*m*r)
        e-=m*r
    for b in D:
        if not e<=100*b*r<=99*e:continue
        for a in A:
            c,rem=divmod(e-a-r*b,s)
            if rem or c not in D:continue
            add(a,1);add(b,r);add(c,s)
            assert sum(used)==total and len(set(used))==len(used)
            assert all(0<x<n and n%x==0 for x in used)
            return shift

if __name__=='__main__':
    for q in [31,59,127,331,547]:
        print(q,'max q-scaled discrepancies',*[discrepancy(q,H) for H in
             (range(m//4+1),set(range(m//4+1))-D.keys(),set(range(m+1))-D.keys())])
    primes=[p for p in range(503,991) if prime(p)]
    results=Counter()
    for k in range(5,11):
        for i in range(len(primes)-k+1):
            tail=primes[i:i+k]
            for r in tail[:-1]:
                result=witness(tail,r)
                if result is not None:results[result]+=1
    assert results[True] and results[False]
    print('digits',len(D),'of',len(S),'verified choices by shift',results)
    assert 909+2*719-2000>300 and 2*(1820+455-1700)*1000>1043**2
