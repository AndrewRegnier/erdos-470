"""Exact controls for tailmoment.md, including small artificial cutoffs."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from math import prod, factorial
assert __debug__
c=Counter()
for exps in product(range(7),repeat=5):
    f=[(p,a) for p,a in zip((3,5,7,11,13),exps) if a]
    I=prod((F(p**(a+1)-1,(p-1)*p**a) for p,a in f),start=F(1))
    if I>=2 or not f: continue
    k=len(f)
    events=sorted((t,v) for p,a in f for t,v in
                  [(p,F(p,p-1)),(p**(a+1),1-F(1,p**(a+1)))])
    x=F(1)
    for t,v in events:
        D=x.denominator
        assert abs(2-x)*D>=1
        if t>64*k*D:
            assert abs(I-x)*2*D<1
            c['stop']+=1
        x*=v
        assert x.denominator<=D*t
        c['events']+=1
    assert x==I and 2*(2-I)*(64*k)**(4**k-1)>=1
    c['prefix']+=1
for w in product(range(5),repeat=6):
    for h in range(2,7):
        if sum(w)<=h*max(w): continue
        actual=factorial(h)*sum(prod(t) for t in combinations(w,h))
        assert actual >= (sum(w)-h*max(w))**h
        c['moment']+=1
# Use Y=T^8 and replace B by small test values to exercise both branches.
for e in product(range(4),repeat=5):
    powers=[r**j for r,j in zip((2,3,5,7,11),e) if j]
    for B in (2,5,9):
        big=[v for v in powers if v>B]
        for T in (8,16,32,64,128,256,512):
            if max(powers,default=1)>T or prod(big)<T: continue
            d=1
            for v in big:
                d*=v
                if d>=T: break
            assert T<=d<=T*T and prod(powers)%d==0
            c['group']+=1
print(sorted(c.items()))
