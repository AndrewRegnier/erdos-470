"""Size-limited exclusion in the last seven-prime excess-E case."""
from math import gcd,prod,isqrt
from flint import fmpz
from collections import Counter
from functools import cache
import sys
def sigma(p,w):return (p*w-1)//(p-1)
@cache
def prime(n):return bool(fmpz(n).is_prime())
@cache
def nextp(n):
    n=(n+1)|1
    while not prime(n):n+=2
    return n
def powers(p,a,b):
    w=p**a
    while w<=b:
        yield w,sigma(p,w)
        w*=p
def roots(limit,prefix,E):
    def rec(n,s,j):
        if j==4:
            yield n,s
            return
        p,a=prefix[j]
        for w,h in powers(p,a,limit//((prefix[-1][0]+2)**3*n)):
            if s*h>=2*n*w:break
            if E%gcd(2*n*w,s*h):continue
            yield from rec(n*w,s*h,j+1)
    yield from rec(1,1,0)
def rows(limit,c,prefix,E):
    for n,s in roots(limit,prefix,E):
        c['m']+=1
        d=2*n-s
        t=nextp(max(prefix[-1][0],s//d))
        while t*d<6*n and t**3*n<=limit:
            for w,h in powers(t,1,limit//(n*t*t)):
                a,b=n*w,s*h
                D=2*a-b
                if D<=0:break
                g=gcd(2*a,b)
                if E%g:continue
                lo=max(t+2,b//D+1)
                if a*lo*lo>limit:break
                yield a,b,D,g,lo,limit//a
            t=nextp(t)
def solve(a,b,D,g,lo,B,c,E):
    step=b//g
    if B<6*step:
        P=(-E//g*pow(2*a//g,-1,step))%step
        if P<lo*lo:P+=((lo*lo-P+step-1)//step)*step
        while P<=B:
            c['products']+=1
            if P%2 and gcd(P,a)==1:
                factors=[(int(p),i) for p,i in fmpz(P).factor()]
                assert all(prime(p) for p,i in factors) and prod(p**i for p,i in factors)==P
                if len(factors)==2 and min(factors)[0]>=lo:
                    assert b*prod(sigma(p,p**i) for p,i in factors)!=2*a*P+E,(a,P)
            P+=step
        return
    c['split']+=1
    hi=min((4*a-1)//D,isqrt(B))
    # Both remaining powers have exponent one.
    mod=D//g
    H=(E//g*pow(b//g,-1,mod)-1)%mod
    Hmax=hi+min(B//lo,b*(lo+1)//(D*lo-b))
    if H<2*lo:H+=((2*lo-H+mod-1)//mod)*mod
    while H<=Hmax:
        c['sums']+=1
        P=(b*(H+1)-E)//D
        disc=H*H-4*P
        if 0<=disc and P<=B and isqrt(disc)**2==disc:
            u=(H-isqrt(disc))//2
            v=H-u
            assert not (lo<=u<v and prime(u) and prime(v)),(a,u,v)
        H+=mod
    # One exponent at least two.
    if lo**3>B:return
    c['powerrows']+=1
    for u in candidates(lo,hi,B):
        c['primes']+=1
        for w,h in powers(u,1,B//u):
            S=b*h
            d=2*a*w-S
            if d<=0:break
            if w>u and (S-E)%d==0:
                v=(S-E)//d
                assert not (u<v and w*v<=B and prime(v)),(a,w,v)
            v=S//d+1
            if v<=u or w*v*v>B or (S-E)%v:continue
            if not prime(v):continue
            for W,s in powers(v,2,B//w):
                assert S*s!=2*a*w*W+E,(a,w,W)
def candidates(lo,hi,B):
    if hi**3>B:
        left,right=lo,hi
        while left<right:
            mid=(left+right+1)//2
            if mid**3<=B:left=mid
            else:right=mid-1
        hi=left
    if hi-lo<3000:
        yield from (u for u in range(lo|1,hi+1,2) if prime(u))
    else:
        from sevennewpair2 import segmented
        for start in range(lo,hi+1,1000000):
            yield from segmented(start,min(hi,start+999999))
if __name__=='__main__':
    assert __debug__
    limit=10**int(sys.argv[1])
    for p,r in [(11,19),(11,23),(11,29),(13,19),(13,23),(17,19)]:
        prefix=((3,1),(7,1),(p,1),(r,1))
        c=Counter()
        for row in rows(limit,c,prefix,6):
            c['rows']+=1
            solve(*row,c,6)
            if 2%row[3]==0:
                c['two']+=1
                solve(*row,c,2)
        print('complete',limit,p,r,c,flush=True)
