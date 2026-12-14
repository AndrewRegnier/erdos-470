"""Replay the same recursion with subset intervals via sorted endpoints."""
import densitybranch as b
import densitygrid as g
assert __debug__
def cover(ds):
    assert len(ds)==len(set(ds)) and all(maxd%d==0 for maxd in [max(ds)] for d in ds)
    I=[(0,0)]
    for d in sorted(ds):
        if d>8000000: break
        J=[]
        lo=hi=0
        for a,z in sorted(I+[(a+d,z+d) for a,z in I]):
            if a>hi+1:
                J.append((lo,hi))
                lo=a
            hi=max(hi,z)
        I=J+[(lo,hi)]
        if len(I)>80: break
    return I
b.cover=cover
g.build()
g.improve=b.improve
out=[]
g.visit(0,1,[1],1000000,out)
assert sum(v for v,m in out)==1221755877410 and b.stats['excluded']==79435
print(b.stats,'verified gain',sum(v for v,m in out))
