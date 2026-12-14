"""Check minimum digit layers and exact low holes."""
from sevenbranch_exact import *
def spectrum(f):
    divisors=[1]
    for p,a in f:divisors=[d*p**e for d in divisors for e in range(a+1)]
    divisors.sort()
    n=divisors.pop()
    t=g=0
    bits=1
    for d in divisors:
        g=max(g,d-t)
        t+=d
        bits|=bits<<d
    c=(~bits & ((1<<(t//2+1))-1)).bit_length()
    return n,t,c,g,tuple(i for i in range(1,c) if not bits>>i&1)

def verify(p,r,x,y):
    f=[(3,min(x,3)),(7,1),(p,1),(r,1)]
    n,t,c,g,holes=spectrum(f)
    W=t-2*c+1
    assert W*100>=74*n and g<=3 and c>=1
    for q,a in f:
        m,z,_,G,_=spectrum([(l,b) for l,b in f if q!=l])
        assert m*q**a==n
        assert 100*q*G<=74*m and 100*q*z>=26*m,(p,r,q,m,z,G)
    return holes
if __name__=='__main__':
    for p,r,x,y in strata():
        print(p,r,verify(p,r,x,y))
