"""Independent integer certificate checker. No FLINT or lattice code."""
from math import gcd
import json
from oddnew import factors
assert __debug__

def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                out[i+j]+=x*y
    return out

def check(k):
    R=2**28
    g=[1]+[i%2 for i in range(1,2*k)]
    c=0
    for a,b in json.load(open(f'pade{k}.json')):
        L=len(a)
        assert len(b)+k==L and any(b)
        assert all(type(x)==int for x in a+b)
        assert sum(abs(x)*R**i for i,x in enumerate(a))+2**15*R**(k-1)*sum(abs(x)*R**i for i,x in enumerate(b))<R**L
        # Recover sqrt(G(4x)) by ordinary power series arithmetic.
        f=[1]
        for i in range(1,L):
            v=g[i]*4**i-sum(f[j]*f[i-j] for j in range(1,i))
            assert v%2==0
            f.append(v//2)
        assert mul([x*4**i for i,x in enumerate(b)],f)[:L]==[x*4**i for i,x in enumerate(a)]
        h=mul(a,a)
        for i,x in enumerate(mul(mul(b,b),g)):
            h[i]-=x
        assert not any(h[:L])
        c=gcd(c,next(x for x in h if x))
    while c%2==0:
        c//=2
    print(k,L,c,flush=True)
    assert c<=10**9
if __name__=='__main__':
    import sys
    for k in range(24,int(sys.argv[1])+1,24):
        if all(p%8 in (1,7) for p in factors(k-1)+factors(2*k+1)):
            check(k)
