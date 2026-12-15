"""Small exact stress test of the empty interval (sigma(w), q)."""
from math import isqrt
def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n)+1))
def divisors(n):
    return sorted({z for d in range(1,isqrt(n)+1) if n%d == 0 for z in (d,n//d)})
hits = 0
for a in range(2,15):
    w = 2**a
    S = sum(divisors(w))
    for x in range(2,min(S,512),2):
        y,e = divmod(S*S,x)
        q,r = S+x,S+y
        if not (e and q<r and prime(q) and prime(r)):
            continue
        N = w*q*r
        sig = lambda b,c,d: (2**(b+1)-1)*(c+1 if c else 1)*(d+1 if d else 1)
        E = sig(a,q,r)-2*N
        assert S<E<q and E==S+e
        assert sig(a-1,q,r)<N and sig(a,0,r)<2*w*r and sig(a,q,0)<2*w*q
        if N<10**7:
            ds=divisors(N)[:-1]
            assert sum(ds)-N==E and sum(d for d in ds if d<=E)<E
        if hits<8:
            print('w q r N E',w,q,r,N,E)
        hits+=1
print('even primitive examples',hits)
