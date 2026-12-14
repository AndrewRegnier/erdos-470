"""Odd almost-perfect square, 3 absent. Exclude given support size."""
from math import gcd,prod
from flint import fmpz
from functools import cache
from collections import Counter
import sys
assert __debug__
@cache
def nxt(q):
    q+=2
    while not fmpz(q).is_prime():q+=2
    return q
@cache
def local(q,w):
    s=(q*w-1)//(q-1)
    if s%8 not in [1,7] or s%3==0:return s,False
    if w<10**18:
        for r,_ in fmpz(s).factor():
            if int(r)%8 not in [1,7]:return s,False
    return s,True

def search(k,limit):
    c=Counter()
    def visit(f):
        c['nodes']+=1
        if c['nodes']>limit:raise OverflowError(f)
        n=s=u=v=F=1
        choices=[]
        for i,(q,w,o) in enumerate(f):
            S,ok=local(q,w)
            n*=w;s*=S
            if o:
                choices.append((q*w,i))
                u*=q;v*=q-1
            else:
                u*=S;v*=w;F*=S
        if gcd(n,F)>1:return
        left=k-len(f)
        D=2*n-s
        if D<=0:return
        if D==1 and n>1 and not left:
            assert left or not fmpz(2*n-3).is_prime(),('hit',f)
            return
        for _,i in choices:
            q,w,_=f[i]
            S,ok=local(q,w)
            if not ok or gcd(S,n)>1:
                visit(f[:i]+((q,w*q*q,1),)+f[i+1:])
                return
        if left:
            q=nxt(f[-1][0] if f else 3)
            y=q;U=u;V=v;m=n
            for _ in range(left):
                U*=y;V*=y-1;m*=y*y;y=nxt(y)
            if (2*V-U)*m>=V:return
            if u<2*v:
                hi=(2*v)//(2*v-u) if left==1 else (2*left+1)*v//(2*v-u)
                lo=max(q,s//D+1)
                if hi<lo:return
                if hi-lo<100 or not choices or min(choices)[0]>hi**2:
                    r=nxt((lo-1)|1) if lo%2==0 else nxt(lo-2)
                    while r<=hi:
                        if (2*(r-1)**left*v-u*r**left)*n*r**(2*left)>=(r-1)**left*v:break
                        visit(f+((r,r*r,1),))
                        r=nxt(r)
                    return
        elif u<2*v and (2*v-u)*n>v:return
        if not choices:return
        _,i=min(choices)
        q,w,o=f[i]
        visit(f[:i]+((q,w,0),)+f[i+1:])
        visit(f[:i]+((q,w*q*q,1),)+f[i+1:])
    try:visit(())
    except OverflowError as e:return 'open',c,e.args
    return 'complete',c
if __name__=='__main__':print(search(int(sys.argv[1]),int(sys.argv[2])))
