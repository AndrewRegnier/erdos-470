"""Check the large jump criterion without enumerating any composite tail scales."""
from math import isqrt
from hashlib import sha256
from pathlib import Path
assert __debug__
def prime(x):
    return x>=2 and all(x%i for i in range(2,isqrt(x)+1))
assert sha256(Path('jump209.py').read_bytes()).hexdigest()==Path('jump209.log').read_text().split()[0]
for m in [315,1155]:
    sums=1
    for t in range(1,m):
        if m%t==0:sums|=sums<<t
    R=sums.bit_length()-1
    S=R+m
    assert all(sums>>i&1 for i in range(3,R-2))
    assert all((sums>>i)&3 for i in range(R))
    ps=[x for x in range(S+1,S+1601) if prime(x)]
    margins=[]
    for start in range(32):
        n,s=m,S
        tail=[]
        for t in ps[start:]:
            if s*(t+1)>=2*n*t:break
            tail.append(t)
            n*=t
            s*=t+1
        assert s<2*n and s*(t+1)>2*n*t
        a,b,Q=tail[0],tail[3],tail[-1]
        assert S+1<a<b and Q<a*a
        L=3
        delta=b-a
        assert 0<delta<=R-2*L+1
        j=2*L+max(0,(a-(R-2*L+1)+delta-1)//delta)
        assert j<=R
        B=L+a*j+delta*L
        W=R*(1+a+b)+1-2*B
        assert W>=m and W+m>=m*a and W+m+m*a>=m*b
        assert W+m*(1+a+b)>=2*Q and m*(1+a+b)+1>=2*B
        assert len(tail)*R>=2*Q and a*R>=m
        assert B<a*a
        margins.append((B,len(tail)*R-2*Q))
    print(m,len(margins),'B range',min(margins)[0],max(margins)[0],'min slack',min(x[1] for x in margins))
