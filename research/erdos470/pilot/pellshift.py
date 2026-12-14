"""Finite periodic sieve for small shifts in lastpower.md."""
from math import isqrt,gcd
import sys
assert __debug__
def unit(c):
    a0=isqrt(c)
    n,d,a=0,1,a0
    x,y,z,w=1,0,0,1
    while True:
        x,y,z,w=a*x+z,a*y+w,x,y
        if x*x-c*y*y==1:return x,y
        n=d*a-n
        d=(c-n*n)//d
        a=(a0+n)//d

def seeds(c,u):
    # 1-4c negative. Balance both embeddings by unit powers.
    L=isqrt((4*c-1)*(u+1)//(2*c))
    for y in range(1,L+1):
        t=c*y*y+1-4*c
        if t>=0 and isqrt(t)**2==t:
            for x in {isqrt(t),-isqrt(t)}:yield x,y

def passes(c,x,y,m):
    if (x-1)%gcd(2*c,m):return False
    n=m//gcd(m,2*c)
    if n==1:return True
    k=(x-1)//gcd(m,2*c)*pow(2*c//gcd(m,2*c),-1,n)%n
    if n%2==0 and k%2==0:return False
    if n%8==0 and (c*k*k+k)%8:return False
    if m%4==0 and y%4!=2:return False
    B=c*k*k+k+1
    s=2*B+k
    q=(2*c*k+2)*(s+1)-(2*c-1)
    S=2*B-1
    if gcd(s*q,n)>1:return False
    for p in (3,5,7):
        if m%(p**2)==0 and y%p==0 and y%(p*p)!=0:
            if S%gcd(n,p*p+p+1):return False
    return True

def test(c):
    if isqrt(c)**2==c:return
    u,v=unit(c)
    assert u*u-c*v*v==1
    base=list(seeds(c,u))
    assert base
    survivors=0
    for x,y in base:
        h=1
        ok={0}
        for m in [16*c,117,775,2793,3,5,7]:
            i,j=x%m,y%m
            good=set()
            for l in range(1,5001):
                if passes(c,i,j,m):good.add(l-1)
                i,j=(u*i+c*v*j)%m,(v*i+u*j)%m
                if i==x%m and j==y%m:break
            else:raise AssertionError("period")
            if not good:ok=set();break
            assert len(ok)*(l//gcd(l,h))<1000000
            new=h*l//gcd(h,l)
            ok={a for b in ok for a in range(b,new,h) if a%l in good}
            h=new
            if not ok:break
        survivors+=bool(ok)
    print(c,u,len(base),survivors,flush=True)
if __name__=='__main__':
    for c in range(3,int(sys.argv[1]),2):test(c)
