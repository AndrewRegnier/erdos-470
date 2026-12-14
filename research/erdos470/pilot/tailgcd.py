"""Check shifted edges and divisor-sum accounting. No asymptotic test."""
from math import gcd,prod,isqrt
from fractions import Fraction as F
assert __debug__
assert F(149,100)*F(676,1000)>1+F(6,1000)
assert F(1495,1000)<F(3,2)
assert 2*F(32,100)<F(66,100)-F(7,1000)
assert F(32,100)+F(66,100)<1
limit=2**18
spf=list(range(limit+2))
for p in range(2,isqrt(limit+1)+1):
    if spf[p]==p:
        for q in range(p*p,limit+2,p):
            if spf[q]==q:spf[q]=p
def factor(n):
    while n>1:
        yield spf[n]
        n//=spf[n]
def indexed(ps):
    return prod(p**j for p,j in ps),prod((p**(j+1)-1)//(p-1) for p,j in ps)
checks=edges=0
for B in (17,31,67,131,257,521,1031,2053):
    top=isqrt(B**3)
    ps=[p for p in range(B,top+1) if spf[p]==p]
    for k in range(6):
        powers={p:(1 if not k else (i+k)%7) for i,p in enumerate(ps)}
        a,s=indexed(powers.items())
        rec={q for p,j in powers.items() if j%2 for q in factor(p+1)
             if powers.get(q,0)}
        direct={q for q,j in powers.items() if j and any(powers.get(p,0)%2
                for p in range(2*q-1,top+1,2*q))}
        assert direct==rec
        g=gcd(a,s)
        assert g%prod(rec)==0
        for w,sw in [(1,1),(3,4),(15,24),(105,192)]:
            for t,st in [(1,1),(2147483647,2147483648)]:
                assert gcd(w*a,t)==1
                assert (sw*s*st-2*w*a*t)%g==0
                checks+=1
        edges+=len(rec)
print('gcd checks',checks,'receiver incidences',edges)
