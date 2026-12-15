"""No size cap. Exclude mixed cubefree odd inputs with gcd=1 via support-only extremization."""
from math import prod,gcd,isqrt
from collections import Counter
from fractions import Fraction
from bisect import bisect_right
import sys
assert __debug__
ps=[p for p in range(5,5000,2) if all(p%d for d in range(3,isqrt(p)+1,2))]
def run(P,n):
    c=Counter()
    def pairs(R,t):
        opts=[]
        for p in R:
            vals=[(p,p+1),(p*p,p*p+p+1)]
            opts.append([(x,s) for x,s in vals if gcd(s,t)==1])
        opts.sort(key=len)
        def half(o):
            part=[(1,1)]
            for vals in o:
                part=[(x*y,s*z) for x,s in part for y,z in vals]
            return part
        right=sorted((Fraction(s,x),x,s) for x,s in half(opts[1::2]))
        ratios=[i[0] for i in right]
        left=half(opts[::2])
        c['supports']+=1
        c['assignments']+=len(left)*len(right)
        for x,s in left:
            lo=bisect_right(ratios,Fraction(2*x,s))
            hi=bisect_right(ratios,Fraction((2*t+P-1)*x,t*s))
            for ratio,y,z in right[lo:hi]:
                c['interval']+=1
                E=s*z-2*x*y
                if 2<=E<P:
                    print('HIT',x*y,E,flush=True)
                    raise RuntimeError
    def go(R,t,i):
        c['states']+=1
        a,b=1,2
        for p in R:
            if gcd(t,p*p+p+1)==1:
                a*=p*p+p+1;b*=p*p
            elif gcd(t,p+1)==1:
                a*=p+1;b*=p
            else:
                c['blocked']+=1
                return
        if a>b:
            pairs(R,t)
            if len(R)<n:raise RuntimeError('lower-rank saturation bound needed')
        r=n-len(R)
        if not r:return
        while i+r<=len(ps):
            if a*prod(ps[i:i+r])<=b*prod(p-1 for p in ps[i:i+r]):return
            p=ps[i]
            go(R+[p],t*p,i+1)
            i+=1
        raise RuntimeError('prime table exhausted')
    go([P],P,ps.index(P)+1)
    print(P,n,dict(c),flush=True)
for arg in sys.argv[1:]:run(*map(int,arg.split(':')))
