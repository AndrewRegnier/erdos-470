"""Check support coverage in logs and independently reconstruct seed coverage via interval merging."""
from sevenbranch_seed import *
import ast,re
from pathlib import Path
assert __debug__
rows=list(strata())
assert len(rows)==49
assert [l for l in range(11,50) if prime(l)][:7]==[11,13,17,19,23,29,31]
assert F(7,4)*prod(F(l,l-1) for l in (31,37,41,43,47))<2
pairs={(p,r) for p,r,x,y in rows}
expected={}
for p,r,x,y in rows:
    n=3**min(3,x)*7*p*r
    ds=sorted({b for a in range(1,isqrt(n)+1) if n%a==0 for b in (a,n//a) if b<n})
    runs=[(0,0)]
    for d in ds:
        new=[]
        for a,b in sorted(runs+[(a+d,b+d) for a,b in runs]):
            if new and a<=new[-1][1]+1:new[-1]=(new[-1][0],max(new[-1][1],b))
            else:new.append((a,b))
        runs=new
    t=sum(ds)
    assert all(a-d<=3 for (_,d),(a,b) in zip(runs,runs[1:]))
    c,z=next((a,b) for a,b in runs if 2*a<=t<=2*b)
    assert c<=46 and z==t-c and 100*(z-c+1)>=74*n
    holes=tuple(i for i in range(c) if not any(a<=i<=b for a,b in runs))
    assert holes==verify(p,r,x,y)
    expected[p,r]=set(holes)
def log(name):
    return Path('sevenbranch_'+name+'.log').read_text().splitlines()
for k in (4,5,6):
    lines=log('D'+str(k))
    assert len(lines)==49 and {tuple(map(int,line.split()[:2])) for line in lines}==pairs
for name in ('even','odd','norm2','even2'):
    for line in log(name):
        m=re.match(r'^(\d+) (\d+) (\(.*?\)|\d+) ',line)
        p,r=map(int,m.groups()[:2])
        t=ast.literal_eval(m[3])
        if type(t)==int:t=(t,)
        assert set(t)<=expected[p,r]
        assert 'check' not in line
        if line.endswith(' complete'):expected[p,r]-=set(t)
for (p,r),t in expected.items():
    if p==13:t.discard(36)
    if t:print(p,r,sorted(t))
