"""Exhaust a prescribed rank of odd almost-perfect numbers."""
from math import gcd
from flint import fmpz
from collections import Counter
from functools import lru_cache
from squarepair import candidates
import sys
assert __debug__
cache=lru_cache(100000)
@cache
def nxt(p):
    p+=2
    while not fmpz(p).is_prime():p+=2
    return p
inert=1
for r in range(3,2000,2):
    if r%8 in (3,5) and fmpz(r).is_prime():inert*=r
@cache
def good(s):
    if s%8 not in (1,7) or gcd(s,inert)!=1:return False
    if s<10**20:
        return all(int(r)%8 in (1,7) for r,_ in fmpz(s).factor())
    return True
def search(k,three,limit):
    c=Counter()
    def visit(n,s,u,v,F,last,left,free):
        c['nodes']+=1
        if c['nodes']>limit:raise OverflowError((n,s,u,v,last,left,free))
        d=2*n-s
        if d<=0:return
        assert n==1 or d!=1 or left,('hit',n)
        delta=2*v-u
        if not left and delta*n>v:return
        if left:
            lo=max(last+2,s//d+1)
            if delta>0:
                if left==1:
                    hi=2*v//delta
                    if hi<lo or hi*d*lo+d<=2*n*lo:return
                else:
                    hi=(2*left+1)*v//delta
                    if hi<lo:return
                if left>=2:
                    # Bound the attainable saturated index.
                    t=lo-1
                    if (2*t**left*v-u*lo**left)*n*lo**(2*left)>=t**left*v:return
                if left>=3:
                    U,V,M=u,v,n
                    r=last
                    for _ in range(left):
                        r=nxt(r)
                        U*=r;V*=r-1;M*=r*r
                    if (2*V-U)*M>=V:return
        if free:
            _,p,w,h=min(free)
            rest=free- {(_,p,w,h)}
            valid=good(h) and gcd(n,h)==1
            def raise_min():
                W=w*p*p;H=h+w*p+W
                visit(n*p*p,s//h*H,u,v,F,last,left,rest|{(W*p,p,W,H)})
            if not valid:
                raise_min()
                return
        if left and delta>0 and (not free or hi-lo<15 or min(free)[0]>hi**3):
            def primes():
                r=nxt(lo-2 if lo%2 else lo-1)
                while r<=hi:
                    yield r
                    r=nxt(r)
            if left==2 and hi-lo>250:
                c['pair']+=1
                c['span']+=hi-lo+1
                qs=candidates(lo,hi,n,s,u,v,0)
                c['pass']+=len(qs)
            else:qs=primes()
            for r in qs:
                if F%r==0:continue
                if left==1 and not free and (s+1)%r:continue
                W=r*r;H=W+r+1
                visit(n*W,s*H,u*r,v*(r-1),F,r,left-1,free|{(W*r,r,W,H)})
            return
        if free:
            visit(n,s,u//p*h,v//(p-1)*w,F*h,last,left,rest)
            raise_min()
    if three:visit(9,13,3,2,1,3,k-1,{(27,3,9,13)})
    else:visit(1,1,1,1,1,3,k,set())
    print(k,three,c,flush=True)
if __name__=='__main__':search(*map(int,sys.argv[1:]))
