"""Small exact checks of the aggregate counting argument."""
from math import gcd,isqrt
assert __debug__
X=2**16
sig=[0]*(X+1)
rad=[1]*(X+1)
for d in range(1,X+1):
    prime=d>1 and sig[d]==1
    for n in range(d,X+1,d):
        sig[n]+=d
        if prime: rad[n]*=d
E=[s-2*n for n,s in enumerate(sig)]
minimal=set()
first={}
perfect=set()
for n in range(1,X+1):
    if E[n]==0:perfect.update(range(n,X+1,n))
    if E[n]>0 and n not in first and n not in perfect:
        minimal.add(n)
        for m in range(n,X+1,n):first.setdefault(m,n)
assert all(E[n]!=2 for n in perfect)
for n in range(1,X+1):
    if E[n]>0 and n not in perfect:
        w=first[n]
        assert E[n]>=n//w*E[w]
print('primitive abundant',len(minimal),'multiples covered',len(first))
for ceiling in (2**10,2**13,2**16):
    L=2*(ceiling.bit_length()-1)
    selected=set()
    for v in range(1,ceiling+1):
        if rad[v]**2<=ceiling and (v*v*L)**2>=ceiling*rad[v]**2:
            selected.add(v)
    target={n for n in minimal if n<=ceiling and n*n>=ceiling}
    witnesses={v*t for v in selected for t in range(1,ceiling//v+1) if gcd(v,t)==1}
    assert target<=witnesses
    for Y in (2,26,100):
        recovered=set()
        for v in selected:
            g=gcd(2*v,sig[v])
            mod=sig[v]//g
            inv=pow(2*v//g,-1,mod)
            for i in range(1,Y//g+1):
                start=(-i*inv)%mod or mod
                for t in range(start,ceiling//v+1,mod):
                    if gcd(t,v)==1 and sig[t]*sig[v]-2*v*t==i*g:recovered.add(v*t)
        assert recovered=={n for n in witnesses if 0<E[n]<=Y}
        assert {n for n in target if E[n]<=Y}<=recovered
    print('X',ceiling,'chosen divisors',len(selected),'primitive targets',len(target),'Y=2,26,100 all matched')
