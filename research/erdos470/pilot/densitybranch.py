"""Refine densitygrid with conditional branches and interval witnesses."""
import densitygrid as g
from fractions import Fraction as F
from bisect import bisect_right
from heapq import merge
from collections import Counter
import sys
assert __debug__
stats=Counter()
def cover(ds):
    # Keeping just one contiguous interval after the seed would also suffice.
    I=[(0,0)]
    for d in sorted(ds):
        if d>8_000_000:break
        J=[]
        for a,b in merge(I,((x+d,y+d) for x,y in I)):
            if J and a<=J[-1][1]+1:
                if b>J[-1][1]:J[-1]=(J[-1][0],b)
            else:J.append((a,b))
        I=J
        if len(I)>80:break
    return I
def branch(m,s,q,ds,w,depth):
    stats['nodes']+=1
    D=2*m-s
    if D<=0:return F(1)
    best=g.score(m,s,q)
    if best*w*g.SCALE<500000:return best
    v=F(1)
    if s//D>q:
        I=cover(ds)
        for i in range(bisect_right(g.ps,q),bisect_right(g.ps,min(g.R,s//D))):
            p=g.ps[i]
            e=s-D*p
            if not any(a<=e<=b for a,b in I):break
            stats['excluded']+=1
            q=p
            v*=F(p-1,p)
        best=min(best,v*g.score(m,s,q))
    if not depth:return best
    spent=F(0)
    for i in range(bisect_right(g.ps,q),bisect_right(g.ps,min(g.R,6*m//D))):
        p=g.ps[i]
        if (best-spent)*w*g.SCALE<500000:break
        t=s*(p+1)
        b=F(1)
        if t<2*m*p:
            b=branch(m*p,t,p,ds+[p*d for d in ds],w*v/p,depth-1)
        spent+=F(g.ceil(v*(1+(p-1)*b)/(p*p)),g.SCALE)
        v*=F(p-1,p)
        best=min(best,spent+v*g.score(m,s,p))
    return best
def improve(m,s,ds,old):
    w=g.weight/m
    b=branch(m,s,g.P,ds,w,2)
    gain=int(w*(old-b)*g.SCALE)
    base=original(m,s,ds,old)
    return max(base,gain)
original=g.improve
if __name__=='__main__':
    g.build()
    _,hi=g.enclose(g.P,100000)
    out=[]
    g.improve=improve
    g.visit(0,1,[1],1000000,out)
    total=sum(v for v,m in out)
    assert 0<=total<=hi and len(out)==len(set(m for v,m in out))
    print(stats,len(out),total,hi-total,2*(hi-total))
