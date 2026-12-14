"""Seven-prime square search. Run via an independently compiled squarefast.cpp."""
from math import gcd,prod,isqrt
from functools import lru_cache
from collections import Counter
from flint import fmpz
from squarepair import candidates
from bisect import bisect_left
from sys import argv
assert __debug__
cache=lru_cache(50000)
@cache
def prime(p):
    return bool(fmpz(p).is_prime())

@cache
def factors(h):
    fs=fmpz(h).factor() if h<10**27 else fmpz(h).factor_smooth(25)
    assert prod(int(p)**a for p,a in fs)==h
    return tuple((int(p),a) for p,a in fs if prime(int(p)))

@cache
def local(q,w,E):
    s=(q*w-1)//(q-1)
    if gcd(s,15*E)!=1 or fmpz(-2*E).jacobi(s)!=1:return False
    if any(s%l==0 and pow(-2*E,(l-1)//2,l)!=1 for l in (7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97)):return False
    return all(pow(-2*E,(l-1)//2,l)==1 for l,a in factors(s))

def possible(n,s,E,hs,limit,c):
    # Search roots of (2n) z^2 = -E (mod s) by two lists of CRT signs.
    fs=Counter()
    for h in hs: fs.update(dict(factors(h)))
    M=prod(p**a for p,a in fs.items())
    if M<=limit:return True
    assert s%M==0
    c['crt']+=1
    r=-E*pow(2*n,-1,M)%M
    A=B=[0]
    for i,(p,a) in enumerate(fs.items()):
        u=int(fmpz(r%p).sqrtmod(p));v=p
        for _ in range(a-1):
            u+=v*((r-u*u)//v*pow(2*u,-1,p)%p)
            v*=p
        assert (u*u-r)%v==0 and u%p
        x=M//v*u*pow(M//v,-1,v)%M
        A,B=B,[(z+y)%M for z in A for y in (x,-x)]
    B.sort()
    for a in A:
        idx=bisect_left(B,(-a)%M)
        if (a+B[idx%len(B)])%M<=limit:return True
    c['crt_reject']+=1
    return False

def search(p,E,L):
    c=Counter()
    def visit(n,s,last,k,hs):
        c[k]+=1
        d=2*n-s
        lo=max(last+2,s//d+1)
        if lo**(2*k)*n>L:return
        if k==1:
            q=s//d+1
            if q<lo or (s-E)%q or not prime(q):return
            w=q*q
            while n*w<=L:
                assert s*((q*w-1)//(q-1))!=2*n*w+E,(n,q,w)
                w*=q*q
            return
        if n**3>L and not possible(n,s,E,hs,isqrt(L//n),c):return
        if k>=5:
            q={7:3,6:5,5:p}[k]
            qs=[q]
        else:
            hi=min((2*k*n-1)//d,int(fmpz(L//n).root(2*k)))
            assert (hi+1)**(2*k)*n>L or (hi+1)*d>=2*k*n
            if hi<lo:return
            if k==2:
                c['pair_calls']+=1
                c['pair_span']+=hi-lo+1
                qs=candidates(lo,hi,n,s,s,n,E)
            else:qs=range(lo|1,hi+1,2)
        for q in qs:
            if q<lo or s%q==0 or not prime(q):continue
            w=q*q
            while n*w*q**(2*k-2)<=L:
                h=(q*w-1)//(q-1)
                if s*h>=2*n*w:break
                if gcd(n,h)==1 and local(q,w,E) and (q!=3 or ((p==11)==(w==9))):
                    visit(n*w,s*h,q,k-1,hs+(h,))
                w*=q*q
    visit(1,1,1,7,())
    print('completed',p,E,L,c,flush=True)
if __name__=='__main__':
    for p,E in [(11,7),(17,7),(19,7),(17,11),(19,11)]:
        search(p,E,10**int(argv[1]))
