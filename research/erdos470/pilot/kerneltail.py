"""Exact small controls for the rough-kernel character sieve."""
from evenlength import leg,prime,sf
from fractions import Fraction as F
from itertools import product
from math import prod
from collections import Counter
assert __debug__
checks=Counter()
for ell in [2,3,5,7,11]:
    for r in range(ell+1,110,ell):
        if not prime(r) or r==2:continue
        roots=[a for a in range(2,r) if pow(a,ell,r)==1]
        assert len(roots)==ell-1
        for q in roots:
            for j in [1,2,3]:
                assert sum(pow(q,i,r) for i in range(j*ell))%r==0
                checks['geometric roots']+=1
        for n in range(1,151,2):
            if n%r==0:continue
            for E in range(1,2*r+1):
                if (2*n+E)%r:continue
                d=sf(2*sf(n)*E)
                assert leg(-d,r)==1
                checks['local squares']+=1
# Direct expansion against the integer interval, including nonunits.
for ell,P in [(2,[5,7,11,13]),(3,[7,13,19]),(5,[11,31,41])]:
    h=ell-1
    for X in [101,1601]:
        for j in (1,2,3):
            raw=sum(sum(F(h*leg(-d,r),r) for r in P)**(2*j) for d in range(X,2*X))
            diagonal=F(0)
            for t in product(P,repeat=2*j):
                if all(v%2==0 for v in Counter(t).values()):
                    diagonal+=F(h**(2*j),prod(t))
            variance=sum(F(h*h,r*r) for r in P)
            assert diagonal <= (2*j*variance)**j
            assert raw <= X*diagonal + (h*len(P))**(2*j)
            checks['moments']+=1
print(dict(checks))
