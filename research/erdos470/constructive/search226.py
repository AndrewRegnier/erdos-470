"""Inverse last-prime and exponent search for 2<=sigma(N)-2N<P."""
from math import isqrt, gcd, prod
from collections import Counter
from time import process_time
import sys
assert __debug__
LIM=100000
bits=bytearray([1])*(LIM+1)
for d in range(2,isqrt(LIM)+1):
    if bits[d]: bits[d*d::d]=bytes((LIM-d*d)//d+1)
ps=[p for p in range(3,LIM,2) if bits[p]]
def prime(p):
    assert 2<=p<LIM*LIM
    if p<LIM:return bool(bits[p])
    if p%2==0:return False
    for d in ps:
        if d*d>p:return True
        if p%d==0:return False
    raise AssertionError

def run(P,n):
    first=ps.index(P)
    smaller=ps[first:first+n-1]
    if prod(smaller)<=2*prod(p-1 for p in smaller):
        print('saturation excludes',P,'rank <=',n-1,flush=True)
    c=Counter()
    start=process_time()
    def known(T,s,u,cut,w,v,factors,K):
        c['known']+=1
        if s<=u:return
        r=len(T)
        if r==1:
            c['terminal']+=1
            p=T[0]
            for E in range(2,P):
                y,rem=divmod(s+E*p*(p-1),s-u)
                if rem or y<cut or y<p*p:continue
                x=y
                while x%p==0:x//=p
                if x==1:
                    assert gcd((y-1)//(p-1),K)==1
                    print('HIT',factors+[(p,y)],E,flush=True)
                    raise RuntimeError
            return
        # x_i=p_i^(a_i+1); all x_i>=cut.
        top=(s*r+(P-1)*w*v//(cut**(r-1)))//(s-u)
        for i,p in enumerate(T):
            x=p*p
            while x<cut:x*=p
            while x<=top:
                g=(x-1)//(p-1)
                if gcd(g,K)==1:
                    known(T[:i]+T[i+1:],s//p*g,u//(p-1)*(x//p),x+1,
                          w//p,v//(p-1),factors+[(p,x)],K)
                x*=p
    def last(R,T,s,u,cut,w,v,factors,K):
        c['last']+=1
        r=len(T)
        assert s!=u
        if s<u:
            Y=u//(u-s)
            if Y<=R[-1]:return
            c['maxY']=max(c['maxY'],Y)
            top=r*(Y+1)**2
            for q in range(max(Y-P-2,R[-1]+1),Y+1):
                if q*(u-s)>=u or not prime(q) or (s//w)%q==0:continue
                c['q']+=1
                # q's exponent is not subject to the previous cutoff.
                # Solve q separately below by incorporating it as a fresh variable.
                # If no T remains all limits are vacuous.
                chosen=K*q
                free=T+[q]
                known(free,s*q,u*(q-1),q*q,w*q,v*(q-1),factors,chosen)
        else:
            top=s*r//(s-u)
        for i,p in enumerate(T):
            x=p*p
            while x<cut:x*=p
            while x<=top:
                g=(x-1)//(p-1)
                if gcd(g,K)==1:
                    last(R,T[:i]+T[i+1:],s//p*g,u//(p-1)*(x//p),x+1,
                         w//p,v//(p-1),factors+[(p,x)],K)
                x*=p
    def prefix(R,a,b,i,r):
        if r==1:
            c['prefixes']+=1
            last(R,R,a,b,P*P,a,b//2,[],a)
            return
        if b<a:
            # Bound all deficient realizations of this support by saturation
            # after exposing the smallest remaining exponent denominator.
            def upper(T,s,u,cut):
                if s<u:return u//(u-s)
                assert s!=u
                top=s*len(T)//(s-u)
                best=0
                for j,p in enumerate(T):
                    x=p*p
                    while x<cut:x*=p
                    while x<=top:
                        g=(x-1)//(p-1)
                        if gcd(g,a)==1:
                            best=max(best,upper(T[:j]+T[j+1:],s//p*g,u//(p-1)*(x//p),x+1))
                        x*=p
                return best
            bound=upper(R,a,b,P*P)
            if not bound:return
            # Real Y can exceed its floor, use the next larger integer.
            a,b=bound,bound+1
        while i+r<=len(ps):
            if a*prod(ps[i:i+r])<=b*prod(p-1 for p in ps[i:i+r]):return
            p=ps[i]
            V=R+[p]
            prefix(V,prod(V),2*prod(p-1 for p in V),i+1,r-1)
            i+=1
        raise RuntimeError('prime table exhausted')
    prefix([P],P,2*(P-1),ps.index(P)+1,n-1)
    print(P,n,dict(c),'cpu',round(process_time()-start,3),flush=True)
for job in sys.argv[1:]:run(*map(int,job.split(':')))
