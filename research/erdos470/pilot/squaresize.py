"""Fixed-size odd excess square search for the remaining seven-prime rows."""
from fivecost36 import *
from squarefloors import allowed
from time import monotonic
@cache
def fits(q,j,E,p):
    return allowed(q,j,E,p)
def square(p,E,L):
    c=Counter()
    def visit(n,s,last,k):
        c[k]+=1
        d=2*n-s
        lo=max(last+2,s//d+1)
        if lo**(2*k)*n>L:return
        if k==1:
            q=s//d+1
            if q<lo or (s-E)%q or not prime(q):return
            for w,h in powers(q,2,L//n):
                assert s*h!=2*n*w+E,(n,q,w)
            return
        hi=(2*k*n-1)//d
        q=nextp(lo-1)
        while q<=hi and n*q**(2*k)<=L:
            if n%q and s%q:
                w=q*q
                j=2
                while n*w*q**(2*k-2)<=L:
                    h=sigma(q,w)
                    if s*h>=2*n*w:break
                    if gcd(n,h)==1 and fits(q,j,E,p):
                        visit(n*w,s*h,q,k-1)
                    w*=q*q;j+=2
            q=nextp(q)
    for n,s,lo,hi in triples(p,E,L):
        for q in [3,5,p]:
            w=n;j=0
            while w%q==0:j+=1;w//=q
            if not fits(q,j,E,p):break
        else:visit(n,s,p,4)
    return c
if __name__=='__main__':
    assert __debug__
    L=10**int(sys.argv[1])
    for p,es in cases.items():
        for e in es:
            if e%2:
                print('complete',p,e,L,square(p,e,L),flush=True)
