"""Recompute grid inequalities and check first-stage exclusion witnesses."""
import densitygrid as g
from fractions import Fraction as F
from math import isqrt
from bisect import bisect_right
from squarerelay import sums
assert __debug__
g.build()
i0=bisect_right(g.ps,g.P)
i1=bisect_right(g.ps,g.R)
assert g.ps[:i1]==[p for p in range(2,g.R+1) if all(p%t for t in range(2,isqrt(p)+1))]
# Independent outward enclosure, same termwise rounding.
mu=F(sum((g.SCALE+p*p-1)//(p*p) for p in g.ps[i1:]),g.SCALE)+F(1,g.END)
for j,v in enumerate(g.rows[i1]):
    x=F(j,g.G)
    a=F(g.SCALE)
    while x>mu and a>v:
        a*=mu/x
        x-=F(1,g.R+1)
    assert a<=v
for i in range(i0,i1):
    p=g.ps[i]
    hi=g.rows[i+1]
    for j,x in enumerate(g.rows[i]):
        k=max(0,(p*j-g.G)//p)
        assert 0<=p*x-((p-1)*hi[j]+hi[k])<p
print('recurrences',(i1-i0)*(g.J+1),'terminal',g.J+1)
base=g.skip
hits=0
def check(m,s,q,ds):
    global hits
    Q,v=base(m,s,q,ds)
    if Q!=q:
        assert len(ds)==len(set(ds)) and sum(ds)==s and all(m%d==0 for d in ds)
        intervals=sums(sorted(ds))
        z=F(1)
        for p in g.ps[bisect_right(g.ps,q):bisect_right(g.ps,Q)]:
            assert any(a<=s-(2*m-s)*p<=b for a,b in intervals)
            hits+=1
            z*=F(p-1,p)
        assert z==v
    return Q,v
g.skip=check
out=[]
g.visit(0,1,[1],1000000,out)
assert sum(v for v,m in out)==1208042852203
print('first-stage interval checks',hits,'cores',len(out))
