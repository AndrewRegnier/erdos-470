"""Refine the 61-smooth estimator, all probabilities charged outwards."""
from fractions import Fraction as F
from functools import lru_cache
from math import prod,isqrt
from itertools import count
from bisect import bisect_right
import heapq
import sys
sys.path.insert(0,'..')
from density_upper import primes_to
assert __debug__
SCALE=10**16
P=61
END=1000000
sieve=bytearray([1])*(END+1)
for p in range(2,isqrt(END)+1):
    if sieve[p]:sieve[p*p::p]=bytes((END-p*p)//p+1)
ps=[p for p in range(2,END+1) if sieve[p]]
small=primes_to(P)[1:]
assert ps[:len(small)+1]==[2]+small and len(ps)==78498
weight=prod(F(p-1,p) for p in ps if p<=P)
tail=[-(-SCALE//END)]
for p in reversed(ps):
    tail.append(tail[-1]+(-(-SCALE//(p*p))))
tail.reverse()
def moment(q):
    assert P<=q<=END
    return F(tail[bisect_right(ps,q)],SCALE)
# Adapted from smooth_density.py with finer scale and mu.
def enclose(P, steps):
    if not 3<=P<=61 or steps<0:
        raise ValueError("the available smooth theorem requires 3 <= P <= 61")
    ps = primes_to(P)[1:]
    scale = SCALE
    mu = moment(P)
    @lru_cache(20000)
    def score(A):
        delta = 1-A/2
        z = F(1)
        while delta > mu:
            z *= mu/delta
            delta -= F(1,P+1)
        return z
    serial = count()
    heap = []
    lo = F(0)
    hi = F(0)
    def add(slots,L,U,w):
        nonlocal lo, hi
        if L>=2:
            return
        a,b = (F(0),F(1)) if U>=2 else (score(L),score(U))
        # Enclose the estimator after integrating over this entire exponent box.
        low = w*a
        high = w*b
        low = low.numerator*scale//low.denominator
        high = -((-high.numerator*scale)//high.denominator)
        lo += low
        hi += high
        if slots and high-low>1:
            heapq.heappush(heap, (-(high-low),next(serial),low,high,slots,L,U,w))
    add(tuple((p,p) for p in ps),F(1),prod(F(p,p-1) for p in ps),F(1,2))
    for _ in range(steps):
        if not heap:
            break
        _,_,old_lo,old_hi,slots,L,U,w=heapq.heappop(heap)
        lo-=old_lo
        hi-=old_hi
        # p^length is the next power; its inverse measures the current saturation error.
        i = min(range(len(slots)),key=lambda k: slots[k][1])
        p,v=slots[i]
        rest=slots[:i]+slots[i+1:]
        add(rest,L,U*F(v-1,v),w*F(p-1,p))
        add(rest+((p,p*v),),L*F(p*v-1,p*(v-1)),U,w/p)
    assert 0<=lo<=hi
    print(f"P={P} requested splits={steps} estimator enclosure [{lo}/{scale}, {hi}/{scale}]")
    print("odd weird upper density <=",F(hi,scale),"using the smooth exclusion")
    return lo,hi
def ceil(x):
    return -((-x.numerator*SCALE)//x.denominator)
def score(m,s,q):
    delta=F(2*m-s,2*m)
    assert delta>0
    mu=moment(q)
    z=F(1)
    while delta>mu:
        z*=mu/delta
        if z*SCALE<1:return F(1,SCALE)
        delta-=F(1,q+1)
    return z
def skip(m,s,q,ds):
    limit=min(s//(2*m-s),5000)
    if limit<=q or s>8000000:return q,F(1)
    bits=1
    for d in ds:bits|=bits<<d
    survive=F(1)
    for i in range(bisect_right(ps,q),bisect_right(ps,limit)):
        p=ps[i]
        if not ((bits>>(s-(2*m-s)*p))&1):
            return p-1,survive
        survive*=F(p-1,p)
    return limit,survive
def improve(m,s,ds,old):
    q,survive=skip(m,s,P,ds)
    best=min(old,survive*score(m,s,q))
    spent=0
    for i in range(bisect_right(ps,q),bisect_right(ps,min(5000,6*m//(2*m-s)))):
        p=ps[i]
        y=m*p
        t=s*(p+1)
        b=F(1)
        if t<2*y:
            u,w=skip(y,t,p,ds+[p*d for d in ds])
            b=w*score(y,t,u)
        spent+=ceil(survive*(1+(p-1)*b)/(p*p))
        survive*=F(p-1,p)
        if F(spent,SCALE)>=best:break
        best=min(best,F(spent,SCALE)+survive*score(m,s,p))
    gain=weight*(old-best)/m
    return gain.numerator*SCALE//gain.denominator
def visit(i,m,ds,limit,out):
    s=sum(ds)
    if s>=2*m:return
    if s*20>37*m:
        old=score(m,s,P)
        if old>F(1,1000000):
            out.append((improve(m,s,ds,old),m))
    for j in range(i,len(small)):
        p=small[j]
        if m*p>limit:break
        v=p
        full=list(ds)
        while m*v<=limit:
            full+=[v*d for d in ds]
            visit(j+1,m*v,full,limit,out)
            v*=p
if __name__=='__main__':
    _,hi=enclose(P,100000)
    out=[]
    visit(0,1,[1],int(sys.argv[1]),out)
    total=sum(g for g,m in out)
    assert 0<=total<=hi and len(out)==len(set(m for g,m in out))
    print('moment',moment(P),'cores',len(out),'largest gains',sorted(out,reverse=True)[:6])
    print('gain',total,'upper all',hi-total,'upper odd',2*(hi-total),'scale',SCALE)
