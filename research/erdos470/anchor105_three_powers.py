"""Uniform exponent boxes for three primes within fixed offsets of a 105 prefix."""
from collections import Counter
from itertools import combinations
from math import gcd, comb
from functools import lru_cache
from anchor105_three_offsets import CUTOFF, full, times_linear, divide_digit

def clean(c):
    v=list(c)
    while len(v)>1 and v[-1]==0:
        v.pop()
    return tuple(v)

def polyadd(a,b,sign=1):
    return clean([(a[i] if i<len(a) else 0)+sign*(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))])

@lru_cache(None)
def power(k,e):
    return tuple(comb(e,j)*k**(e-j) for j in range(e+1))

@lru_cache(None)
def geom(k,e):
    out=(1,)
    for j in range(1,e+1):
        out=polyadd(out,power(k,j))
    return out

def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return clean(out)

def diff(offs,expo,free):
    a,b=(-6,2),(0,2)
    for j,(k,e) in enumerate(zip(offs,expo)):
        if j in free:
            a=times_linear(a,k)
            b=times_linear(b,k-1)
        else:
            a=mul(a,geom(k,e))
            b=mul(b,power(k,e))
    return polyadd(a,b,-1)

def sign(c):
    if c==(0,):return 0
    # Each coefficient of the translate must have the same weak sign.
    vals=[sum(c[k]*comb(k,i)*CUTOFF**(k-i) for k in range(i,len(c))) for i in range(len(c))]
    if vals[0]>0 and min(vals)>=0:return 1
    if vals[0]<0 and max(vals)<=0:return -1
    raise ValueError(('undetermined sign',c))

def represent(c,offs,expo):
    def solve(poly,remaining):
        if len(poly)==1:
            return [(None,(0,poly[0]))] if full(0,poly[0]) else None
        for j in range(3):
            if remaining[j]==0:continue
            nxt=list(remaining);nxt[j]-=1
            for digit,quot in divide_digit(poly,offs[j]):
                proof=solve(quot,nxt)
                if proof is not None:return [(offs[j],digit)]+proof
        return None
    proof=solve(c,expo)
    if proof is None:return False
    got=(proof[-1][1][1],)
    counts=Counter()
    for r,(a,b) in reversed(proof[:-1]):
        counts[r]+=1
        got=polyadd(times_linear(got,r),(b,a))
    assert got==c and all(full(*digit) for _,digit in proof)
    assert all(counts[k]<=e for k,e in zip(offs,expo))
    assert sum(counts.values())<sum(expo)
    return True

def run():
    stats=Counter();opens=[]
    def visit(t,ex,free):
        stats['boxes']+=1
        if sign(diff(t,ex,free))<=0:
            stats['deficient rays']+=1
            return
        c=diff(t,ex,())
        s=sign(c)
        if s>=0:
            if s==0 or represent(c,t,ex):
                stats['certified endpoints']+=1
            else:
                opens.append((t,ex,c))
            return
        j=min(free,key=lambda j:(ex[j],t[j]))
        visit(t,ex,free-{j})
        new=list(ex);new[j]+=1
        visit(t,tuple(new),free)
    for t in combinations([i for i in range(-40,90,2) if gcd(i,105)==1],3):
        visit(t,(1,1,1),set(range(3)))
    print(stats,'open',len(opens),flush=True)
    return opens

if __name__=='__main__':
    for obj in run()[:20]:print('open',obj)

def small_prefixes():
    from array import array
    from fractions import Fraction
    from math import isqrt, prod
    nmax=(CUTOFF-1)//105
    sigma=array("L",[0])*(nmax+1)
    for d in range(1,nmax+1):
        for j in range(d,nmax+1,d):
            sigma[j]+=d
    roots=[u for u in range(1,nmax+1,2) if gcd(u,105)==1 and 35*u==32*sigma[u]+1]
    assert roots==[11]
    m=1155
    digits=1
    for d in range(1,m+1):
        if m%d==0:digits|=digits<<d
    stats=Counter()
    def visit(ps,expo,free):
        powlist=[p**a for p,a in zip(ps,expo)]
        gs=[(p*z-1)//(p-1) for p,z in zip(ps,powlist)]
        bound=Fraction(2*m-6,m)
        for j,p in enumerate(ps):
            bound*=Fraction(p,p-1) if j in free else Fraction(gs[j],powlist[j])
        if bound<=2:return
        e=(2*m-6)*prod(gs)-2*m*prod(powlist)
        if e>=0:
            def solve(x,rem):
                if x<=2*m-6 and ((digits>>x)&1):return []
                for j,p in enumerate(ps):
                    if not rem[j]:continue
                    rr=list(rem);rr[j]-=1
                    for D in range(x%p,min(2*m-6,x)+1,p):
                        if (digits>>D)&1:
                            rest=solve((x-D)//p,rr)
                            if rest is not None:return [(p,D)]+rest
                return None
            # A chain ending short of the full cofactor can use all core
            # digits even at its top. Explicitly check the used layers.
            cert=solve(e,expo)
            if cert is None:
                stats['open']+=1
                return
            weight=1; total=0
            for p,D in cert:
                assert (digits>>D)&1
                total+=weight*D
                weight*=p
            top=(e-total)//weight
            assert e==total+weight*top and (digits>>top)&1 and weight<prod(powlist)
            stats['represented']+=1
            return
        j=min(free,key=lambda j:(expo[j],ps[j]))
        visit(ps,expo,free-{j})
        new=list(expo);new[j]+=1
        visit(ps,tuple(new),free)
    primes=[i for i in range(m-40,m+90) if i>2 and all(i%j for j in range(2,isqrt(i)+1))]
    for ps in combinations(primes,3):
        stats['supports']+=1
        visit(ps,(1,1,1),set(range(3)))
    print('small roots',roots,stats,'open',stats['open'])
    assert not stats['open']

if __name__=='__main__':
    small_prefixes()
