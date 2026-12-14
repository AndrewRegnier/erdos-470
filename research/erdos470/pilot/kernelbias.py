"""Exact controls on inert roots and weighted character products."""
from collections import Counter
from fractions import Fraction as F
from math import factorial,prod
from itertools import product
from evenlength import prime,leg,disc,sf
assert __debug__
K=[k for k in range(3,501,2) if sf(k)==k]
checks=0
for ell in (3,5,7,11):
    for r in range(ell+1,250,ell):
        if not prime(r):continue
        roots=[q for q in range(2,r) if pow(q,ell,r)==1]
        assert len(roots)==ell-1
        for q in roots:
            assert sum(q**i for i in range(3*ell))%r==0
        for k in K:
            if leg(disc(-k),r)!=-1:continue
            assert all((k*x*x+1)%r for x in range(r))
            checks+=len(roots)
print('inert root and kernel combinations',checks)
P=[r for r in range(5,100) if prime(r) and r%3==1]
j=4
a=Counter(prod(t) for t in product(P,repeat=j))
S=sum(F(1,r) for r in P)
assert sum(F(v,n) for n,v in a.items())==S**j
assert sum(F(v*v,n) for n,v in a.items())<=factorial(j)*S**j
# Separate the log-sized blocks. Test exact fourth powers with zeros too.
for k in K:
    chi={r:leg(-k,r) for r in P}
    blocks=Counter()
    for n,v in a.items():
        m=n
        c=1
        for r in P:
            while m%r==0:
                c*=chi[r]
                m//=r
        assert m==1
        blocks[n.bit_length()]+=F(c*v,n)
    z=sum(F(chi[r],r) for r in P)
    assert sum(blocks.values())==z**j
    assert z**(2*j)<=len(blocks)*sum(b*b for b in blocks.values())
print('kernels',len(K),'prime pool',len(P),'ordered tuples',len(P)**j,'distinct products',len(a))
