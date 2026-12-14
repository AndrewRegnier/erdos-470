"""Offline checks. No network, third-party packages or large enumeration."""
from pathlib import Path
from hashlib import sha256
from math import isqrt, gcd
from ast import literal_eval
assert __debug__
def prime(p):
    return p>=2 and all(p%i for i in range(2,isqrt(p)+1))
def ds(n):
    return sorted({v for i in range(1,isqrt(n)+1) if n%i==0 for v in (i,n//i)})
def digest(s):
    return sha256(Path(s).read_bytes()).hexdigest()
for m,L,h in [(315,3,6),(1155,3,6),(11385,23,18)]:
    total=gap=0
    sums=1
    for x in ds(m)[:-1]:
        gap=max(gap,x-total)
        total+=x
        sums|=sums<<x
    assert gap==2 and gcd(2*m,m+total)==h
    assert 30*(m-total+2*L)<=m+total
    assert all(sums>>e&1 for e in range(h,L,h))
    assert all(sums>>e&1 for e in range(L,total-L+1))
    print('seed',m,'D',m-total,'L',L,'h',h)
rows=Path('three208.log').read_text().splitlines()
for line in rows[:3]:
    h,name=line.split()
    assert digest(name)==h
pairs=literal_eval(rows[3].split(' ',1)[1])
assert len(pairs)==13
want={(p,q,r) for p,q,_ in pairs for r in [0]+[x for x in range(q+1,201) if prime(x)]}
assert len(want)==529
idx=rows.index('replay')
assert rows[-1]=='complete'
for block in [rows[4:idx],rows[idx+1:-1]]:
    data=[list(map(int,line.replace('None','0').split())) for line in block]
    assert len(data)==len(want) and {tuple(t[:3]) for t in data}==want
    print('boxes',len(data),'visits',sum(t[-1] for t in data))
for name in ['floor208','fringe208']:
    assert digest(name+'.cpp') in Path(name+'.log').read_text()
w=0
for line in Path('fringe208.log').read_text().splitlines():
    if line.startswith('outside window'):
        t=line.split()
        m,a,e=map(int,t[3:9:2])
        digits=list(map(int,t[t.index('witness')+1:]))
        assert prime(a) and m%a and 0<e<a and e==sum(ds(m))*(a+1)-2*m*a
        assert len(set(digits))==len(digits) and sum(digits)==e
        assert all(x<=165 and m%x==3465%x==0 for x in digits)
        w+=1
assert w==16
print('fringe witnesses',w)
for t in range(11,60,12):
    m,p,q,r=(851*t+1)//2,(2231*t+1)//2,(2231*t-3)//2,(3589*t-1)//2
    assert (2*m-2)*(p+1)*(q+1)*(r+1)-2*m*p*q*r==938*t
    assert 2*m-2<938*t<q<p<r
    assert all(gcd(x,6)==1 for x in [p,q,r])
assert 'sorry' not in Path('propagate208.log').read_text()
assert Path('propagate208.log').read_text().count("'Propagate208.")==4
print('checks passed')
