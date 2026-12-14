"""Search small excesses on seven-prime supports in the even v5 sector."""
from math import gcd,prod
from flint import fmpz
from functools import lru_cache
import sys,time,json
from collections import Counter
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'night'))
from support_probe import seed,primes,F

@lru_cache(300000)
def nextprime(x):
    return int(fmpz(x).next_prime()) if hasattr(fmpz,'next_prime') else slow(x)
def slow(x):
    x=(x+1)|1
    while not fmpz(x).is_prime():x+=2
    return x
@lru_cache(500000)
def slot(p,w,o):
    s=(p*w-1)//(p-1)
    return (s,p,p-1,1) if o else (s,s,w,s)
def starts():
    ps=primes(110)
    for i,p in enumerate(ps):
        if F(15,8)*prod(F(q,q-1) for q in ps[i:i+5])<=2:break
        n,t,c,g,_=seed([(3,2),(5,2),(p,1)])
        assert t-2*c+1>=F(78,100)*n and g==2
        for q in (3,5,p):
            ds=sorted(j for j in range(1,n*q) if n*q%j==0 and (j==n or n%j))
            z=F(78,100)*n
            for j in ds:assert j<=z;z+=j
            assert 3*sum(ds)>=q*n
        bits=1
        for d in range(1,c):
            if n%d==0:bits|=bits<<d
        yield p,tuple(t for t in range(1,c) if not bits>>t&1)
@lru_cache(300000)
def valid(q,w,e):
    s=(q*w-1)//(q-1)
    # every divisor d of a local sigma requires -2e = (2sqrt(n))^2 mod d
    if fmpz(-2*e).jacobi(s)==-1:return False
    for t in (3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211,223,227,229,233,239,241,251):
        if s%t==0 and pow(-2*e,(t-1)//2,t)==t-1:return False
    return True
def normalize(f,ts):
    n=prod(w for q,w,o in f)
    fixed=prod(slot(q,w,o)[0] for q,w,o in f if not o)
    result=[]
    for q,w,o in f:
        if o:
            for i in range(6):
                h=gcd(2*n,fixed*slot(q,w,o)[0])
                if any(e%h==0 and valid(q,w,e) for e in ts):break
                w*=q*q
        result.append((q,w,o))
    return tuple(result)
def search(p,ts,k,limit):
    assert all(t%2 for t in ts)
    count=Counter()
    def visit(f,targets):
        count['nodes']+=1
        if count['nodes']>limit:raise OverflowError
        f=normalize(f,targets)
        targets=tuple(t for t in targets if all(o or valid(r,w,t) for r,w,o in f))
        if not targets:return
        n=s=u=v=fixed=1
        choices=[]
        for j,(r,w,o) in enumerate(f):
            S,U,V,A=slot(r,w,o)
            n*=w;s*=S;u*=U;v*=V;fixed*=A
            if o:choices.append((r*w,j))
        left=k-len(f)
        d=2*n-s
        if d<=0:
            if not left and -d in targets:
                b=1
                for x in range(1,1-d):
                    if n%x==0:b|=b<<x
                assert (b>>(-d))&1,('HIT',n,-d,f)
                count['represented']+=1
            assert s>targets[-1] and all(s//slot(*z)[0]>targets[-1] for z in f if z[2])
            return
        if u<=2*v and not left:return
        h=gcd(2*n,fixed)
        targets=tuple(t for t in targets if t%h==0 and (fixed%4 or t%4==2))
        if not targets:return
        def stride(r):
            if targets[0]%2:return 2
            if all(t%4==0 for t in targets) and (r%4==3 or fixed%2==0):return 2
            if all(t%gcd(2*n,r+1) for t in targets):return 2
            return 1
        for _,j in choices:
            r,w,o=f[j]
            if o==1 and stride(r)==2:
                if w%(r+1)!=1:w*=r
                visit(f[:j]+((r,w,2),)+f[j+1:],targets)
                return
        if left:
            q=nextprime(f[-1][0])
            a=u;b=v;y=q
            for _ in range(left):
                a*=y;b*=y-1;y=nextprime(y)
            if a<=2*b:return
            if u<2*v:
                hi=(2*v*left-1)//(2*v-u)
                lo=max(q,s//d+1 if left>1 else (s-targets[-1]+d-1)//d)
                if hi<lo:return
                if hi-lo< (8 if left==1 else 500) or not choices or min(choices)[0]>hi**2:
                    if hi-lo>limit:raise OverflowError((f,lo,hi))
                    r=nextprime(lo-1)
                    while r<=hi:
                        if u*r**left<=2*v*(r-1)**left:break
                        o=stride(r)
                        visit(f+((r,r**o,o),),targets)
                        r=nextprime(r)
                    return
        if not choices:
            assert not left
            return
        _,j=min(choices)
        r,w,o=f[j]
        for child in ((r,w,0),(r,w*r**o,o)):
            visit(f[:j]+(child,)+f[j+1:],targets)
    try:
        visit(((3,9,2 if ts[0]%2 else 1),(5,25,2),(p,p*p if ts[0]%2 else p,2 if ts[0]%2 else 1)),ts)
        return count,'pass'
    except OverflowError as ex:return count,'open '+str(ex)
if __name__=='__main__':
    assert __debug__
    limit=int(sys.argv[1])
    for line in open("fiveeven2.log"):
        p,k,ts,status,*_=line.split()
        if status!='open' or int(p)>=37:continue
        for t in map(int,ts.split(',')):
            if t%2:
                c,status=search(int(p),(t,),int(k),limit)
                print(p,k,t,c['nodes'],status,flush=True)
