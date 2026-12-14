"""Finite controls for splitdecode.md. No asymptotic claim is machine proved."""
from fractions import Fraction as F
from itertools import accumulate, combinations_with_replacement
from collections import Counter
from math import prod
assert __debug__
stats=Counter()
# For all short sorted log profiles test the summed inequality and
# the choice of indices on both sides. Use an additive slack for saturation.
for x in combinations_with_replacement(range(1,10),6):
    s=[0,*accumulate(x)]
    C=max(x[j]-s[j] for j in range(len(x)))
    g=[min(a,b-a) for a,b in zip(x,x[1:])]
    for i in range(1,len(x)):
        assert sum(g[:i])>=s[i+1]-x[0]-sum(s[:i])-i*C
        stats['telescoping']+=1
        for mask in range(1<<i):
            loss=0
            for c in range(2):
                side=[j for j in range(i) if (mask>>j)&1==c]
                if not side:continue
                missing=sum(x[j] for j in range(side[-1]) if (mask>>j)&1!=c)
                loss+=missing
            assert loss<=s[i-1]
            stats['partitions']+=1
# Exact index intervals at every linear prime in a primitive abundant integer.
N=250000
sig=[0]*(N+1)
primes=[[] for _ in sig]
for p in range(1,N+1):
    prime=p>1 and not primes[p]
    for n in range(p,N+1,p):
        sig[n]+=p
        if prime:primes[n].append(p)
for n in range(2,N+1):
    if sig[n]<=2*n or any(sig[n//p]>=2*(n//p) for p in primes[n]):continue
    ps=[p for p in primes[n] if n%(p*p)]
    a=n//prod(ps)
    for p,q in zip(ps,ps[1:]):
        P=1<<(p.bit_length()-1)
        Q=1<<(q.bit_length()-1)
        k=len(ps)
        assert p<=2*k*a
        # Compare against every integer in the same bin satisfying the
        # rational interval. It is contiguous so endpoint division suffices.
        D=2*a-sig[a]
        assert D>0
        lo=max(P,sig[a]//D+1)
        bot=D*Q-2*k*a
        hi=min(2*P-1,sig[a]*Q//bot if bot>0 else 2*P-1)
        assert lo<=p<=hi
        assert hi-lo+1<=min(P,1+F(8*k*P*P,Q))
        a*=p
        stats['index']+=1
    stats['primitive']+=1
def f(t):return t**3-t*t-2*t+1
l,u=F(18019377,10**7),F(18019378,10**7)
assert f(l)<0<f(u)
def logbounds(x):
    a=(x-1)/(x+1)
    v=2*sum(a**i/i for i in range(1,41,2))
    return v,v+2*a**41/(41*(1-a*a))
assert F(849094,10**6)<1/(2*logbounds(u)[1])<1/(2*logbounds(l)[0])<F(849095,10**6)
assert 1-logbounds(u)[1]/logbounds(F(2))[0]>F(15,100)
print(dict(stats))
print('growth in (1.8019377,1.8019378), coefficient in (.849094,.849095)')
