"""Arithmetic checks and finite prime-law controls for firstmass."""
import firstmass as f
from fractions import Fraction as F
from math import prod
from itertools import product
from contextlib import redirect_stdout
import io
assert __debug__
assert len(f.ps)==78498 and f.ps[-1]==f.END+1
# Independently mark composites by smallest factor.
least=[0]*(f.END+1)
primes=[]
for i in range(2,f.END+1):
    if not least[i]:
        least[i]=i
        primes.append(i)
    for p in primes:
        if p>least[i] or i*p>f.END:break
        least[i*p]=p
assert primes[1:]==f.ps[:-1]
U=f.UNIT
for i,p in enumerate(primes[1:]):
    assert f.survive[i+1]*p>=f.survive[i]*(p-1)
    assert (f.reach[i+1]-f.reach[i])*p>=U
    assert (f.mu[i]-f.mu[i+1])*p*p>=U
assert f.mu[-1]*f.END>=U
print('odd primes and outward steps',len(primes)-1)
tests=0
for i in (0,1,2,8,47,500,5000,70000,len(f.ps)-1):
    p=f.ps[i]
    for d in range(1,121):
        w=10**19+d
        m=d*p+1
        s=2*m-d*d
        exact=F(w)
        for j in range(24):
            den=F(2*m-s,2*m)-F(j,p)
            if den<=F(f.mu[i],U):break
            exact*=F(f.mu[i],U)/den
        assert exact<=f.score(w,m,s,i)<=w
        tests+=1
print('rational moment controls',tests)
# Lower bounds from finite cores. Once the core is abundant and has no
# nondeficient divisor <=X, arbitrary later primes are safe if they exceed X.
# Otherwise explicitly require absence of primes through X.
support=primes[1:9]
states=[]
for exps in product(range(3),repeat=len(support)):
    n=prod(p**a for p,a in zip(support,exps))
    sigma=prod(sum(p**j for j in range(a+1)) for p,a in zip(support,exps))
    if sigma<=2*n:continue
    states.append(n)
for X in (100,945,2000,5000,10000):
    candidates=[]
    for n in range(1,X+1,2):
        if any(n%d==0 for d in candidates):continue
        if sum(d for d in range(1,n+1) if n%d==0)>=2*n:candidates.append(n)
    low=prod(F(p-1,p) for p in primes if p<=X)*sum(F(1,n) for n in states if all(n%d for d in candidates))
    with redirect_stdout(io.StringIO()):
        high=F(f.bound(X,5000),U)
    assert 0<low<=high
    print('threshold',X,'lower',float(low),'upper',float(high))
