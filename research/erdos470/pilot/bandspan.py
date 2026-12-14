"""Finite interval certificates using primes and shared-factor products."""
from bisect import bisect_right
from math import isqrt
def primes(P):
    s=bytearray([1])*(2*P)
    for p in range(2,isqrt(2*P)+1):
        if s[p]:
            s[p*p::p]=bytes(len(range(p*p,2*P,p)))
    return [p for p in range(P,2*P) if s[p]]
def test(P,L,shape):
    d=len(L)
    assert len(set(L))==d and L==sorted(L)
    # Use one quarter for an exact prime-only central interval.
    A=L[::4]
    B=L[1::4]
    C=L[2::4]
    digits=1
    for p in A:digits|=digits<<p
    S=sum(A)
    holes=((1<<(S//2+1))-1)&~digits
    R=holes.bit_length()
    W=S-2*R
    assert W>=2*P
    # Incorporate all other singleton primes.
    W+=sum(L)-S
    total=sum(L)
    used=set()
    for r in reversed(C):
        if W>=4*P*P:break
        t=W//(2*P)
        gap,a,b=max((B[bisect_right(B,x+t)-1]-x,x,B[bisect_right(B,x+t)-1]) for x in B)
        assert 0<gap*r<=W and b-a==gap
        assert r*a not in used and r*b not in used
        used.update([r*a,r*b])
        W+=r*gap
        R+=r*a
        total+=r*(a+b)
    assert total==2*R+W and W>=4*P*P
    print(P,shape,d,len(used)//2,R,W)
if __name__=='__main__':
    assert __debug__
    for P in (4096,8192,16384):
        L=primes(P)
        test(P,L,'full')
        test(P,L[:len(L)//2],'cluster')
        test(P,L[:len(L)//4]+L[-(len(L)//4):],'split')
