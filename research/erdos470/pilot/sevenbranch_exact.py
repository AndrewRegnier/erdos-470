"""Signed target sieve for rank r=4,5,6,7. All powers at each support open."""
from math import gcd,prod,isqrt
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from flint import fmpz
from time import monotonic
import sys

@lru_cache(500000)
def prime(p):
    return bool(fmpz(p).is_prime())

@lru_cache(500000)
def nextp(p):
    p=(p+1)|1
    while not prime(p):p+=2
    return p

def strata():
    # Ranked floors apply to seven-prime target numbers. All divisors use these floors on prefix supports.
    ps=[p for p in range(11,251,2) if prime(p)]
    for i,p in enumerate(ps):
        if F(7,4)*prod(F(t,t-1) for t in ps[i:i+5])<=2:break
        for r in ps[i+1:]:
            if r<19:continue
            tail=[]
            for floor in (29,47,53):
                tail.append(nextp(max(floor-1,tail[-1] if tail else r)))
            U=F(7,4)*prod(F(t,t-1) for t in (p,r,*tail))
            if U<=2:break
            x=y=1
            while U*(1-F(1,3**(x+1)))<=2 or x<2:x+=1
            while U*(1-F(1,7**(y+1)))<=2:y+=1
            yield p,r,x,y
        else:raise AssertionError('sieve too short')
    else:raise AssertionError('sieve too short')

@lru_cache(100000)
def local(p,w,step):
    s=(p*w-1)//(p-1)
    return (w,s,p,p-1,1) if step else (w,s,s,w,s)

def search(p,r,x,y,k,targets,counter,budget=1000000):
    # target e means sigma=2n+e; choose matching parity class externally
    square=bool(targets[0]%2)
    assert all(t%2==int(square) for t in targets)
    step=2 if square else 1
    start=tuple((q,q**(a+a%step),step) for q,a in ((3,x),(7,y),(p,1),(r,1)))
    def visit(f,ts):
        counter['nodes']+=1
        if counter['nodes']>budget:raise OverflowError('budget')
        n=s=u=v=fixed=1
        choices=[]
        for j,(q,w,o) in enumerate(f):
            W,S,U,V,B=local(q,w,o)
            n*=W;s*=S;u*=U;v*=V;fixed*=B
            if o:choices.append((q*w,j))
        h=gcd(2*n,fixed)
        ts=tuple(e for e in ts if e%h==0 and (fixed%4 or e%4==2))
        if not ts:return
        left=k-len(f)
        d=2*n-s
        if not left and -d in ts:raise AssertionError((p,r,k,-d,f))
        if d<=0:
            # Any increase of prime power adds at least sigma of all other powers.
            if ts[-1]>0:assert all(s//local(*slot)[1]>ts[-1] for slot in f)
            return
        gap=2*v-u
        slack=max(0,-ts[0])
        if not left:
            if n*gap>slack*v:return
        else:
            q=nextp(max(f[-1][0],(29,47,53)[len(f)-4]-1))
            a=u;b=v;t=q;minimum=n
            for j in range(left):
                a*=t;b*=t-1;minimum*=t
                t=nextp(max(t,((29,47,53)[len(f)-3+j]-1 if len(f)-3+j<3 else 0)))
            if (2*b-a)*minimum>slack*b:return
            if gap>0:
                # D/N<=sum reciprocals*2 + slack/n q
                hi=(2*left*v*n+slack*v)//(gap*n)
                if left==1:
                    # q >= (s-E)/d from minimum corner
                    lo=max(q,s//d+1 if ts[-1]<0 else (s-ts[-1]+d-1)//d)
                    if lo>hi:return
                    if hi-lo<48 or not choices:
                        if hi-lo>1000000:raise OverflowError(('wide q',lo,hi))
                        for z in range(lo|1,hi+1,2):
                            if prime(z):
                                counter['final primes']+=1
                                visit(f+((z,z**step,step),),ts)
                        return
                else:
                    if hi<q:return
                    # for exact solutions an intermediate prefix is deficient
                    lo=max(q,s//d+1)
                    if lo>hi:return
                    if hi-lo<5000 or not choices or (min(choices)[0]>hi**2):
                        if hi-lo>5000000:raise OverflowError(('wide p',lo,hi,f))
                        for z in range(lo|1,hi+1,2):
                            if prime(z):visit(f+((z,z**step,step),),ts)
                        return
        if not choices:
            assert not left
            return
        _,i=min(choices)
        q,w,st=f[i]
        visit(f[:i]+((q,w,0),)+f[i+1:],ts)
        visit(f[:i]+((q,w*q**st,st),)+f[i+1:],ts)
    visit(start,targets)

if __name__=='__main__':
    assert __debug__
    k=int(sys.argv[1])
    c=Counter()
    for p,r,x,y in strata():
        for t in [tuple(range(-{4:9,5:5,6:1}[k],0,2)),tuple(range(-{4:10,5:6,6:0}[k],0,2))]:
            if t:search(p,r,x,y,k,t,c,budget=5000000)
        print(p,r,dict(c),flush=True)
