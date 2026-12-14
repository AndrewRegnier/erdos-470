"""Check native coverage on synthetic exact hits and varied intervals."""
from fast36 import *
from random import Random
assert __debug__
L=10**36
c=Counter()
for u,v in [(23,29),(29,31),(37,61),(53,109),(131,137),(271,313)]:
    for i,j in [(1,1),(1,2),(2,1),(3,2),(2,3),(3,3)]:
        P=u**i*v**j
        H=sigma(u,u**i)*sigma(v,v**j)
        if H%2 or gcd(H,P)>1:continue
        for E in [2,22]:
            b=(E//2*pow(H//2,-1,P))%P+2*P
            a=(b*H-E)//(2*P)
            if a*P>L:continue
            D=2*a-b
            assert b*H==2*a*P+E and D>0 and b//D<u
            if i+j>=3:
                assert scan(a,b,u,u,E)==u
                c['powers']+=1
            else:
                try:wide(a,b,D,u,u,L//a,E,Counter())
                except AssertionError as ex:assert ex.args==((a,u,v),)
                else:raise ValueError('missed pair')
                c['wide']+=1
rng=Random(470)
for step in range(150):
    a=rng.randrange(10**9,10**15)
    lo=rng.randrange(23,5000)
    hi=lo+500
    b=2*a-rng.randrange(1,2*a//lo)
    E=rng.choice([2,22])
    got=set(filtered(a,b,lo,hi,L//a,E,Counter()))
    need=set()
    for u in range(lo,hi+1):
        if not prime(u):continue
        for w,h in powers(u,1,L//a//u):
            S=b*h
            d=2*a*w-S
            if d<=0:break
            v=S//d+1
            if (w>u and (S-E)%d==0) or (v>u and a*w*v*v<=L and (S-E)%v==0):
                need.add(u)
    assert need==got
    c['ranges']+=1
print(c)
