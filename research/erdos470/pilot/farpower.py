"""Binary polynomial and integer controls for farpower.md."""
from collections import Counter
from itertools import product
assert __debug__

def mul(p,q):
    v=0
    while q:
        if q&1:v^=p
        q>>=1
        p<<=1
    return v

def divide(p,q):
    z=0
    while p.bit_length()>=q.bit_length():
        i=p.bit_length()-q.bit_length()
        z^=1<<i
        p^=q<<i
    return z,p

def rev(p,n):
    return int(format(p,'0%db'%(n+1))[::-1],2)

C=Counter()
for b in range(2,10):
    for a in range(2,12):
        for L in range(1<<b,2<<b):
            if L.bit_count()%2==0:continue
            power=geom=1
            for _ in range(a):
                power=mul(power,L)
                geom^=power
            for t in range(a*b-1,a*b+17):
                C['candidate']+=1
                G,r=divide(1^(power<<t),geom)
                if r or G!=rev(G,t):continue
                assert L==1<<b
                T=t+a*b
                assert T%((a+1)*b)==0
                C['reciprocal']+=1

for b,a,k in product(range(2,101),range(2,40),range(2,41)):
    T=(a+1)*b*k
    H=T&-T
    u=T//H
    if u>1 and (a+1)*b%u and a*b>H:continue
    if a%2==0 and k==2:
        C['exception_scales']+=1
        continue
    assert H>=4
    if u>1 and (a+1)*b%u==0:
        assert H//4>=(b&-b) if a%2==0 else H//4>=((a+1)*b&-((a+1)*b))//2
    count=1 if u==1 else u-1 if (a+1)*b%u or b%u==0 else u-__import__('math').gcd(u,b)
    assert count*H//2>b+1
    C['degrees']+=1

for l,a,f in product((3,5,7,11,13,17,19,23,29),range(2,8),range(2,300,2)):
    g,d=divmod(f*l**a,(l**a-1)//(l-1))
    if not 0<d<f//2 or g<=(l-1)*d:continue
    K=g-f*(l-1)
    assert K>0 and g-(l-1)*d==K*l**a and K*l**(a-1)<=f
    C['integer']+=1
print(dict(C))
