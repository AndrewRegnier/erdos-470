"""All ranks in one traversal, odd solutions of sigma(M)=2M-1."""
from math import isqrt,gcd,prod
from functools import lru_cache
from collections import Counter
import sys
from flint import fmpz
from bisect import bisect_left
assert __debug__
cache=lru_cache(120000)
@cache
def prime(q):
    return bool(fmpz(q).is_prime())
@cache
def after(q):
    q+=2
    while not prime(q):q+=2
    return q
bad=prod(p for p in range(3,4000,2) if p%8 in (3,5) and prime(p))
@cache
def roots(h):
    if h%8 not in (1,7) or gcd(h,bad)>1:return None
    fs=fmpz(h).factor() if h<10**19 else fmpz(h).factor_smooth(18)
    assert prod(int(p)**a for p,a in fs)==h
    out=[]
    for p,a in fs:
        p=int(p)
        if p.bit_length()>180 or not prime(p):continue
        if p%8 not in (1,7):return None
        out.append((p,a))
    return tuple(out)
@cache
def lift(p,a):
    z=int(fmpz(2).sqrtmod(p))
    m=p
    while a>1:
        z+=m*((2-z*z)//m*pow(2*z,-1,p)%p)
        m*=p;a-=1
    assert (z*z-2)%m==0
    return m,z

def compatible(x,s,fs,limit,c):
    # 2*x*z = +/-sqrt(2) modulo each odd prime power in s.
    mods=[lift(p,a) for p,a in fs.items()]
    M=prod(m for m,z in mods)
    assert s%M==0
    if M<=limit:return True
    c['roots']+=1
    terms=[]
    for m,z in mods:
        q=M//m
        terms.append(q*(pow(2*x*q,-1,m)*z%m))
    def sums(part):
        v=[0]
        for a in part:v=[(i+j)%M for i in v for j in (a,-a)]
        return v
    i=len(terms)//2
    # Is any signed sum in [1,limit] modulo M?
    B=sorted(sums(terms[i:]))
    for y in sums(terms[:i]):
        j=bisect_left(B,y)
        if (B[j%len(B)]-y)%M<=limit:return True
    c['killed']+=1
    return False

@cache
def cheap(q):
    # A lower bound for the root contribution of each individual base.
    for j in range(1,25):
        h=(q**(2*j+1)-1)//(q-1)
        if h%8 in (1,7) and gcd(h,bad)==1:
            return q**j
    return q**25

@cache
def cost(q,k):
    if not k:return 1
    if q>1000:return q**k
    # extra candidates cannot increase the minimum
    v=[]
    while q<=1000:
        v.append(cheap(q))
        q=after(q)
    v.extend([q]*k)
    return prod(sorted(v)[:k])

def run(digits,three,cap):
    X=10**digits
    Y=isqrt(X)
    c=Counter()
    def visit(x,s,last,fs):
        n=x*x
        c['nodes']+=1
        if not c['nodes']%100000:print(c,flush=True,file=sys.stderr)
        if c['nodes']>cap:raise OverflowError((x,last))
        d=2*n-s
        assert d>0 and (n==1 or d!=1),(n,d)
        start=max(last+2,s//d+1)
        limit=Y//x
        if start>limit:return
        if s>limit and not compatible(x,s,fs,limit,c):return
        if x>1:
            q=2*n//d
            if q>=start and q<=limit and (s+1)%q==0 and prime(q):
                z=q
                while z<=limit:
                    assert 2*n*z*z-s*((q*z*z-1)//(q-1))!=1,(n,q,z)
                    z*=q
        q=after(start-2 if start%2 else start-1)
        while q*q<=limit:
            if x==1 and three and q!=3:return
            if s%q==0:
                q=after(q);continue
            # Bound any continuation with at least two new bases.
            r=q;U=s;V=n;P=1;j=0
            while True:
                P*=r
                if P>limit:return
                U*=r;V*=r-1;j+=1
                if j>=2 and (2*V-U)*n*P*P<V:break
                r=after(r)
            extra=max(P//q,cost(after(q),j-1))
            if q*extra>limit:return
            c['primes']+=1
            z=q
            while z*extra<=limit:
                w=z*z;h=(q*w-1)//(q-1)
                if s*h>=2*n*w:break
                if z*(s*h//(2*n*w-s*h)+1)>limit:break
                if gcd(h,x)==1:
                    ff=roots(h)
                    if ff is not None:
                        nxt=fs.copy()
                        for p,a in ff:nxt[p]+=a
                        visit(x*z,s*h,q,nxt)
                z*=q
            q=after(q)
    visit(1,1,1 if three else 3,Counter())
    print(digits,three,c,flush=True)
if __name__=='__main__':run(*map(int,sys.argv[1:]))
