"""Reproduce greedy prime separation and two all-divisor AP examples. Run serially."""
from decimal import Decimal, getcontext
from hashlib import sha256
from math import isqrt, prod
getcontext().prec=18
assert __debug__

def prime(n):
    assert 3<n<341550071728321 and n%2
    # Deterministic below the displayed bound for the first seven prime bases.
    d=n-1
    a=0
    while d%2==0:
        d//=2
        a+=1
    for p in [2,3,5,7,11,13,17]:
        x=pow(p,d,n)
        if x in (1,n-1): continue
        for _ in range(a-1):
            x=x*x%n
            if x==n-1: break
        else:
            return False
    return True

def run(m,L,M):
    S=sum(d+m//d for d in range(1,isqrt(m)+1) if m%d==0 and d*d!=m)
    if isqrt(m)**2==m: S+=isqrt(m)
    W=S-m-2*L+1
    assert M==0 or M>W
    print('m',m,'S',S,'W',W,'M',M,'target',Decimal(2*m)/S)
    ps=[]
    n=M*((2*m+M-1)//M)+1 if M else 2*m+1
    while len(ps)<4096:
        while not prime(n): n+=M or 2
        ps.append(n)
        n+=M or (W//2+1)*2
    assert ps[0]>2*m and all(b-a>W for a,b in zip(ps,ps[1:]))
    if M: assert all(p%M==1 for p in ps)
    # Compare exact integers at every binary search step.
    def ratio(k,sat):
        a=prod(p+1-sat for p in ps[:k])
        b=prod(p-sat for p in ps[:k])
        return a,b
    def over(k,sat):
        a,b=ratio(k,sat)
        return S*a>2*m*b
    for sat in (1,0):
        tag='saturated' if sat else 'squarefree'
        if not over(len(ps),sat):
            k=len(ps)
            print(tag,'prefix below threshold or equal',k,ps[0],ps[k-1],Decimal(ratio(k,sat)[0])/ratio(k,sat)[1])
            continue
        lo,hi=0,len(ps)
        while lo+1<hi:
            mid=(lo+hi)//2
            if over(mid,sat): hi=mid
            else: lo=mid
        k=hi
        a,b=ratio(k,sat)
        c,d=ratio(k-1,sat)
        assert S*a>2*m*b and S*c<2*m*d
        print(tag,'first crossing',k,ps[0],ps[k-1],Decimal(a)/b,
              'before',Decimal(c)/d,'sha256',sha256(','.join(map(str,ps[:k])).encode()).hexdigest())
        if not sat and M:
            # Explicit AP cases have small enough Q to verify primality by trial division.
            assert all(p%d for p in ps[:k] for d in range(2,isqrt(p)+1))
            print('AP primitive abundant tail checked by trial division')
for m,L,M in [(315,3,330),(1155,3,1170),(11385,23,0),(1301375075,16,0)]:
    run(m,L,0)
    if M: run(m,L,M)
